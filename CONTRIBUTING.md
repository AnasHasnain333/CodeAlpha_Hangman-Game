# Contributing to Hangman Game

Thanks for considering a contribution! This is a small, beginner-friendly
project, and improvements are welcome.

## Getting Started

1. Fork the repository and clone your fork.
2. (Optional) Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```
3. Install dev dependencies (only needed for `pytest`):
   ```bash
   pip install -r requirements.txt
   ```

## Running the Game

```bash
python3 main.py
# or, if installed as a package:
python3 -m hangman
```

## Running Tests

```bash
python3 -m unittest discover -v
# or
pytest
```

Please make sure all tests pass before opening a pull request, and add new
tests for any new behavior.

## Code Style

- Keep functions small and focused (single responsibility).
- Prefer clear variable names over comments explaining unclear ones.
- Core game rules live in `hangman/game.py` and should stay free of
  `input()`/`print()` calls — all console I/O belongs in `hangman/cli.py`.
- Add a short docstring to any new public function or class.

## Submitting Changes

1. Create a feature branch: `git checkout -b feature/my-improvement`.
2. Make your changes and add/update tests.
3. Commit with a clear message describing the change.
4. Push and open a pull request describing what you changed and why.

## Ideas for Contributions

See the "Possible Improvements" section in `README.md` for a list of good
first issues (difficulty levels, scoring, external word lists, colored
output, GUI/web port, etc.).
