from models import Deck, QuizSession
from storage import load_decks, save_progress, load_progress


def main():
    name = input("Enter your name: ")

    while True:
        print("\n===== QUIZCRAFT MENU =====")
        print("1. Choose deck and play")
        print("2. View my stats")
        print("3. Quit")

        choice = input("Choose option: ")

        if choice == "1":
            data = load_decks()

            print("\nAvailable decks:")
            for deck_name in data:
                print("-", deck_name)

            selected = input("Enter deck name: ")

            if selected not in data:
                print("Deck not found!")
                continue

            deck = Deck(selected, data[selected])
            session = QuizSession(deck)
            result = session.play()

            save_progress(name, result)
