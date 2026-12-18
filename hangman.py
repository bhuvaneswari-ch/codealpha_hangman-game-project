import random

# 1. Predefined list containing exactly 5 words
words = ["python", "planet", "garden", "coding", "window"]

# 2. Randomly select one word
secret_word = random.choice(words)

# 3. Hide all letters
hidden_word = ["_"] * len(secret_word)

# 4. Initialize variables
remaining_attempts = 6
guessed_letters = []

# 5. Welcome message
print("====================================")
print("       WELCOME TO HANGMAN GAME      ")
print("====================================")
print("Guess the hidden word one letter at a time.")
print("You have 6 incorrect attempts.\n")

# 6. Main game loop
while remaining_attempts > 0 and "_" in hidden_word:

    print("Word:", " ".join(hidden_word))
    print("Remaining attempts:", remaining_attempts)

    if guessed_letters:
        print("Guessed letters:", ", ".join(sorted(guessed_letters)))
    else:
        print("Guessed letters: None")

    # Get player input
    guess = input("\nEnter a letter: ").strip().lower()

    # 7. Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Enter a single alphabet letter.\n")

    elif guess in guessed_letters:
        print("You already guessed this letter. Try another!\n")

    elif guess in secret_word:
        guessed_letters.append(guess)
        print("Correct guess!")

        # Reveal matching letters
        for index in range(len(secret_word)):
            if secret_word[index] == guess:
                hidden_word[index] = guess

        print("Remaining attempts:", remaining_attempts, "\n")

    else:
        guessed_letters.append(guess)
        remaining_attempts -= 1

        print("Wrong guess!")
        print("Remaining attempts:", remaining_attempts, "\n")

# 8. Final result
print("====================================")
print("Final word:", " ".join(hidden_word))

if "_" not in hidden_word:
    print("CONGRATULATIONS! YOU WON!")
else:
    print("GAME OVER! BETTER LUCK NEXT TIME!")

print("The correct word was:", secret_word)
print("====================================")
