
import pytest
from hangman import generate_word, generate_phrase, HangmanGame

def test_generate_word_returns_string():
    """Test that generate_word returns a non-empty string."""
    word = generate_word()
    assert isinstance(word, str)
    assert len(word) > 0

def test_generate_phrase_returns_string():
    """Test that generate_phrase returns a non-empty string containing a space."""
    phrase = generate_phrase()
    assert isinstance(phrase, str)
    assert len(phrase) > 0
    assert ' ' in phrase


class TestHangmanGame:
    """Test suite for the HangmanGame class."""

    def test_game_initializes_with_correct_answer_and_display(self):
        """Test that the game initializes with the correct answer and a display of underscores."""
        answer = "game"
        game = HangmanGame(answer)
        assert game.answer == answer
        assert game.display == "____"  # Four underscores for a four-letter word

    def test_make_guess_reveals_only_guessed_letter(self):
        """
        Test that making a correct guess reveals ONLY the letter that was guessed.
        In the word "game", guessing 'a' should reveal 'a' but not 'e'.
        """
        game = HangmanGame("game")
        game.make_guess('a')
        # The correct display should be '_a__' because only 'a' has been guessed.
        # 'e' will only be revealed when the player guesses 'e'.
        assert game.display == "_a__"

    def test_make_guess_reveals_all_occurrences_of_guessed_letter(self):
        """
        Test that making a correct guess reveals ALL instances of that letter in the word.
        For example, in the word "book", guessing 'o' should reveal both 'o's.
        """
        game = HangmanGame("book")
        game.make_guess('o')
        assert game.display == "_oo_"

    def test_make_guess_handles_wrong_letter(self):
        """Test that making a wrong guess deducts a life."""
        game = HangmanGame("game")
        initial_lives = game.lives
        game.make_guess('z')  # 'z' is not in "game"
        assert game.lives == initial_lives - 1

    def test_make_guess_does_not_deduct_life_for_repeated_correct_guess(self):
        """Test that guessing a correct letter twice does not deduct life."""
        game = HangmanGame("game")
        initial_lives = game.lives
        game.make_guess('a')
        game.make_guess('a')  # Guess 'a' again
        assert game.lives == initial_lives  # Lives should not decrease

    def test_make_guess_does_not_deduct_life_for_repeated_wrong_guess(self):
        """Test that guessing a wrong letter twice does not deduct life twice."""
        game = HangmanGame("game")
        initial_lives = game.lives
        game.make_guess('z')
        game.make_guess('z')  # Guess 'z' again
        assert game.lives == initial_lives - 1  # Only deducted once

    def test_game_is_won_when_display_equals_answer(self):
        """Test that the game is won when the display matches the answer."""
        game = HangmanGame("hi")
        game.make_guess('h')
        game.make_guess('i')
        assert game.is_won() is True

    def test_game_is_lost_when_lives_reach_zero(self):
        """Test that the game is lost when lives reach zero."""
        game = HangmanGame("hi")
        game.lives = 1
        game.make_guess('z')
        assert game.is_lost() is True

    def test_game_is_over_when_won_or_lost(self):
        """Test that the game is over when either won or lost."""
        # Test when won
        game_won = HangmanGame("hi")
        game_won.make_guess('h')
        game_won.make_guess('i')
        assert game_won.is_game_over() is True
        
        # Test when lost
        game_lost = HangmanGame("hi")
        game_lost.lives = 1
        game_lost.make_guess('z')
        assert game_lost.is_game_over() is True
