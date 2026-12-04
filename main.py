"""
Program: Flashcard Study Tool

Description: This program is an interactive study tool, 
it quizzes the user, validates their input, tracks their score
and gives them the option to retry any cards they missed.

Author: [Jenasi Santana]
Date: 12/4/2026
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
    print("=== Welcome to Flashcard Study Buddy ===")
    print("Type the correct answer for each prompt.\n")

    # Customize this dictionary with your own study topic!
    flashcards = {
        "Which planet in our solar system has the most moons?": "Saturn",
        "Which river is the longest in the world?": "Nile",
        "What is the largest mammal in the world?": "Blue Whale",
        "What is the currency of Japan?": "Yen",
        "What is the chemical symbol for gold?": "Au",
    }

    current_deck = flashcards

    while True:
        missed_cards = run_flashcards(current_deck)

        if not missed_cards:
            print("Amazing job! You mastered every card!")
            break

        retry = get_valid_choice(
            f"\nYou missed {len(missed_cards)} card(s). Retry missed ones? (y/n): "
        )
        if retry == "y":
            current_deck = missed_cards
        else:
            print("Great study session! Goodbye.")
            break


if __name__ == "__main__":
    main()

