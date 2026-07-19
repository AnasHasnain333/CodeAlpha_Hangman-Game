"""
Hangman
=======
A simple, professionally structured, text-based Hangman game.

Public API:
    - choose_word
    - mask_word
    - is_word_guessed
    - HangmanGame
"""

from .words import WORDS, choose_word
from .game import HangmanGame, mask_word, is_word_guessed

__version__ = "1.0.0"
__author__ = "Anas Hasnain"

__all__ = [
    "WORDS",
    "choose_word",
    "HangmanGame",
    "mask_word",
    "is_word_guessed",
]
