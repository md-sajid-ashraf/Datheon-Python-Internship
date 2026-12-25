import random

# Read words from a file and select a random word
with open("words.txt", "r") as file:
    secretWords = file.read().split()

secretWords = secretWords[:10000]

# Select a random word from the list of secret words
originalWord = random.choice(secretWords).upper()

MAX_TRIES = 6  # Set the maximum number of incorrect guesses allowed

# Index = number of mistakes made (0 to 6)
PARTS = [
    (" ", " ", " "),
    ("O", " ", " "),
    ("O", " | ", " "),
    ("O", "/| ", " "),
    ("O", "/|\\", " "),
    ("O", "/|\\", "/  "),
    ("O", "/|\\", "/ \\"),
]

STAGES = [
    "\n".join(
        [
            "  +---+",
            "  |   |",
            f"  {head}   |",
            f" {body:<3}  |",
            f" {legs:<3}  |",
            "      |",
            "=========",
        ]
    )
    for head, body, legs in PARTS
]

# Track correctly guessed letters in a set and display a masked string
correctly_guessed = set()
wrong_letters = set()
print("\n======= Welcome to Hangman! =======")
print(f"The word has {len(originalWord)} letters.")
print(f"You have {MAX_TRIES} tries to guess the word.")
print("You can guess one letter at a time. Good luck!\n")

print("Let's begin!\n")

# Main game loop
while MAX_TRIES > 0:

    # Display the  masked word
    masked_word = " ".join(
        letter.upper() if letter.upper() in correctly_guessed else "_"
        for letter in originalWord
    )
    print(STAGES[6 - MAX_TRIES])
    print(f"Word: {masked_word}")
    print("Wrong letters:", " ".join(sorted(wrong_letters)))

    # Check if the player has guessed all letters
    if all(letter.upper() in correctly_guessed for letter in originalWord):
        print(f"Congratulations! You've guessed the word: {originalWord}")
        break

    # Take input from the user for a letter guess
    guess = input("Guess a letter: ").upper()

    # Validate the input to ensure it's a single alphabetic character
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input. Please enter a single letter.\n")
        continue

    # Check if the letter has already been guessed
    if guess in correctly_guessed or guess in wrong_letters:
        print(f"You've already guessed '{guess}'. Try a different letter.\n")
        continue

    # Check if the guessed letter is in the original word
    if guess in originalWord.upper():
        correctly_guessed.add(guess)
        print(f"Correct! {guess} is in the word.\n")
    else:
        print(f"Incorrect! {guess} is not in the word.\n")
        wrong_letters.add(guess)
        MAX_TRIES -= 1
        print(STAGES[6 - MAX_TRIES])  # Display the corresponding ASCII stage art
        print(f"You have {MAX_TRIES} tries left.\n")

    if MAX_TRIES == 0:
        print(f"Game over! The word was {originalWord.upper()}.")
        break
