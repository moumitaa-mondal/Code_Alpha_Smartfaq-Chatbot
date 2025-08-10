import nltk
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import string
import re
from typing import List, Dict, Tuple
import json

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

try:
    nltk.data.find('taggers/averaged_perceptron_tagger')
except LookupError:
    nltk.download('averaged_perceptron_tagger')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

class FAQChatbot:
    def __init__(self, faq_file: str = None):
        """
        Initialize the FAQ Chatbot with preprocessing and similarity matching capabilities.
        
        Args:
            faq_file: Path to JSON file containing FAQs (optional)
        """
        self.stemmer = PorterStemmer()
        self.stop_words = set(stopwords.words('english'))
        self.vectorizer = TfidfVectorizer()
        self.faq_vectors = None
        
        # Default FAQs - can be replaced with custom FAQs
        self.faqs = self._load_default_faqs()
        
        # Load custom FAQs if file provided
        if faq_file:
            self.load_faqs_from_file(faq_file)
        
        # Preprocess and vectorize FAQs
        self._prepare_faqs()
    
    def _load_default_faqs(self) -> List[Dict[str, str]]:
        """Load default FAQ dataset about a fictional e-commerce platform."""
        return [
            {
                "question": "How do I create an account?",
                "answer": "To create an account, click the 'Sign Up' button on the homepage, enter your email address and create a password. You'll receive a verification email to complete the registration."
            },
            {
                "question": "What payment methods do you accept?",
                "answer": "We accept all major credit cards (Visa, MasterCard, American Express), PayPal, and Apple Pay. All payments are processed securely through our encrypted payment gateway."
            },
            {
                "question": "How long does shipping take?",
                "answer": "Standard shipping takes 5-7 business days. Express shipping (2-3 business days) and overnight shipping are also available for an additional fee."
            },
            {
                "question": "Can I return or exchange items?",
                "answer": "Yes, we offer a 30-day return policy for unused items in their original packaging. Exchanges are free, and we'll provide a prepaid return label for your convenience."
            },
            {
                "question": "How do I track my order?",
                "answer": "Once your order ships, you'll receive a tracking number via email. You can also track your order by logging into your account and visiting the 'My Orders' section."
            },
            {
                "question": "Do you offer international shipping?",
                "answer": "Yes, we ship to over 50 countries worldwide. International shipping rates and delivery times vary by destination. Check our shipping page for specific country information."
            },
            {
                "question": "How do I reset my password?",
                "answer": "Click on 'Forgot Password' on the login page, enter your registered email address, and we'll send you a password reset link. The link expires after 24 hours for security reasons."
            },
            {
                "question": "Is my personal information secure?",
                "answer": "Absolutely! We use industry-standard SSL encryption to protect your data. We never share your personal information with third parties without your consent."
            },
            {
                "question": "Do you have a mobile app?",
                "answer": "Yes, our mobile app is available for both iOS and Android devices. You can download it from the App Store or Google Play Store for a better shopping experience on the go."
            },
            {
                "question": "How do I contact customer support?",
                "answer": "You can reach our customer support team via email at support@example.com, through our live chat feature (available 9 AM - 9 PM EST), or by calling 1-800-EXAMPLE."
            },
            {
                "question": "Can I cancel my order?",
                "answer": "Orders can be cancelled within 2 hours of placement. After that, you'll need to wait for delivery and then initiate a return. Check your order status in 'My Orders' section."
            },
            {
                "question": "Do you offer gift cards?",
                "answer": "Yes, we offer digital gift cards in denominations from $10 to $500. They can be purchased online and sent directly to the recipient via email with a personalized message."
            },
            {
                "question": "What is your refund policy?",
                "answer": "Refunds are processed within 5-7 business days after we receive the returned item. The refund will be credited to your original payment method."
            },
            {
                "question": "How do I apply a discount code?",
                "answer": "Enter your discount code in the 'Promo Code' field at checkout before completing your purchase. Only one discount code can be used per order."
            },
            {
                "question": "Do you have a loyalty program?",
                "answer": "Yes! Our rewards program offers 1 point for every dollar spent. Accumulate points to unlock exclusive discounts, early access to sales, and special member-only offers."
            }
        ]
    
    def load_faqs_from_file(self, file_path: str):
        """Load FAQs from a JSON file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                self.faqs = json.load(f)
            print(f"Loaded {len(self.faqs)} FAQs from {file_path}")
        except Exception as e:
            print(f"Error loading FAQs from file: {e}")
            print("Using default FAQs instead.")
    
    def preprocess_text(self, text: str) -> str:
        """
        Preprocess text by converting to lowercase, removing punctuation,
        tokenizing, removing stopwords, and applying stemming.
        
        Args:
            text: Input text to preprocess
            
        Returns:
            Preprocessed text as a string
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords and apply stemming
        processed_tokens = [
            self.stemmer.stem(token) 
            for token in tokens 
            if token not in self.stop_words and token.isalnum()
        ]
        
        return ' '.join(processed_tokens)
    
    def _prepare_faqs(self):
        """Preprocess all FAQ questions and create TF-IDF vectors."""
        # Preprocess all questions
        self.processed_questions = [
            self.preprocess_text(faq['question']) 
            for faq in self.faqs
        ]
        
        # Create TF-IDF vectors for FAQ questions
        if self.processed_questions:
            self.faq_vectors = self.vectorizer.fit_transform(self.processed_questions)
    
    def find_best_match(self, user_query: str, threshold: float = 0.1) -> Tuple[Dict[str, str], float]:
        """
        Find the best matching FAQ for a user query using cosine similarity.
        
        Args:
            user_query: The user's question
            threshold: Minimum similarity score to consider a match (default 0.1)
            
        Returns:
            Tuple of (best matching FAQ dict, similarity score)
        """
        # Preprocess user query
        processed_query = self.preprocess_text(user_query)
        
        # Convert query to TF-IDF vector
        query_vector = self.vectorizer.transform([processed_query])
        
        # Calculate cosine similarity with all FAQs
        similarities = cosine_similarity(query_vector, self.faq_vectors).flatten()
        
        # Find the best match
        best_match_idx = np.argmax(similarities)
        best_score = similarities[best_match_idx]
        
        # Return the best match if it meets the threshold
        if best_score >= threshold:
            return self.faqs[best_match_idx], best_score
        else:
            return None, best_score
    
    def get_response(self, user_query: str) -> str:
        """
        Get a chatbot response for a user query.
        
        Args:
            user_query: The user's question
            
        Returns:
            Chatbot response string
        """
        if not user_query.strip():
            return "Please ask a question. How can I help you today?"
        
        best_match, score = self.find_best_match(user_query)
        
        if best_match:
            confidence = "high" if score > 0.5 else "medium" if score > 0.3 else "low"
            
            # Return the answer with confidence indicator for transparency
            if confidence == "high":
                return best_match['answer']
            elif confidence == "medium":
                return f"I think you're asking about: {best_match['question']}\n\n{best_match['answer']}"
            else:
                return f"This might help: {best_match['answer']}\n\nIf this doesn't answer your question, please try rephrasing it."
        else:
            return ("I'm sorry, I couldn't find a relevant answer to your question. "
                   "Please try rephrasing your question or contact our customer support team for assistance.")
    
    def add_faq(self, question: str, answer: str):
        """Add a new FAQ to the chatbot's knowledge base."""
        self.faqs.append({"question": question, "answer": answer})
        self._prepare_faqs()  # Re-prepare vectors with new FAQ
        print(f"Added new FAQ. Total FAQs: {len(self.faqs)}")
    
    def save_faqs(self, file_path: str):
        """Save current FAQs to a JSON file."""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.faqs, f, indent=2, ensure_ascii=False)
            print(f"FAQs saved to {file_path}")
        except Exception as e:
            print(f"Error saving FAQs: {e}")
    
    def get_all_questions(self) -> List[str]:
        """Return a list of all FAQ questions."""
        return [faq['question'] for faq in self.faqs]


def main():
    """Example usage of the FAQ Chatbot."""
    print("Initializing FAQ Chatbot...")
    chatbot = FAQChatbot()
    
    print("\n" + "="*50)
    print("FAQ CHATBOT DEMO")
    print("="*50)
    
    # Example queries
    test_queries = [
        "How can I make an account?",
        "What are the shipping options?",
        "Can I pay with credit card?",
        "I forgot my password",
        "Is there a mobile application?",
        "How do I return an item?",
        "Do you ship internationally?",
        "What's the weather like?"  # Irrelevant query to test fallback
    ]
    
    print("\nTesting with sample queries:\n")
    for query in test_queries:
        print(f"Q: {query}")
        response = chatbot.get_response(query)
        print(f"A: {response}\n")
        print("-" * 40 + "\n")


if __name__ == "__main__":
    main()