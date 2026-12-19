
from models import Deck, QuizSession
from storage import load_decks, save_progress, load_progress
from api import fetch_questions

def main():
    name = input("Enter your name: ")

    while True:
        print("\n===== QUIZCRAFT MENU =====")
        print("1. Choose deck and play")
        print("2. View my stats")
        print("3. Quit")
        print("4. Online Quiz")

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

        elif choice == "2":
            progress = load_progress()
            records = progress.get(name, [])

            if not records:
                print("No quiz history yet.")
                continue

            stats = {}

            for record in records:
                deck_name = record["deck"]
                stats.setdefault(deck_name, [])
                stats[deck_name].append(record)

            for deck_name, attempts in stats.items():
                best = max(
                    r["score"] / r["total"] * 100
                    if r["total"] else 0
                    for r in attempts
                )

                print(f"\n{deck_name}")
                print("Attempts:", len(attempts))
                print(f"Best score: {best:.2f}%")

        elif choice == "3":
            print("Thank you for using QuizCraft!")
            break

        elif choice == "4":
            amount = int(input("Number of questions: "))
            difficulty = input(
                "Difficulty (easy/medium/hard): "
            ).lower()
        
            questions = fetch_questions(amount, difficulty)

            if questions:
                    online_deck = Deck("Online Quiz", [])
                    online_deck.questions = questions

                    session = QuizSession(online_deck)
                    result = session.play()
                    save_progress(name, result)
            else:
                print("Please use your local decks instead.")

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
