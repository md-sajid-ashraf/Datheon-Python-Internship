# Python Programming Internship Tasks

This repository contains two Python console applications completed for the Datheon Python Programming Internship.

## Projects

| Task   | Directory | Description |
|--------|-----------|-------------|
| Task 1 | [Task-1 Hangman Word Guessing Game](./Task-1%20Hangman%20Word%20Guessing%20Game/) | A terminal-based Hangman game with random words, input validation, and ASCII drawing stages. |


## Task 1: Hangman Word Guessing Game

### Overview

The player guesses letters to reveal a randomly selected word. The game allows six incorrect guesses and displays the Hangman stage after each incorrect attempt.

### Recommended Tools:
- Python 3
- VS Code / PyCharm
- Standard Library (random)

### Features

- Random word selection from `words.txt`
- Six incorrect guesses
- Letter and duplicate-input validation
- Display of correctly guessed letters and previously guessed wrong letters
- ASCII Hangman stages
- Win and loss messages

### Files

- `hangman.py` — Main game program
- `words.txt` — Source of words used by the game
- `Words.pdf` — Reference word document

### Run

```powershell
cd "Task-1 Hangman Word Guessing Game"
python hangman.py
```

Enter one letter at a time. Repeat guesses and non-alphabetic inputs are rejected.
