
import random

words = ["python", "computer", "program", "developer", "coding"]

secret_word = random.choice(words)

print("Welcome to Hangman Game!")
print("Guess the hidden word.")

display = []

for letter in secret_word:
    display.append("_")

print("Word:", " ".join(display))

attempts = 6
guessed_letters = []

while attempts > 0:

    print("\nWord:", " ".join(display))
    print("Remaining attempts:", attempts)

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet!")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct Guess!")

        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess

    else:
        attempts -= 1
        print("Wrong Guess!")

    if "_" not in display:
        print("\nCongratulations! You Won!")
        print("The word was:", secret_word)
        break

if attempts == 0:
    print("\nGame Over!")
    print("The correct word was:", secret_word)
