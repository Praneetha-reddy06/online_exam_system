from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)

app.secret_key = "secret"

# Store questions
questions = [
    {
        "id": 1,
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    {
        "id": 2,
        "question": "Capital of India?",
        "options": ["Delhi", "Mumbai", "Chennai", "Kolkata"],
        "answer": "Delhi"
    }
]
# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("home.html")

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["user"] = request.form["username"]
        return redirect(url_for("dashboard"))
    return render_template("login.html")

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html")

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

# ---------------- ADD QUESTION ----------------
@app.route("/add_question", methods=["GET", "POST"])
def add_question():
    if request.method == "POST":
        question = request.form["question"]
        option1 = request.form["option1"]
        option2 = request.form["option2"]
        option3 = request.form["option3"]
        option4 = request.form["option4"]
        correct = request.form["correct"]

        questions.append({
            "question": question,
            "option1": option1,
            "option2": option2,
            "option3": option3,
            "option4": option4,
            "correct": correct
        })

        return redirect(url_for("add_question"))

    return render_template("add_question.html", questions=questions)

# ---------------- EXAM ----------------
@app.route("/exam", methods=["GET", "POST"])
def exam():
    if request.method == "POST":
        score = 0

        for q in questions:
            selected = request.form.get(str(q["id"]))

            if selected == q["answer"]:
                score += 1

        return render_template("result.html",
                               score=score,
                               total=len(questions))

    return render_template("exam.html", questions=questions)
# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)