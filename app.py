
from flask import (
    Flask, render_template, request,
    redirect, url_for, session
)

from models import Deck
from storage import load_decks, load_progress, save_progress

app = Flask(__name__)
app.secret_key = "change-this-to-a-random-secret"