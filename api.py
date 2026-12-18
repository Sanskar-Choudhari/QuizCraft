
import requests
import html
import random

from models import Question


def fetch_questions(amount, difficulty=None):
    url = "https://opentdb.com/api.php"

    params = {
        "amount": amount,
        "type": "multiple"
    }

    if difficulty:
        params["difficulty"] = difficulty

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if data.get("response_code") != 0:
            print("No questions available from API.")
            return []

        questions = []

        for item in data["results"]:
            correct = html.unescape(item["correct_answer"])

            incorrect = [
                html.unescape(a)
                for a in item["incorrect_answers"]
            ]

            choices = incorrect + [correct]
            random.shuffle(choices)

            letters = ["A", "B", "C", "D"]
            correct_letter = letters[choices.index(correct)]

            formatted_choices = [
                f"{letter}) {choice}"
                for letter, choice in zip(letters, choices)
            ]

            question = Question(
                html.unescape(item["question"]),
                correct_letter,
                formatted_choices
            )

            questions.append(question)

        return questions

    except requests.RequestException:
        print("Internet unavailable. Use your local decks instead.")
        return []
