import os
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "change-this-to-a-secure-random-key"

# Image upload settings
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "images")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
ALLOWED_EXT = {"png", "jpg", "jpeg", "gif"}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXT

# Levels and accepted answers (lowercase)
QUESTIONS = [
    {
        "title": "LEVEL 1: THE ORIGIN",
        "question": "Where did we have our first date?",
        "answers": ["esplanade"],
    },
    {
        "title": "LEVEL 2: BATTLE BUDDIES",
        "question": "What is our favorite game to play together?",
        "answers": ["mobile legends", "ml"],
    },
    {
        "title": "LEVEL 3: PRIVATE SCREENING",
        "question": "What app do we use for our private movie nights?",
        "answers": ["lok lok", "loklok"],
    },
    {
        "title": "LEVEL 4: THE FINAL KEY",
        "question": "What do we always say before sleeping, aside from goodnight?",
        "answers": ["i love you"],
    },
]


@app.route("/")
def index():
    level = session.get("level", 0)
    show_success = session.pop("show_success", False)
    if level >= len(QUESTIONS):
        return redirect(url_for("finale"))
    q = QUESTIONS[level]
    return render_template("index.html", level=level + 1, title=q["title"], question=q["question"], show_success=show_success)


@app.route("/answer", methods=["POST"])
def answer():
    level = session.get("level", 0)
    if level >= len(QUESTIONS):
        return redirect(url_for("finale"))

    user_ans = request.form.get("answer", "").lower().strip()
    q = QUESTIONS[level]

    if any(a in user_ans for a in q["answers"]):
        session["level"] = level + 1
        session["show_success"] = True
        if session["level"] >= len(QUESTIONS):
            return redirect(url_for("finale"))
        return redirect(url_for("index"))
    else:
        hint = "Type 'hint' for a clue." if "hint" not in user_ans else "💡 HINT: " + get_hint(level)
        return render_template("index.html", level=level + 1, title=q["title"], question=q["question"], error="Try again.", hint=hint)


def get_hint(level):
    hints = [
        "It's a beautiful walk by the water.",
        "Welcome to the Land of Dawn!",
        "It starts with L and we watch everything there.",
        "Three simple words we never miss.",
    ]
    return hints[level] if 0 <= level < len(hints) else "Keep going."


@app.route("/finale")
def finale():
    # Reset session so the game can be replayed
    session.pop("level", None)
    # Prefer a local uploaded image if available
    local_path = os.path.join("static", "images", "finale.jpg")
    if os.path.exists(os.path.join(BASE_DIR, local_path)):
        image_url = url_for('static', filename='images/finale.jpg')
    else:
        # Fallback external image
        image_url = "https://images.unsplash.com/photo-1517816743773-6e0fd518b4a6?auto=format&fit=crop&w=1350&q=80"
    return render_template("finale.html", image_url=image_url)


@app.route('/upload', methods=["POST"])
def upload():
    # Simple endpoint to upload a custom finale image (saved as finale.jpg)
    if 'file' not in request.files:
        return redirect(url_for('finale'))
    file = request.files['file']
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Save as a fixed filename to be used by the finale
        save_path = os.path.join(UPLOAD_FOLDER, 'finale.jpg')
        file.save(save_path)
    return redirect(url_for('finale'))


if __name__ == "__main__":
    app.run(debug=True)
