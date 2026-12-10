import random

word_list = ["happy", "python", "banana", "computer", "testimony"]

correct_word = random.choice(word_list)
guessed_letters = []
attempts = 6

display = "_" * len(correct_word)

print("Welcome to Hangman!")
print(display)

while attempts > 0 and "_" in display:

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You have already guessed this letter.")
        continue

    guessed_letters.append(guess)

    if guess in correct_word:
        print("Correct Guess!")
    else:
        print("Incorrect Guess!")
        attempts -= 1

    display = ""

    for letter in correct_word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"

    print(display)
    print(f"Lives remaining: {attempts}")

if "_" not in display:
    print("You win!")
else:
    print("Game Over! You lose.")
    print(f"The correct word was {correct_word}.")