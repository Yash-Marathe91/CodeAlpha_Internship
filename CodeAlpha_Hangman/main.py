from hangman_game import HangmanGame

def main():
    """Entry point for the Hangman game."""
    try:
        game = HangmanGame()
        game.play()
    except KeyboardInterrupt:
        print("\n\nGame exited. Goodbye!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
