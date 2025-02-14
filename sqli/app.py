from flask import Flask, render_template, request, jsonify
import sqlite3
import os
import hashlib
app = Flask(__name__)
DATABASE = 'vuln.db'

# 🚀 Ensure database initialization

def init_db():
    """Reinitialize the database by deleting and recreating it."""
    if os.path.exists(DATABASE):
        os.remove(DATABASE)  # 💀 Delete old database
    
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()

    # ✅ Recreate the 'events' table
    cur.execute('''CREATE TABLE events 
                   (id INTEGER PRIMARY KEY, date TEXT, description TEXT)''')

    # ✅ Insert real and fake events
    events = [
        ("1970-01-01", "U2hyZXNodGFGRjJ7VGgzX00xbGwzbm4xdW1fQnVnX0wxdjNzfQ=="),  # Hidden Flag
        ("2000-01-01", "Y2K Bug Crisis Averted"),
        ("1969-07-20", "Moon Landing Hoax?"),
        ("1984-06-06", "Skynet goes online."),
        ("1999-12-31", "The world prepares for Y2K."),
        ("2024-01-01", "AI becomes self-aware. RUN."),
        ("1337-01-01", "CTF{N0t_Th3_R3al_0ne}")  # Fake flag
    ]

    cur.executemany("INSERT INTO events (date, description) VALUES (?, ?)", events)

    conn.commit()
    conn.close()
    print("[INFO] Database Reset & Initialized Successfully!")

import re
import hashlib
def detect_sqli(input_str):
    bad_patterns = [
        r"(\bor\b\s*\d+\s*=\s*\d+)",  # Blocks "OR 1=1", "OR 2=2", etc.
        r"(--|#|/\*)",  # Blocks SQL comments
        r"\b(drop|delete|insert|update|alter|create|truncate)\b",  # Blocks DML/DDL
    ]

    input_lower = input_str.lower()
    for pattern in bad_patterns:
        if re.search(pattern, input_lower):
            return True  # Detected SQLi

    # return False  # Seems safe
    
    # # Normalize input
    # input_lower = input_str.lower().replace(" ", "")
    
    # # Check against patterns
    # for pattern in bad_patterns:
    #     if re.search(pattern, input_lower, re.IGNORECASE):
    #         return True  # 🚨 Detected SQLi

    # return False  # ✅ No SQLi detected

# ✂️ Better Sanitization
def sanitize_input(input_str):
    """ Removes most dangerous characters to make exploitation harder. """
    dangerous_chars = ["'", '"', "`", ";", "--", "#", "/*", "*/"]
    for char in dangerous_chars:
        input_str = input_str.replace(char, "")
    return input_str.strip()

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        date = request.form.get("date", "").strip()

        if not date:
            return render_template("index.html", results=None, query_hidden=None)

        if detect_sqli(date):
            return render_template("error.html")  # Fake security alert

        conn = sqlite3.connect(DATABASE)
        cur = conn.cursor()
        try:
            # ✅ Blocks "1=1" but allows more creative SQLi
            query = f"SELECT id, date, description FROM events WHERE date = '{date}'"

            results = cur.execute(query).fetchall()
        except sqlite3.OperationalError as e:
            results = [("ERROR", "Invalid Query", str(e))]

        conn.close()
        return render_template("index.html", results=results, query_hidden=len(query) * "*")

    return render_template("index.html", results=None, query_hidden=None)

# 🔍 Hidden API (Easter Egg)
@app.route("/hidden-api", methods=["GET"])
def hidden_api():
    if request.headers.get("User-Agent") == "LostEpoch/1.0":
        return jsonify({"hint": "Try looking into the past... at exactly midnight UTC."})
    return jsonify({"error": "Access Denied"}), 403

if __name__ == "__main__":
    # Ensure the database is initialized properly
    if not os.path.exists(DATABASE):
        print("[INFO] Database file not found. Initializing...")
        init_db()
    else:
        try:
            conn = sqlite3.connect(DATABASE)
            cur = conn.cursor()
            cur.execute("SELECT 1 FROM events LIMIT 1;")  # Test if 'events' table exists
            conn.close()
            print("[INFO] Database exists and is valid.")
        except sqlite3.OperationalError:
            print("[WARNING] Database is missing tables. Reinitializing...")
            init_db()

    app.run(host="0.0.0.0", port=5000)
