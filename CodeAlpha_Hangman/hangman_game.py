import random
import os
from words_data import WORDS, HANGMAN_STAGES

class HangmanGame:
    def __init__(self):
        self.word = random.choice(WORDS).upper()
        self.guessed_letters = set()
        self.incorrect_guesses = 0
        self.max_incorrect = 6

    def display_status(self):
        """Displays the current state of the game."""
        # Clear console (optional, but makes it cleaner)
        # os.system('cls' if os.name == 'nt' else 'clear')
        
        print("\n" + "="*30)
        print(" CODEALPHA HANGMAN PROJECT ")
        print("="*30)
        
        # Display the hangman visual
        print(HANGMAN_STAGES[self.incorrect_guesses])
        
        # Display the word progress
        display_word = "".join([letter if letter in self.guessed_letters else " _ " for letter in self.word])
        print(f"\nWord: {display_word}")
        print(f"Incorrect guesses: {self.incorrect_guesses}/{self.max_incorrect}")
        print(f"Letters used: {', '.join(sorted(list(self.guessed_letters)))}")

    def get_user_input(self):
        """Gets a valid letter from the user."""
        while True:
            guess = input("\nEnter a letter: ").upper().strip()
            
            if len(guess) != 1 or not guess.isalpha():
                print("Invalid input. Please enter a single letter.")
            elif guess in self.guessed_letters:
                print(f"You already guessed '{guess}'. Try another one.")
            else:
                return guess

    def play(self):
        """Main game loop."""
        while self.incorrect_guesses < self.max_incorrect:
            self.display_status()
            
            guess = self.get_user_input()
            self.guessed_letters.add(guess)
            
            if guess in self.word:
                print(f"Good job! '{guess}' is in the word.")
                # Check if the player won
                if all(letter in self.guessed_letters for letter in self.word):
                    self.display_status()
                    print("\n" + "!"*30)
                    print(f"CONGRATULATIONS! YOU WON!")
                    print(f"The word was: {self.word}")
                    print("!"*30 + "\n")
                    return
            else:
                self.incorrect_guesses += 1
                print(f"Sorry, '{guess}' is not in the word.")

        # If loop finishes, player lost
        self.display_status()
        print("\n" + "x"*30)
        print("GAME OVER")
        print(f"The word was: {self.word}")
        print("Better luck next time!")
        print("x"*30 + "\n")

if __name__ == "__main__":
    game = HangmanGame()
    game.play()
