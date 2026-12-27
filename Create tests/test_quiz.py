
from models import Question, Deck


def test_answer_checking():
    q = Question("Capital of India?", "Delhi")
    assert q.check("delhi")
    assert q.check(" Delhi ")
    assert not q.check("Mumbai")

def test_multiple_choice():
    q = Question(
        "Which keyword defines a function?",
        "B",
        ["A) class", "B) def", "C) return", "D) import"]
    )

    assert q.check("B")
    assert not q.check("A")


def test_deck_loading():
    deck = Deck("Python", [
        {
            "text": "What is Python?",
            "answer": "Language"
        }
    ])

    assert deck.name == "Python"
    assert len(deck.questions) == 1

