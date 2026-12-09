
import json
from pathlib import Path
from datetime import datetime

PROGRESS_FILE = Path("progress.json")


def load_decks():
    with open("decks.json", "r", encoding="utf-8") as file:
        return json.load(file)


def load_progress():
    if not PROGRESS_FILE.exists():
        return {}

    with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_progress(name, result):
    progress = load_progress()

    progress.setdefault(name, [])

    result["date"] = datetime.now().isoformat()
    progress[name].append(result)

    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=4)