"""
Program: Flashcard Study Tool

Description: This program is an interactive study tool, 
it quizzes the user, validates their input, tracks their score
and gives them the option to retry any cards they missed.

Author: [Jenasi Santana]
Date: 

Product Backlog: 

-create flashcard questions and answers and display instructions (MVP)
-Ask each question, check if each input is correct and keep track of score (MVP)
-make sure the users answers are valid; no blank answers or invalid choice causes error (MVP)
-save missed questions and let the user have the option to retry (MVP)
-shuffle cards for each round; randomizing 
"""


def get_valid_choice(prompt):
    """Prompt the user until they enter a valid 'y' or 'n' response."""
    while True:
        choice = input(prompt).strip().lower()
        if choice in ("y", "n"):
            return choice
        print("Invalid input. Please enter 'y' for yes or 'n' for no.")


def run_flashcards(cards):
    """Quiz the user on a dictionary of flashcards and return missed items."""
    score = 0
    missed = {}

    for term, definition in cards.items():
        print(f"\nQuestion: {term}")
        user_answer = input("Your answer: ").strip()

        # Prevent blank submissions
        while not user_answer:
            user_answer = input("Answer cannot be blank. Try again: ").strip()

        if user_answer.lower() == definition.lower():
            print("Correct!")
            score += 1
        else:
            print(f"Not quite. The correct answer is: {definition}")
            missed[term] = definition

    print(f"\nRound Complete! You scored {score} out of {len(cards)}.")
    return missed


def main():
    """Run the main flashcard study loop and handle retry rounds."""
    print("=== Welcome to Flashcard Study Tool! ===")
    print("Type the correct answer for each prompt.\n")

  
