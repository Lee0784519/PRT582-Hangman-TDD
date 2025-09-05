
import random
import time  # Import time module to measure elapsed time
import nltk
from nltk.corpus import words

# Ensure the words corpus is available
try:
    words.words()
except LookupError:
    print("NLTK words corpus not found. Please run nltk.download('words') first.")
    exit()

# A simple list of phrases for the Intermediate level
PHRASES = [
    "hello world",
    "good morning",
    "how are you",
    "python programming",
    "test driven development",
    "artificial intelligence",
    "machine learning",
    "software engineering"
]

class HangmanGame:
    """
    A class to represent a Hangman game.
    Manages the game state and logic.
    """
    def __init__(self, answer):
        """
        Initialize the game with a given answer.
        """
        self.answer = answer.lower()
        self.display = "_" * len(answer)
        self.lives = 6
        self.guessed_letters = set()

    def make_guess(self, letter):
        """
        Process a player's guess.
        Reveals all letters that have been guessed correctly at any time.
        Deducts a life for wrong guesses. Ignores repeated guesses.
        """
        letter = letter.lower()
        if letter in self.guessed_letters:
            return  # Ignore repeated guesses
        
        self.guessed_letters.add(letter)
        
        if letter in self.answer:
            # Correct guess: rebuild the entire display from scratch
            new_display = ""
            for char in self.answer:
                if char in self.guessed_letters:
                    new_display += char
                else:
                    new_display += '_'
            self.display = new_display
        else:
            # Wrong guess: deduct a life
            self.lives -= 1

    def is_won(self):
        """Check if the player has won."""
        return self.display == self.answer

    def is_lost(self):
        """Check if the player has lost."""
        return self.lives <= 0

    def is_game_over(self):
        """Check if the game is over (either won or lost)."""
        return self.is_won() or self.is_lost()


def generate_word():
    """
    Generate a random word from the NLTK words corpus.
    Returns a lowercase string.
    """
    word_list = words.words()
    return random.choice(word_list).lower()


def generate_phrase():
    """
    Generate a random phrase from a predefined list.
    Returns a lowercase string.
    """
    return random.choice(PHRASES).lower()


def main():
    """Main function to run the Hangman game."""
    print("Welcome to Hangman!")
    print("Choose a level:")
    print("1. Basic (Random Word)")
    print("2. Intermediate (Random Phrase)")
    
    choice = input("Enter 1 or 2: ").strip()
    if choice == "1":
        answer = generate_word()
    elif choice == "2":
        answer = generate_phrase()
    else:
        print("Invalid choice. Starting with Basic level.")
        answer = generate_word()
    
    game = HangmanGame(answer)
    
    print(f"\nStarting the game! You have {game.lives} lives.")
    print("You have 15 seconds to make each guess.")
    
    while not game.is_game_over():
        print(f"\nWord: {game.display}")
        print(f"Lives: {game.lives}")
        print(f"Guessed letters: {', '.join(sorted(game.guessed_letters)) if game.guessed_letters else 'None'}")
        
        try:
            # Record the start time before asking for input
            start_time = time.time()
            guess = input("Guess a letter: ").strip().lower()
            # Calculate the time elapsed for the input
            elapsed_time = time.time() - start_time
            
            # Check if the player took too long
            if elapsed_time > 15:
                print(f"Time's up! ({elapsed_time:.1f}s > 15s). You took too long.")
                game.lives -= 1
                print(f"Life deducted! Remaining lives: {game.lives}")
                # Skip processing the guess since it was invalid due to timeout
                continue
            
            # If the guess was made within the time limit, process it
            if len(guess) != 1 or not guess.isalpha():
                print("Please enter a single letter.")
                continue
                
            game.make_guess(guess)
            
        except KeyboardInterrupt:
            print("\nGame interrupted. Goodbye!")
            return
    
    # Game is over
    print(f"\nThe word was: {game.answer}")
    if game.is_won():
        print("Congratulations! You won!")
    else:
        print("Game over! You ran out of lives.")


# This allows the file to be run as a script
if __name__ == "__main__":
    main()