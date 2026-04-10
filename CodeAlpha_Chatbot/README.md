# CodeAlpha Basic Chatbot

A professional, rule-based chatbot built for the CodeAlpha internship. This project demonstrates basic Natural Language Processing (NLP) concepts using keyword matching and predefined response logic.

## Features
- **Smart Rule Matching**: Handles user inputs like "Hello", "How are you", and "Bye" using case-insensitive keyword detection.
- **Fallback Logic**: Provides helpful responses when it doesn't understand a query.
- **Contextual Responses**: Simulates a conversation flow using loops and conditional logic.
- **Modern CLI Design**: Clean console interface with timestamped messages.

## Concepts Used
- **Functions**: Encapsulated logic for response generation and user interaction.
- **Loops**: A continuous `while` loop to maintain the conversation until the user exits.
- **Conditionals (if-elif-else)**: Directing the flow based on specific keywords.
- **String Manipulation**: Normalizing user input (lowercasing, trimming) for better matching.

## How to Run
1. Ensure you have Python 3.x installed.
2. Navigate to the project directory: `codealpha_chatbot`.
3. Run the application:
   ```bash
   python main.py
   ```

## Example Interactions
- **User**: "Hello" -> **Bot**: "Hi there! How can I help you today?"
- **User**: "How are you?" -> **Bot**: "I'm doing great, thank you for asking! How about you?"
- **User**: "What is your name?" -> **Bot**: "I'm the CodeAlpha Assistant, your friendly rule-based chatbot."
- **User**: "Bye" -> **Bot**: "Goodbye! Have a wonderful day."

---
Created as part of the CodeAlpha Internship Program.
