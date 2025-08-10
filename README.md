# SmartFAQ - Intelligent FAQ Chatbot

An AI-powered FAQ chatbot that uses Natural Language Processing (NLP) to intelligently match user queries with relevant answers using cosine similarity and TF-IDF vectorization.

## Features

- **Intelligent Query Matching**: Uses NLP techniques including tokenization, stemming, and stopword removal
- **Cosine Similarity**: Finds the most relevant FAQ answer even when queries are phrased differently
- **Dual Interface**: Both GUI (Tkinter) and CLI versions available
- **Customizable FAQs**: Load from JSON files or add new FAQs programmatically
- **Confidence-based Responses**: Returns answers with varying confidence levels based on similarity scores
- **Text Preprocessing**: Advanced text processing using NLTK for better matching accuracy

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/smartfaq-chatbot.git
cd smartfaq-chatbot
```

2. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### GUI Version
```bash
python chatbot_ui.py
```

### CLI Version
```bash
python chatbot_ui.py --cli
```

### Run Tests
```bash
python test_chatbot.py
```

## Project Structure

```
smartfaq-chatbot/
│
├── faq_chatbot.py       # Core chatbot engine with NLP processing
├── chatbot_ui.py        # GUI and CLI interfaces
├── test_chatbot.py      # Comprehensive test suite
├── requirements.txt     # Python dependencies
├── README.md           # Project documentation
├── custom_faqs.json    # Generated FAQ file (created after running tests)
└── tech_faqs.json      # Sample technical FAQs (created after running tests)
```

## How It Works

1. **Text Preprocessing**: User queries are processed through:
   - Lowercase conversion
   - Punctuation removal
   - Tokenization
   - Stopword removal
   - Porter stemming

2. **Vectorization**: Processed text is converted to TF-IDF vectors for numerical representation

3. **Similarity Matching**: Cosine similarity is calculated between the user query vector and all FAQ vectors

4. **Response Generation**: The FAQ with the highest similarity score is returned, with confidence indicators

## Customization

### Adding FAQs Programmatically
```python
from faq_chatbot import FAQChatbot

chatbot = FAQChatbot()
chatbot.add_faq("Your question here", "Your answer here")
chatbot.save_faqs("custom_faqs.json")
```

### Loading Custom FAQs
```python
chatbot = FAQChatbot("path/to/your/faqs.json")
```

## Technologies Used

- **Python 3.11+**
- **NLTK** - Natural Language Processing
- **scikit-learn** - TF-IDF Vectorization and Cosine Similarity
- **NumPy** - Numerical operations
- **Tkinter** - GUI interface

## License

MIT License

## Author

Created as part of Code Alpha internship program