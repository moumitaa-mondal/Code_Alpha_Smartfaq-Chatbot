#!/usr/bin/env python3
"""
Test script for the FAQ Chatbot
Demonstrates various features and capabilities
"""

from faq_chatbot import FAQChatbot
import json

def test_chatbot():
    """Test the FAQ chatbot with various queries."""
    print("="*60)
    print(" "*20 + "FAQ CHATBOT TEST")
    print("="*60)
    
    # Initialize chatbot
    chatbot = FAQChatbot()
    
    # Test queries
    test_cases = [
        ("How do I create an account?", "Account creation"),
        ("What payment methods are accepted?", "Payment methods"),
        ("shipping time", "Shipping information"),
        ("password reset", "Password recovery"),
        ("mobile app", "Mobile application"),
        ("return policy", "Returns and refunds"),
        ("Can I track my shipment?", "Order tracking"),
        ("Is my data secure?", "Security"),
        ("discount codes", "Promotions"),
        ("customer support contact", "Support"),
        ("random unrelated question about quantum physics", "Unrelated query")
    ]
    
    print("\nTesting FAQ Chatbot with various queries:\n")
    
    for query, description in test_cases:
        print(f"Test: {description}")
        print(f"Query: {query}")
        
        # Get response
        response = chatbot.get_response(query)
        
        # Also get similarity score for debugging
        best_match, score = chatbot.find_best_match(query)
        
        print(f"Similarity Score: {score:.3f}")
        print(f"Response: {response[:150]}..." if len(response) > 150 else f"Response: {response}")
        print("-" * 60)
        print()
    
    # Test adding a new FAQ
    print("\nTesting adding a new FAQ:")
    chatbot.add_faq(
        "What are your business hours?",
        "Our customer service is available Monday through Friday, 9 AM to 6 PM EST. Our online store is available 24/7."
    )
    
    # Test the newly added FAQ
    response = chatbot.get_response("What time are you open?")
    print(f"Query: What time are you open?")
    print(f"Response: {response}")
    print()
    
    # Save FAQs to file
    print("Saving FAQs to file...")
    chatbot.save_faqs("custom_faqs.json")
    
    # Show all available questions
    print("\nAll available FAQ topics:")
    questions = chatbot.get_all_questions()
    for i, q in enumerate(questions[:10], 1):  # Show first 10
        print(f"  {i}. {q}")
    if len(questions) > 10:
        print(f"  ... and {len(questions) - 10} more")
    
    print("\n" + "="*60)
    print("Test completed successfully!")
    print("="*60)


def create_custom_faqs():
    """Create a custom FAQ file for testing."""
    custom_faqs = [
        {
            "question": "What programming languages does the chatbot support?",
            "answer": "This chatbot is built with Python and uses NLTK for natural language processing."
        },
        {
            "question": "How does the similarity matching work?",
            "answer": "The chatbot uses TF-IDF vectorization and cosine similarity to find the most relevant FAQ for your question."
        },
        {
            "question": "Can I customize the FAQs?",
            "answer": "Yes! You can add new FAQs, load them from a JSON file, or modify existing ones programmatically."
        }
    ]
    
    with open("tech_faqs.json", "w") as f:
        json.dump(custom_faqs, f, indent=2)
    
    print("Created tech_faqs.json with custom FAQs")
    
    # Test loading custom FAQs
    chatbot = FAQChatbot("tech_faqs.json")
    response = chatbot.get_response("How does matching work?")
    print(f"\nTest custom FAQ - Query: How does matching work?")
    print(f"Response: {response}")


if __name__ == "__main__":
    # Run main test
    test_chatbot()
    
    print("\n" + "="*60)
    
    # Create and test custom FAQs
    create_custom_faqs()