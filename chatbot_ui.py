import tkinter as tk
from tkinter import scrolledtext, ttk
import threading
from datetime import datetime
from faq_chatbot import FAQChatbot
import json


class ChatbotUI:
    def __init__(self, root):
        """Initialize the Chatbot UI."""
        self.root = root
        self.root.title("FAQ Chatbot Assistant")
        self.root.geometry("700x600")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize chatbot
        self.chatbot = FAQChatbot()
        
        # Setup UI components
        self.setup_ui()
        
        # Bind Enter key to send message
        self.user_input.bind('<Return>', lambda e: self.send_message())
        
        # Display welcome message
        self.display_welcome_message()
    
    def setup_ui(self):
        """Setup the UI components."""
        # Title Frame
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="FAQ Chatbot Assistant",
            font=('Arial', 18, 'bold'),
            fg='white',
            bg='#2c3e50'
        )
        title_label.pack(pady=15)
        
        # Chat Display Frame
        chat_frame = tk.Frame(self.root, bg='#f0f0f0')
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Chat Display Area with Scrollbar
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            width=60,
            height=20,
            font=('Arial', 10),
            bg='white',
            fg='#333333',
            padx=10,
            pady=10
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        
        # Configure tags for different message types
        self.chat_display.tag_configure('user', foreground='#2980b9', font=('Arial', 10, 'bold'))
        self.chat_display.tag_configure('bot', foreground='#27ae60', font=('Arial', 10, 'bold'))
        self.chat_display.tag_configure('time', foreground='#95a5a6', font=('Arial', 8))
        self.chat_display.tag_configure('error', foreground='#e74c3c', font=('Arial', 10, 'italic'))
        
        # Input Frame
        input_frame = tk.Frame(self.root, bg='#f0f0f0')
        input_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # User Input Field
        self.user_input = tk.Entry(
            input_frame,
            font=('Arial', 11),
            bg='white',
            fg='#333333',
            insertbackground='#333333'
        )
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        # Send Button
        self.send_button = tk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            font=('Arial', 10, 'bold'),
            bg='#3498db',
            fg='white',
            padx=20,
            pady=5,
            cursor='hand2',
            relief=tk.FLAT
        )
        self.send_button.pack(side=tk.RIGHT)
        
        # Button Frame for additional features
        button_frame = tk.Frame(self.root, bg='#f0f0f0')
        button_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        # Clear Chat Button
        clear_button = tk.Button(
            button_frame,
            text="Clear Chat",
            command=self.clear_chat,
            font=('Arial', 9),
            bg='#95a5a6',
            fg='white',
            padx=15,
            pady=3,
            cursor='hand2',
            relief=tk.FLAT
        )
        clear_button.pack(side=tk.LEFT, padx=(0, 5))
        
        # Show FAQs Button
        show_faqs_button = tk.Button(
            button_frame,
            text="Show All FAQs",
            command=self.show_all_faqs,
            font=('Arial', 9),
            bg='#9b59b6',
            fg='white',
            padx=15,
            pady=3,
            cursor='hand2',
            relief=tk.FLAT
        )
        show_faqs_button.pack(side=tk.LEFT, padx=(0, 5))
        
        # Save Chat Button
        save_button = tk.Button(
            button_frame,
            text="Save Chat",
            command=self.save_chat,
            font=('Arial', 9),
            bg='#16a085',
            fg='white',
            padx=15,
            pady=3,
            cursor='hand2',
            relief=tk.FLAT
        )
        save_button.pack(side=tk.LEFT)
        
        # Status Bar
        self.status_bar = tk.Label(
            self.root,
            text="Ready to answer your questions...",
            font=('Arial', 9),
            bg='#ecf0f1',
            fg='#7f8c8d',
            anchor=tk.W,
            padx=10
        )
        self.status_bar.pack(fill=tk.X, side=tk.BOTTOM)
    
    def display_welcome_message(self):
        """Display a welcome message when the chatbot starts."""
        welcome_text = (
            "Welcome to the FAQ Chatbot Assistant!\n\n"
            "I'm here to help answer your questions. You can ask me about:\n"
            "• Account creation and management\n"
            "• Payment methods and security\n"
            "• Shipping and delivery\n"
            "• Returns and refunds\n"
            "• And much more!\n\n"
            "Type your question below and press Enter or click Send.\n"
        )
        
        self.chat_display.insert(tk.END, welcome_text)
        self.chat_display.insert(tk.END, "-" * 60 + "\n\n")
        self.chat_display.see(tk.END)
    
    def send_message(self):
        """Handle sending user message and getting bot response."""
        user_message = self.user_input.get().strip()
        
        if not user_message:
            return
        
        # Clear input field
        self.user_input.delete(0, tk.END)
        
        # Display user message
        timestamp = datetime.now().strftime("%H:%M")
        self.chat_display.insert(tk.END, f"[{timestamp}] ", 'time')
        self.chat_display.insert(tk.END, "You: ", 'user')
        self.chat_display.insert(tk.END, f"{user_message}\n\n")
        
        # Update status
        self.status_bar.config(text="Processing your question...")
        
        # Get bot response in a separate thread to prevent UI freezing
        threading.Thread(target=self.get_bot_response, args=(user_message,), daemon=True).start()
    
    def get_bot_response(self, user_message):
        """Get response from chatbot and display it."""
        try:
            # Get chatbot response
            response = self.chatbot.get_response(user_message)
            
            # Display bot response
            self.root.after(0, self.display_bot_response, response)
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.root.after(0, self.display_error, error_msg)
    
    def display_bot_response(self, response):
        """Display the bot's response in the chat."""
        timestamp = datetime.now().strftime("%H:%M")
        self.chat_display.insert(tk.END, f"[{timestamp}] ", 'time')
        self.chat_display.insert(tk.END, "Bot: ", 'bot')
        self.chat_display.insert(tk.END, f"{response}\n\n")
        self.chat_display.see(tk.END)
        self.status_bar.config(text="Ready to answer your questions...")
    
    def display_error(self, error_msg):
        """Display error message in the chat."""
        self.chat_display.insert(tk.END, error_msg + "\n\n", 'error')
        self.chat_display.see(tk.END)
        self.status_bar.config(text="An error occurred. Please try again.")
    
    def clear_chat(self):
        """Clear the chat display."""
        self.chat_display.delete(1.0, tk.END)
        self.display_welcome_message()
        self.status_bar.config(text="Chat cleared.")
    
    def show_all_faqs(self):
        """Display all available FAQ questions."""
        questions = self.chatbot.get_all_questions()
        
        self.chat_display.insert(tk.END, "-" * 60 + "\n")
        self.chat_display.insert(tk.END, "Available FAQ Topics:\n\n", 'bot')
        
        for i, question in enumerate(questions, 1):
            self.chat_display.insert(tk.END, f"{i}. {question}\n")
        
        self.chat_display.insert(tk.END, "\n" + "-" * 60 + "\n\n")
        self.chat_display.see(tk.END)
        self.status_bar.config(text=f"Showing {len(questions)} available FAQs")
    
    def save_chat(self):
        """Save the chat history to a file."""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"chat_history_{timestamp}.txt"
            
            chat_content = self.chat_display.get(1.0, tk.END)
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(chat_content)
            
            self.status_bar.config(text=f"Chat saved to {filename}")
            
        except Exception as e:
            self.status_bar.config(text=f"Error saving chat: {str(e)}")


