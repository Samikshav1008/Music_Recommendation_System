from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import json
import os

app = Flask(__name__)
app.secret_key = "moodtunes_secret_key_2024"

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

def load_users():
    with open(os.path.join(DATA_DIR, "users.json"), "r") as f:
        return json.load(f)

def save_users(users):
    with open(os.path.join(DATA_DIR, "users.json"), "w") as f:
        json.dump(users, f, indent=2)

def load_songs():
    with open(os.path.join(DATA_DIR, "songs.json"), "r") as f:
        return json.load(f)

@app.route("/")
def welcome():
    return render_template("welcome.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        users = load_users()
        if username in users and users[username] == password:
            session["username"] = username
            return redirect(url_for("chatbot"))
        return render_template("login.html", error="Invalid username or password.")
    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"]
        users = load_users()
        if username in users:
            return render_template("signup.html", error="Username already taken. Please choose another.")
        users[username] = password
        save_users(users)
        return redirect(url_for("login"))
    return render_template("signup.html")

@app.route("/chatbot")
def chatbot():
    if "username" not in session:
        return redirect(url_for("login"))
    return render_template("chatbot.html", username=session["username"])

@app.route("/recommend", methods=["POST"])
def recommend():
    mood = request.json.get("mood", "").lower().strip()
    songs = load_songs()
    recommendations = songs.get(mood, [])
    return jsonify(recommendations)

@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("thank_you"))

@app.route("/thank_you")
def thank_you():
    return render_template("thank_you.html")

if __name__ == "__main__":
    app.run(debug=True)
