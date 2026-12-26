
from models import Question, Deck


def test_answer_checking():
    q = Question("Capital of India?", "Delhi")
    assert q.check("delhi")
    assert q.check(" Delhi ")
    assert not q.check("Mumbai")

