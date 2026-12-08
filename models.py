
class Question:
    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices or []

    def check(self, answer):
        return answer.strip().lower() == self.answer.strip().lower()


class Deck:
    def __init__(self, name, questions):
        self.name = name
        self.questions = [
            Question(
                q["text"],
                q["answer"],
                q.get("choices", [])
            )
            for q in questions
        ]


class QuizSession:
    def __init__(self, deck):
        self.deck = deck
        self.score = 0
        self.total = len(deck.questions)

    def play(self):
        import random

        questions = self.deck.questions.copy()
        random.shuffle(questions)

        for q in questions:
            print("\n" + q.text)

            for choice in q.choices:
                print(choice)

            answer = input("Your answer: ")

            if q.check(answer):
                print("Correct!")
                self.score += 1
            else:
                print("Wrong! Correct answer:", q.answer)

        return {
            "deck": self.deck.name,
            "score": self.score,
            "total": self.total
        }
