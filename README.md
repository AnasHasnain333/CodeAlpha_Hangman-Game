# 🎮 Hangman Game (Python)

A simple, professionally structured, text-based **Hangman** game built in pure Python — no external runtime dependencies. Just classic console gameplay, organized into a clean, testable package.

![Hangman gameplay screenshot](screenshot.png)

## 📖 About

The player must guess a secret word one letter at a time before running out of incorrect guesses. The game picks a random word from a small built-in word list, tracks guessed letters, displays an ASCII hangman figure that grows with each wrong guess, and lets the player know when they've won or lost.

The project was built as a Python fundamentals exercise, then organized into a proper package with separated concerns (game rules vs. console I/O) and a unit test suite, so it can be run, tested, extended, or installed like a real Python project.

**Core concepts used:** `random`, `while` loops, `if / else`, strings, lists.

## ✨ Features

- 🎲 Randomly selects a word from 5 predefined words each round
- ⌨️ Validated console input (rejects empty input, numbers, symbols, and repeated guesses)
- 🖼️ ASCII-art hangman figure that updates with every wrong guess
- ❌ Limited to **6** incorrect guesses per round
- 🔁 "Play again?" prompt to replay without restarting the script
- 🧱 Clean architecture: game rules are fully decoupled from console I/O
- ✅ 16 unit tests covering word selection, masking, and win/loss logic
- 📦 Installable as a package (`pip install .`) with a `hangman` console command
- 🚫 Zero runtime dependencies — standard library only

## 🗂️ Project Structure

```
hangman-game/
├── hangman/                # Core package
│   ├── __init__.py         # Public API exports
│   ├── __main__.py         # Enables `python -m hangman`
│   ├── words.py            # Word bank + random word selection
│   ├── art.py               # ASCII hangman stages
│   ├── game.py               # I/O-free game rules (HangmanGame class)
│   └── cli.py                 # Console interface (input/print)
├── tests/
│   ├── __init__.py
│   └── test_game.py          # Unit tests for game logic
├── main.py                    # Convenience entry point: python3 main.py
├── pyproject.toml             # Packaging metadata
├── requirements.txt           # Optional dev dependency (pytest)
├── README.md                  # Project documentation (this file)
├── CONTRIBUTING.md            # Contribution guidelines
├── screenshot.png             # Sample gameplay screenshot
├── LICENSE                    # MIT License
└── .gitignore
```

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher (standard library only — no packages required to play)

### Run the game

```bash
# Clone the repository
git clone https://github.com/<your-username>/hangman-game.git
cd hangman-game

# Run it directly
python3 main.py

# ...or as a module
python3 -m hangman

# ...or install it as a package and use the `hangman` command
pip install .
hangman
```

## 🕹️ How to Play

1. The game picks a secret word and shows you how many letters it has.
2. Type a single letter and press **Enter** to guess.
3. If the letter is in the word, it's revealed in its correct position(s).
4. If the letter is **not** in the word, you lose one of your 6 attempts and the hangman figure grows.
5. Guess the whole word before running out of attempts to win.
6. After each round, choose whether to play again.

## 💻 Example Gameplay

```
========================================
      WELCOME TO HANGMAN
========================================
The word has 6 letters. You have 6 incorrect guesses allowed.

   ------
   |    |
   |
   |
   |
   |
---------

Word: _ _ _ _ _ _
Incorrect guesses left: 6
----------------------------------------
Guess a letter: p
Good guess! 'p' is in the word.

Word: p _ _ _ _ _
Incorrect guesses left: 6
Guessed letters: p
----------------------------------------
...
Congratulations! You guessed the word: 'python'
You win!
```

## 🧪 Running Tests

```bash
python3 -m unittest discover -v
```

or, using pytest:

```bash
pip install -r requirements.txt
pytest
```

All core game logic (word selection, letter masking, win/loss detection, and input validation) is covered by unit tests in `tests/test_game.py`.

## 🛠️ Customization

Want to change the word list or difficulty? Edit `hangman/words.py`:

```python
WORDS = ["python", "hangman", "keyboard", "developer", "algorithm"]
```

Want to change the number of allowed wrong guesses? Pass `max_attempts` when constructing the game, or edit the stages in `hangman/art.py` (the number of allowed attempts equals the number of hangman drawing stages minus one).

## 🧩 Architecture Notes

The game logic and the console interface are intentionally kept separate:

| Module            | Responsibility                                           |
|--------------------|-----------------------------------------------------------|
| `hangman/words.py`  | Word bank and random word selection                      |
| `hangman/art.py`    | ASCII-art stages for the hangman figure                  |
| `hangman/game.py`   | `HangmanGame` — pure game rules, no `input()`/`print()`  |
| `hangman/cli.py`    | Console loop — reads input, prints state, drives the game |

This separation means `HangmanGame` can be unit tested directly (see `tests/test_game.py`) and reused by a different front end — a GUI, a web app, a Discord bot — without changing any game logic.

## 🗺️ Possible Improvements

- [ ] Add difficulty levels (easy/medium/hard word lists)
- [ ] Add a scoring system across multiple rounds
- [ ] Load words from an external file or API
- [ ] Add colored terminal output
- [ ] Build a GUI version with Tkinter or a web version with Flask

## 🤝 Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for setup instructions and guidelines.

## 📄 License

This project is licensed under the [MIT License](LICENSE) — feel free to use, modify, and share it.

## 🙋 Author

**Anas Hasnain**
- LinkedIn: [anas-hasnain-a28277323](https://www.linkedin.com/in/anas-hasnain-a28277323)
- Instagram: [@anashasnain_333](https://instagram.com/anashasnain_333)

---

⭐ If you found this project helpful, consider giving it a star on GitHub!
