"""
test_game.py
------------
Unit tests for the core, I/O-free Hangman game logic.

Run with:
    python3 -m unittest discover -v
or:
    pytest
"""

import unittest

from hangman.game import HangmanGame, InvalidGuessError, is_word_guessed, mask_word
from hangman.words import choose_word


class TestChooseWord(unittest.TestCase):
    def test_returns_word_from_list(self):
        words = ["apple", "banana"]
        word = choose_word(words)
        self.assertIn(word, words)

    def test_returns_lowercase(self):
        word = choose_word(["PYTHON"])
        self.assertEqual(word, "python")

    def test_empty_list_raises(self):
        with self.assertRaises(ValueError):
            choose_word([])


class TestMaskWord(unittest.TestCase):
    def test_no_letters_guessed(self):
        self.assertEqual(mask_word("cat", set()), "_ _ _")

    def test_some_letters_guessed(self):
        self.assertEqual(mask_word("cat", {"c", "t"}), "c _ t")

    def test_all_letters_guessed(self):
        self.assertEqual(mask_word("cat", {"c", "a", "t"}), "c a t")


class TestIsWordGuessed(unittest.TestCase):
    def test_incomplete_guess(self):
        self.assertFalse(is_word_guessed("cat", {"c", "a"}))

    def test_complete_guess(self):
        self.assertTrue(is_word_guessed("cat", {"c", "a", "t"}))

    def test_extra_letters_still_true(self):
        self.assertTrue(is_word_guessed("cat", {"c", "a", "t", "z"}))


class TestHangmanGame(unittest.TestCase):
    def setUp(self):
        self.game = HangmanGame(word_list=["python"], max_attempts=6)

    def test_initial_state(self):
        self.assertEqual(self.game.word, "python")
        self.assertEqual(self.game.attempts_remaining, 6)
        self.assertEqual(self.game.display_word, "_ _ _ _ _ _")
        self.assertFalse(self.game.is_over)

    def test_correct_guess_reveals_letter(self):
        result = self.game.guess("p")
        self.assertTrue(result)
        self.assertEqual(self.game.display_word, "p _ _ _ _ _")
        self.assertEqual(self.game.attempts_remaining, 6)

    def test_incorrect_guess_costs_an_attempt(self):
        result = self.game.guess("z")
        self.assertFalse(result)
        self.assertEqual(self.game.attempts_remaining, 5)

    def test_duplicate_guess_raises(self):
        self.game.guess("p")
        with self.assertRaises(InvalidGuessError):
            self.game.guess("p")

    def test_invalid_guess_raises(self):
        with self.assertRaises(InvalidGuessError):
            self.game.guess("ab")
        with self.assertRaises(InvalidGuessError):
            self.game.guess("1")
        with self.assertRaises(InvalidGuessError):
            self.game.guess("")

    def test_win_condition(self):
        for letter in "python":
            self.game.guess(letter)
        self.assertTrue(self.game.is_won)
        self.assertTrue(self.game.is_over)
        self.assertFalse(self.game.is_lost)

    def test_loss_condition(self):
        game = HangmanGame(word_list=["python"], max_attempts=2)
        game.guess("z")  # wrong
        game.guess("q")  # wrong
        self.assertTrue(game.is_lost)
        self.assertTrue(game.is_over)
        self.assertFalse(game.is_won)


if __name__ == "__main__":
    unittest.main()