class SimpleCLIChat:
    """Simple command-line interface for the chatbot."""
    
    def __init__(self):
        self.chatbot = FAQChatbot()
    
    def run(self):
        """Run the CLI chat interface."""
        print("\n" + "="*60)
        print(" "*20 + "FAQ CHATBOT")
        print("="*60)
        print("\nWelcome! I'm here to answer your questions.")
        print("Type 'quit' to exit, 'help' for commands, or ask a question.\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("Bot: Goodbye! Have a great day!")
                    break
                
                elif user_input.lower() == 'help':
                    print("\nAvailable commands:")
                    print("  'quit' or 'exit' - Exit the chatbot")
                    print("  'faqs' - Show all available FAQ topics")
                    print("  'clear' - Clear the screen")
                    print("  'help' - Show this help message\n")
                
                elif user_input.lower() == 'faqs':
                    questions = self.chatbot.get_all_questions()
                    print("\nAvailable FAQ Topics:")
                    for i, q in enumerate(questions, 1):
                        print(f"  {i}. {q}")
                    print()
                
                elif user_input.lower() == 'clear':
                    import os
                    os.system('cls' if os.name == 'nt' else 'clear')
                    print("\n" + "="*60)
                    print(" "*20 + "FAQ CHATBOT")
                    print("="*60 + "\n")
                
                elif user_input:
                    response = self.chatbot.get_response(user_input)
                    print(f"Bot: {response}\n")
                
            except KeyboardInterrupt:
                print("\n\nBot: Goodbye! Have a great day!")
                break
            except Exception as e:
                print(f"Bot: Sorry, an error occurred: {str(e)}\n")


def main():
    """Main function to run the chatbot with UI."""
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == '--cli':
        # Run CLI version
        cli_chat = SimpleCLIChat()
        cli_chat.run()
    else:
        # Run GUI version
        try:
            root = tk.Tk()
            app = ChatbotUI(root)
            root.mainloop()
        except Exception as e:
            print(f"Error starting GUI: {e}")
            print("Falling back to CLI mode...\n")
            cli_chat = SimpleCLIChat()
            cli_chat.run()


if __name__ == "__main__":
    main()