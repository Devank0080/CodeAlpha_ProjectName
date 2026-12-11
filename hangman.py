import random

WORDS = ["python", "coding", "laptop", "keyboard", "program"]
MAX_WRONG = 6


def display_word(word, guessed):
    shown = []
    for letter in word:
        if letter in guessed:
            shown.append(letter)
        else:
            shown.append("_")
    return " ".join(shown)


def main():
    word = random.choice(WORDS)
    guessed = []
    wrong = 0

    print("Welcome to Hangman!")
    print("Guess the word one letter at a time. You have 6 wrong guesses.")

    while wrong < MAX_WRONG:
        print("\nWord:", display_word(word, guessed))
        print("Wrong guesses left:", MAX_WRONG - wrong)
        print("Guessed letters:", " ".join(guessed))

        guess = input("Enter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed:
            print("You already guessed that letter.")
        else:
            guessed.append(guess)
            if guess in word:
                print("Good guess!")
            else:
                wrong += 1
                print("Wrong guess!")

        if "_" not in display_word(word, guessed):
            print("\nWord:", display_word(word, guessed))
            print("Congratulations! You won!")
            break
    else:
        print("\nGame over! The word was:", word)


if __name__ == "__main__":
    main()