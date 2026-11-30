
import random


def load_questions(path):
    """Load questions and answers from the text file."""
    questions = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                if not line:
                    continue

                if "|" not in line:
                    print(f"Warning: Skipping invalid line {line_number}")
                    continue

                question, answer = line.split("|", 1)

                if not question.strip() or not answer.strip():
                    print(f"Warning: Skipping empty entry on line {line_number}")
                    continue

                questions.append({
                    "question": question.strip(),
                    "answer": answer.strip()
                })

    except FileNotFoundError:
        print("Error: questions.txt not found.")

    return questions


def ask_question(q):
    """Ask one question and return whether the answer is correct."""
    print("\n" + q["question"])
    user_answer = input("Your answer: ")

    correct_answer = q["answer"]

    if user_answer.strip().lower() == correct_answer.strip().lower():
        print("Correct!")
        return True

    print("Incorrect!")
    print("Correct answer:", correct_answer)
    return False


def show_score(score, total, wrong_answers):
    """Display final quiz results."""
    percentage = (score / total * 100) if total else 0

    print("\n========== QUIZ RESULTS ==========")
    print(f"Total questions: {total}")
    print(f"Correct answers: {score}")
    print(f"Wrong answers: {total - score}")
    print(f"Percentage: {percentage:.2f}%")

    if wrong_answers:
        print("\nQuestions you got wrong:")

        for item in wrong_answers:
            print("Question:", item["question"])
            print("Correct answer:", item["answer"])
    else:
        print("\nExcellent! All answers are correct!")


def play_quiz():
    questions = load_questions("questions.txt")

    if not questions:
        print("No valid questions available.")
        return

    random.shuffle(questions)

    while True:
        try:
            total = int(input(
                f"\nHow many questions do you want? (1-{len(questions)}): "
            ))

            if 1 <= total <= len(questions):
                break

            print("Please enter a valid number.")

        except ValueError:
            print("Please enter a number.")

    selected_questions = questions[:total]

    score = 0
    wrong_answers = []

    for q in selected_questions:
        if ask_question(q):
            score += 1
        else:
            wrong_answers.append(q)

    show_score(score, total, wrong_answers)


def main():
    print("================================")
    print("       WELCOME TO QUIZCRAFT")
    print("================================")

    while True:
        play_quiz()

        again = input("\nPlay again? (y/n): ").strip().lower()

        if again != "y":
            print("\nThank you for playing QuizCraft!")
            break


if __name__ == "__main__":
    main()
