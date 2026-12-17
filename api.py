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