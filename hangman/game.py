"""
game.py
-------
Core, I/O-free Hangman game logic. Kept separate from the console
interface (cli.py) so the logic can be unit tested and reused (e.g. in
a future GUI or web version) without touching input()/print().
"""

from typing import List, Set

from .art import MAX_ATTEMPTS
from .words import WORDS, choose_word


def mask_word(word: str, guessed_letters: Set[str]) -> str:
    """
    Build the current display state of the word, showing guessed
    letters in place and underscores for the rest.

    Example:
        mask_word("python", {"p", "y"}) -> "p y _ _ _ _"
    """
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def is_word_guessed(word: str, guessed_letters: Set[str]) -> bool:
    """Return True if every letter in word has been guessed."""
    return all(letter in guessed_letters for letter in word)


class InvalidGuessError(ValueError):
    """Raised when a guess fails validation (see HangmanGame.guess)."""


class HangmanGame:
    """
    Encapsulates the state and rules of a single round of Hangman.

    This class has no knowledge of the console; it can be driven by a
    CLI, a test suite, or any other front end.
    """

    def __init__(self, word_list: List[str] = None, max_attempts: int = MAX_ATTEMPTS):
        self.word_list = word_list if word_list is not None else WORDS
        self.max_attempts = max_attempts
        self.word: str = choose_word(self.word_list)
        self.guessed_letters: Set[str] = set()
        self.wrong_guesses: int = 0

    # ------------------------------------------------------------------
    # State queries
    # ------------------------------------------------------------------

    @property
    def attempts_remaining(self) -> int:
        return self.max_attempts - self.wrong_guesses

    @property
    def display_word(self) -> str:
        return mask_word(self.word, self.guessed_letters)

    @property
    def is_won(self) -> bool:
        return is_word_guessed(self.word, self.guessed_letters)

    @property
    def is_lost(self) -> bool:
        return self.wrong_guesses >= self.max_attempts

    @property
    def is_over(self) -> bool:
        return self.is_won or self.is_lost

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def guess(self, letter: str) -> bool:
        """
        Submit a single-letter guess.

        Args:
            letter: A single alphabetic character.

        Returns:
            True if the letter is in the word, False otherwise.

        Raises:
            InvalidGuessError: If the input is not a single new letter.
        """
        letter = letter.lower().strip()

        if len(letter) != 1 or not letter.isalpha():
            raise InvalidGuessError("Guess must be a single alphabet letter.")
        if letter in self.guessed_letters:
            raise InvalidGuessError(f"Letter '{letter}' was already guessed.")

        self.guessed_letters.add(letter)

        if letter in self.word:
            return True

        self.wrong_guesses += 1
        return False
