from chatbot import AlphaBot

def main():
    """Entry point for the CodeAlpha Chatbot."""
    print("="*40)
    print(" CODEALPHA RULE-BASED CHATBOT ")
    print("="*40)
    
    # Initialize the chatbot
    bot = AlphaBot()
    
    # Start the conversation loop
    bot.start_chat()

if __name__ == "__main__":
    main()
