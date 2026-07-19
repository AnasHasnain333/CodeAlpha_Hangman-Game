"""
words.py
--------
Holds the word bank used by the game and the function used to pick a
random secret word.
"""

import random
from typing import List

# A small, beginner-friendly word bank. Feel free to extend this list.
WORDS: List[str] = [
    "python",
    "hangman",
    "keyboard",
    "developer",
    "algorithm",
]


def choose_word(word_list: List[str] = WORDS) -> str:
    """
    Return a random, lowercased word from the given list.

    Args:
        word_list: The list of candidate words. Defaults to WORDS.

    Returns:
        A randomly selected word in lowercase.

    Raises:
        ValueError: If word_list is empty.
    """
    if not word_list:
        raise ValueError("word_list must contain at least one word.")
    return random.choice(word_list).lower()
