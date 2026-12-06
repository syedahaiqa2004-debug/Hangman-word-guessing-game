
import random
import os

# ASCII art for each stage of the hangman
HANGMAN_STAGES = [
    """
     _______
     |     |
     |
     |
     |
     |
    _|_
    """,
    """
     _______
     |     |
     |     O
     |
     |
     |
    _|_
    """,
    """
     _______
     |     |
     |     O
     |     |
     |
     |
    _|_
    """,
    """
     _______
     |     |
     |     O
     |    /|
     |
     |
    _|_
    """,
    """
     _______
     |     |
     |     O
     |    /|\\
     |
     |
    _|_
    """,
    """
     _______
     |     |
     |     O
     |    /|\\
     |    /
     |
    _|_
    """,
    """
     _______
     |     |
     |     O
     |    /|\\
     |    / \\
     |
    _|_
    """
]



def load_words():
    """Load words from the external text file."""

    try:
        file_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "words.txt"
        )

        with open(file_path, "r", encoding="utf-8") as file:
            words = [
                word.strip().lower()
                for word in file
                if word.strip().isalpha()
            ]

        if not words:
            raise ValueError("The word list is empty.")

        return words

    except FileNotFoundError:
        print("Error: words.txt was not found.")
        print("Please place words.txt in the same folder as hangman.py.")
        return []



def display_word(secret_word, guessed_letters):
    """Display correctly guessed letters and hide the rest."""

    displayed = []

    for letter in secret_word:
        if letter in guessed_letters:
            displayed.append(letter.upper())
        else:
            displayed.append("_")

    return " ".join(displayed)


def display_game(incorrect_guesses, secret_word, guessed_letters):
    """Display the gallows and current game information."""

    print(HANGMAN_STAGES[incorrect_guesses])

    print("\nWord:", display_word(secret_word, guessed_letters))

    print("Incorrect attempts remaining:", 6 - incorrect_guesses)

    print(
        "Guessed letters:",
        ", ".join(sorted(guessed_letters)).upper()
        if guessed_letters else "None"
    )


def get_guess(guessed_letters):
    """Get and validate the player's letter."""

    while True:
        guess = input("\nEnter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Please enter a single letter.")
        elif guess in guessed_letters:
            print("You already guessed that letter. Try another one.")
        else:
            return guess


def play_game(words):
    """Main function that controls the Hangman game."""

    secret_word = random.choice(words)

    guessed_letters = set()

    incorrect_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("       WELCOME TO HANGMAN")
    print("================================")

    while incorrect_guesses < max_attempts:

        display_game(
            incorrect_guesses,
            secret_word,
            guessed_letters
        )

        guess = get_guess(guessed_letters)

        guessed_letters.add(guess)

        if guess in secret_word:
            print("\nCorrect guess!")

            if all(letter in guessed_letters for letter in secret_word):
                print("\n================================")
                print("       CONGRATULATIONS!")
                print("================================")
                print("You guessed the word:", secret_word.upper())
                print("You won the game!")
                return

        else:
            incorrect_guesses += 1
            print("\nWrong guess!")

    # Display final gallows after all attempts are used
    display_game(incorrect_guesses, secret_word, guessed_letters)

    print("\n================================")
    print("          GAME OVER")
    print("================================")
    print("The correct word was:", secret_word.upper())
    print("Better luck next time!")


def main():
    """Start the game."""

    words = load_words()

    if words:
        play_game(words)


if __name__ == "__main__":
    main()
