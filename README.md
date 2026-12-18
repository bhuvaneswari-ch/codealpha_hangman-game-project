# Hangman Game (Python)

## Project Type
Console-Based Python Application

## Project Description
A simple, beginner-friendly, text-based Hangman game written in Python. The computer randomly picks one hidden word from a predefined list of five words, and the player tries to guess the word one letter at a time before running out of 6 incorrect attempts.

## Features of the Game
- Randomly selects a secret word from a predefined list of 5 words (`python`, `planet`, `garden`, `coding`, `window`).
- Displays the hidden word using underscores (`_`) and reveals matching letters in their correct positions as you guess them.
- Allows up to 6 incorrect guesses and tracks remaining attempts after every turn.
- Shows previously guessed letters in alphabetical order.
- Prevents repeated guesses from being penalized again.
- Validates user input to accept only a single alphabetic character (ignoring extra whitespace and letter case).
- Displays the final word, win or game-over message, and the correct word when the game ends.

## Technologies Used
- **Python 3** (standard library only, no external dependencies)
- **`random` module** (built-in)

## Python Concepts Used
- Built-in `random` module (`random.choice()`)
- Variables and basic operators (`-=`, `len()`, `sorted()`)
- Strings and string methods (`.strip()`, `.lower()`, `.isalpha()`, `.join()`)
- Lists and list operations (creating lists, indexing, `.append()`, membership checks with `in`)
- `while` loop for the main game loop
- `for` loop with `range()` to reveal matched letters
- `if-elif-else` conditional statements for input validation and game logic
- Console input and output (`input()` and `print()`)

## How to Run the Project

1. Make sure **Python 3** is installed on your system.
2. Open a terminal or command prompt and navigate to the project folder:
   ```bash
   cd "c:\Users\chbhu\Hangman game-python"
   ```
3. Run the game:
   ```bash
   python hangman.py
   ```
4. Follow the on-screen prompts to guess one letter at a time until you solve the word or run out of attempts.
