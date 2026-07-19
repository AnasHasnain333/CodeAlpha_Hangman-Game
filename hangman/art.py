"""
art.py
------
ASCII-art stages for the hangman figure. Index 0 is the empty gallows,
index len(HANGMAN_STAGES) - 1 is the fully-drawn (losing) figure.
"""

from typing import List

HANGMAN_STAGES: List[str] = [
    r"""
   ------
   |    |
   |
   |
   |
   |
---------
""",
    r"""
   ------
   |    |
   |    O
   |
   |
   |
---------
""",
    r"""
   ------
   |    |
   |    O
   |    |
   |
   |
---------
""",
    r"""
   ------
   |    |
   |    O
   |   /|
   |
   |
---------
""",
    r"""
   ------
   |    |
   |    O
   |   /|\
   |
   |
---------
""",
    r"""
   ------
   |    |
   |    O
   |   /|\
   |   /
   |
---------
""",
    r"""
   ------
   |    |
   |    O
   |   /|\
   |   / \
   |
---------
""",
]

MAX_ATTEMPTS = len(HANGMAN_STAGES) - 1
