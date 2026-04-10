class AlphaBot:
    def __init__(self):
        self.bot_name = "AlphaBot"
        self.is_running = True

    def get_response(self, user_input):
        """Processes user input and returns a predefined response."""
        user_input = user_input.lower().strip()

        # Rule-based logic using if-elif-else
        if "hello" in user_input or "hi" in user_input:
            return "Hi there! I'm AlphaBot. How can I assist you today?"
        
        elif "how are you" in user_input:
            return "I'm doing great, thank you for asking! I'm ready to help you with your CodeAlpha tasks."
        
        elif "your name" in user_input:
            return f"My name is {self.bot_name}, a smart rule-based chatbot created for CodeAlpha."
        
        elif "what can you do" in user_input:
            return "I can chat with you, answer basic questions, and keep you company while you code!"
        
        elif "codealpha" in user_input:
            return "CodeAlpha is a great platform for internships! I'm proud to be part of your project."
        
        elif "bye" in user_input or "goodbye" in user_input or "exit" in user_input:
            self.is_running = False
            return "Goodbye! It was nice talking to you. Have a productive day!"
        
        else:
            return "I'm sorry, I didn't quite understand that. Could you try rephrasing? (Type 'bye' to exit)"

    def start_chat(self):
        """Starts the main chat loop."""
        print(f"\n[{self.bot_name}]: Hello! I'm active and ready to chat.")
        print("Type 'bye' or 'exit' to end the conversation.\n")

        while self.is_running:
            try:
                user_msg = input("You: ")
                if not user_msg:
                    continue
                
                response = self.get_response(user_msg)
                print(f"{self.bot_name}: {response}")
                
            except KeyboardInterrupt:
                print(f"\n{self.bot_name}: Conversation interrupted. Goodbye!")
                break
