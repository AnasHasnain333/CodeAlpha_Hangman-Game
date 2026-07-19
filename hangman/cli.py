"""
cli.py
------
Console (text-based) front end for the Hangman game. Handles all
input()/print() interaction and delegates game rules to HangmanGame.
"""

from .art import HANGMAN_STAGES
from .game import HangmanGame, InvalidGuessError

DIVIDER = "-" * 40


def print_status(game: HangmanGame) -> None:
    """Print the hangman figure, word progress, and guess history."""
    print(HANGMAN_STAGES[game.wrong_guesses])
    print("Word:", game.display_word)
    print(f"Incorrect guesses left: {game.attempts_remaining}")
    if game.guessed_letters:
        print("Guessed letters:", ", ".join(sorted(game.guessed_letters)))
    print(DIVIDER)


def prompt_for_guess(game: HangmanGame) -> str:
    """Repeatedly prompt the player until a valid new letter is entered."""
    while True:
        raw = input("Guess a letter: ")
        try:
            # Validate against the game (raises InvalidGuessError if bad),
            # but don't apply it yet — that happens in the caller.
            letter = raw.lower().strip()
            if len(letter) != 1 or not letter.isalpha():
                raise InvalidGuessError("Please enter a single alphabet letter.")
            if letter in game.guessed_letters:
                raise InvalidGuessError(
                    f"You already guessed '{letter}'. Try a different letter."
                )
            return letter
        except InvalidGuessError as exc:
            print(f"{exc}\n")


def play_round() -> None:
    """Play a single round of Hangman from start to finish."""
    game = HangmanGame()

    print("=" * 40)
    print("      WELCOME TO HANGMAN")
    print("=" * 40)
    print(
        f"The word has {len(game.word)} letters. "
        f"You have {game.max_attempts} incorrect guesses allowed.\n"
    )

    while not game.is_over:
        print_status(game)

        letter = prompt_for_guess(game)
        correct = game.guess(letter)

        if correct:
            print(f"Good guess! '{letter}' is in the word.\n")
        else:
            print(f"Sorry, '{letter}' is not in the word.\n")

    print_status(game)

    if game.is_won:
        print(f"Congratulations! You guessed the word: '{game.word}'")
        print("You win!")
    else:
        print(f"Game over! You ran out of guesses. The word was: '{game.word}'")


def main() -> None:
    """Entry point: play rounds until the player chooses to stop."""
    play_again = "y"
    while play_again == "y":
        play_round()
        play_again = input("\nPlay again? (y/n): ").lower().strip()
        print()

    print("Thanks for playing Hangman! Goodbye.")


if __name__ == "__main__":
    main()
