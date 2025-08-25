from flask import Flask, render_template, request, jsonify
import os
import json
from datetime import datetime

from generate_art import generate_final_art

@app.route("/final")
def final():
    user_data = os.path.join(DATA_DIR, "entries.json")
    generate_final_art(user_data)
    return render_template("final.html")

app = Flask(__name__)
DATA_DIR = "data/user_data"
os.makedirs(DATA_DIR, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/diary")
def diary():
    return render_template("diary.html")

@app.route("/api/log", methods=["POST"])
def log_entry():
    data = request.json
    entry = {
        "timestamp": datetime.now().isoformat(),
        "text": data.get("text", ""),
        "location_hint": request.environ.get('HTTP_X_FORWARDED_FOR', 'local'),
        "device": request.user_agent.string
    }

    user_file = os.path.join(DATA_DIR, "entries.json")
    logs = []
    if os.path.exists(user_file):
        with open(user_file, "r", encoding="utf-8") as f:
            logs = json.load(f)
    logs.append(entry)

    with open(user_file, "w", encoding="utf-8") as f:
        json.dump(logs, f, ensure_ascii=False, indent=2)

    # Trigger "glitch" response sometimes
    if len(logs) % 3 == 0:
        return jsonify({"status": "glitch", "message": "Ты не одна..."})
    return jsonify({"status": "saved"})

@app.route("/final")
def final():
    return render_template("final.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)