import random

words = ["apple", "banana", "grape", "mango", "peach"]
word = random.choice(words)

guessed = ["_"] * len(word)
attempts = 6
guessed_letters = []

print("Welcome to Hangman!")

while attempts > 0 and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    print("Attempts left:", attempts)

    letter = input("Enter a letter: ").lower()

    if letter in guessed_letters:
        print("Already guessed!")
        continue

    guessed_letters.append(letter)

    if letter in word:
        for i in range(len(word)):
            if word[i] == letter:
                guessed[i] = letter
    else:
        attempts -= 1
        print("Wrong guess!")

if "_" not in guessed:
    print("\nYou won! Word was:", word)
else:
    print("\nYou lost! Word was:", word)