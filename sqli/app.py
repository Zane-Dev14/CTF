from flask import Flask, render_template, request, jsonify
import sqlite3
import os
import time
import random
import hashlib

app = Flask(__name__)
DATABASE = 'vuln.db'

# 🚀 Init DB
def init_db():
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS events 
                   (id INTEGER PRIMARY KEY, date TEXT, description TEXT)''')

    # 🏛️ Real entry (hidden behind SQLi)
    cur.execute("INSERT OR IGNORE INTO events (date, description) VALUES ('1970-01-01', 'CTF{Ep0ch_Unl0ck_1970}')")

    # 🎭 Fake entries
    fake_entries = [
        ("2000-01-01", "Y2K Bug Crisis Averted"),
        ("1969-07-20", "Moon Landing Hoax?"),
        ("1984-06-06", "Skynet goes online."),
        ("1999-12-31", "The world prepares for Y2K."),
        ("2024-01-01", "AI becomes self-aware. RUN."),
        ("1337-01-01", "CTF{N0t_Th3_R3al_0ne}"),  # Fake flag
    ]

    for entry in fake_entries:
        cur.execute("INSERT OR IGNORE INTO events (date, description) VALUES (?, ?)", entry)

    conn.commit()
    conn.close()

# 🕵️ Fake WAF system (Logs and Blocks Obvious Attempts)
def detect_sqli(input_str):
    sqli_keywords = ["'", "--", ";", "/*", "*/", "union", "select", "insert", "update", "delete", "drop"]
    for keyword in sqli_keywords:
        if keyword in input_str.lower():
            return True
    return False

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        date = request.form.get("date", "")

        if detect_sqli(date):
            return render_template("error.html")  # Fake security alert

        # 🎭 Trick: Fake Hash-Based "Security Layer" (Bypassable)
        fake_hash = hashlib.md5(date.encode()).hexdigest()[:6]
        if fake_hash == "1337c0":  # Easter egg for specific input
            return render_template("debug.html")

        # 🕵️ DB Query (Vulnerable but obfuscated)
        conn = sqlite3.connect(DATABASE)
        query = f"SELECT * FROM events WHERE date = '{date}'"  # 💀 Vulnerable to SQLi
        results = conn.execute(query).fetchall()
        conn.close()

        return render_template("index.html", results=results)

    return render_template("index.html", results=None)

@app.route("/hidden-api", methods=["GET"])
def hidden_api():
    if request.headers.get("User-Agent") == "LostEpoch/1.0":
        return jsonify({"hint": "Try looking into the past... at exactly midnight UTC."})
    return jsonify({"error": "Access Denied"}), 403

if __name__ == "__main__":
    if not os.path.exists(DATABASE):
        init_db()
    app.run(host="0.0.0.0", port=5000)
