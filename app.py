from flask import Flask, render_template, request
import sqlite3
import os
import google.generativeai as genai
from datetime import datetime

#-- CONFIG--
app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Gemini API Key
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

#-- DATABASE --
def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS doubts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            answer TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

#-- AI FUNCTION --
def get_ai_answer(question):
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(question)
    return response.text

#-- ROUTES --

@app.route("/")
def home():
    return render_template("index.html")

#-- ASK TEXT DOUBT --
@app.route("/ask", methods=["GET", "POST"])
def ask():
    if request.method == "POST":
        question = request.form.get("question")
        answer = get_ai_answer(question)

        # save to database
        conn = get_db_connection()
        conn.execute(
            "INSERT INTO doubts (question, answer, created_at) VALUES (?, ?, ?)",
            (question, answer, datetime.now())
        )
        conn.commit()
        conn.close()

        return render_template("answer.html", question=question, answer=answer)

    return render_template("ask.html")

# -- IMAGE DOUBT --
@app.route("/ask-image", methods=["POST"])
def ask_image():
    image = request.files["image"]

    from werkzeug.utils import secure_filename
    filename = secure_filename(image.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)


    prompt = "Solve this student doubt clearly and step by step."
    model = genai.GenerativeModel("gemini-1.5-flash")

    response = model.generate_content([
        prompt,
        {"mime_type": "image/jpeg", "data": open(filepath, "rb").read()}
    ])

    answer = response.text

    # save image-based doubt
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO doubts (question, answer, created_at) VALUES (?, ?, ?)",
        ("Image based doubt", answer, datetime.now())
    )
    conn.commit()
    conn.close()

    return render_template("answer.html",
                           question="Image based doubt",
                           answer=answer)

#-- HISTORY --
@app.route("/history")
def history():
    conn = get_db_connection()
    doubts = conn.execute(
        "SELECT * FROM doubts ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return render_template("history.html", doubts=doubts)

#-- RUN --
if __name__ == "__main__":
   
 app.run(host="0.0.0.0", port=10000)
