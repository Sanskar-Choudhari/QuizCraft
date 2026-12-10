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

        