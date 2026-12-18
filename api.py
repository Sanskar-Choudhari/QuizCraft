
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