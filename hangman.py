import random

# Predefined list of 5 words
words = ["apple", "banana", "mango", "orange", "grapes"]
word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_guesses = 6

print("Welcome to Hangman Game!")

while incorrect_guesses < max_guesses:
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses left:", max_guesses - incorrect_guesses)

    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess not in word:
        incorrect_guesses += 1
        print("Wrong guess!")
    else:
        print("Correct guess!")

    if all(letter in guessed_letters for letter in word):
        print("\n🎉 You won! The word was:", word)
        break

if incorrect_guesses == max_guesses:
    print("\n😢 You lost! The word was:", word)

