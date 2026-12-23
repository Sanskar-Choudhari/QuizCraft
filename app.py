
from flask import (
    Flask, render_template, request,
    redirect, url_for, session
)

from models import Deck
from storage import load_decks, load_progress, save_progress

app = Flask(__name__)
app.secret_key = "change-this-to-a-random-secret"

@app.route("/")
def home():
    decks = load_decks()
    return render_template("index.html", decks=decks)

@app.route("/play/<deck>", methods=["GET", "POST"])
def play(deck):
    data = load_decks()

    if deck not in data:
        return "Deck not found", 404

    if request.method == "GET":
        session["deck"] = deck
        session["question_number"] = 0
        session["score"] = 0
        session["mistakes"] = []
        return redirect(url_for("play", deck=deck))

    questions = data[deck]
    number = session.get("question_number", 0)

    if number >= len(questions):
        return redirect(url_for("result"))

    question = questions[number]
    answer = request.form.get("answer", "").strip()

    if answer.lower() == question["answer"].strip().lower():
        session["score"] = session.get("score", 0) + 1
    else:
        mistakes = session.get("mistakes", [])
        mistakes.append(question)
        session["mistakes"] = mistakes

    session["question_number"] = number + 1

    if number + 1 >= len(questions):
        return redirect(url_for("result"))

    return redirect(url_for("play", deck=deck))

@app.route("/question/<deck>")
def question(deck):
    data = load_decks()
    questions = data[deck]
    number = session.get("question_number", 0)

    if number >= len(questions):
        return redirect(url_for("result"))

    return render_template(
        "quiz.html",
        question=questions[number],
        number=number + 1,
        total=len(questions),
        deck=deck
    )

@app.route("/result")
def result():
    deck = session.get("deck")
    data = load_decks()

    total = len(data.get(deck, []))
    score = session.get("score", 0)

    result_data = {
        "deck": deck,
        "score": score,
        "total": total
    }

    save_progress(
        session.get("player", "Guest"),
        result_data
    )

    return render_template(
        "result.html",
        score=score,
        total=total,
        mistakes=session.get("mistakes", [])
    )

    @app.route("/stats")
def stats():
    progress = load_progress()
    player = session.get("player", "Guest")

    return render_template(
        "stats.html",
        records=progress.get(player, [])
    )


if __name__ == "__main__":
    app.run(debug=True)
