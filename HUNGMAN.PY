import random

# Predefined word list
WORDS = ["python", "guitar", "jungle", "castle", "rocket"]

# Hangman ASCII art stages (0 = start, 6 = dead)
HANGMAN_STAGES = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
========="""
]


def display_state(word, guessed_letters, wrong_guesses):
    """Display the current game state."""
    print(HANGMAN_STAGES[wrong_guesses])
    print(f"\nWrong guesses left: {6 - wrong_guesses}")

    # Show guessed wrong letters
    wrong_letters = [l for l in guessed_letters if l not in word]
    if wrong_letters:
        print(f"Wrong letters: {', '.join(sorted(wrong_letters))}")

    # Show word with blanks
    display_word = " ".join(letter if letter in guessed_letters else "_" for letter in word)
    print(f"\nWord: {display_word}\n")


def get_player_guess(guessed_letters):
    """Prompt the player for a valid, new letter guess."""
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1:
            print("Please enter exactly one letter.")
        elif not guess.isalpha():
            print("Please enter a letter (a-z).")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
        else:
            return guess


def play_hangman():
    """Run a single game of Hangman."""
    word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 6

    print("\n" + "=" * 40)
    print("       WELCOME TO HANGMAN!")
    print("=" * 40)
    print(f"The word has {len(word)} letters. Good luck!\n")

    while wrong_guesses < max_wrong:
        display_state(word, guessed_letters, wrong_guesses)

        # Check win condition
        if all(letter in guessed_letters for letter in word):
            print(f"🎉 Congratulations! You guessed the word: '{word.upper()}'")
            return True

        guess = get_player_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            print(f"  ✓ Nice! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"  ✗ Nope! '{guess}' is not in the word.")

    # Loss — show final state
    display_state(word, guessed_letters, wrong_guesses)
    print(f"💀 Game over! The word was: '{word.upper()}'")
    return False


def main():
    """Main loop — allows replaying."""
    while True:
        play_hangman()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("\nThanks for playing! Goodbye 👋")
            break


if __name__ == "__main__":
    main()