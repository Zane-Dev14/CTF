from flask import Flask, render_template, request, jsonify
import sqlite3
import os
import hashlib

app = Flask(__name__)
DATABASE = 'vuln.db'

# 🚀 Ensure database initialization
def init_db():
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()
    
    # ✅ Ensure table exists
    cur.execute('''CREATE TABLE IF NOT EXISTS events 
                   (id INTEGER PRIMARY KEY, date TEXT, description TEXT)''')

    # ✅ Insert real and fake events
    events = [
        ("1970-01-01", "CTF{Ep0ch_Unl0ck_1970}"),  # Hidden Flag
        ("2000-01-01", "Y2K Bug Crisis Averted"),
        ("1969-07-20", "Moon Landing Hoax?"),
        ("1984-06-06", "Skynet goes online."),
        ("1999-12-31", "The world prepares for Y2K."),
        ("2024-01-01", "AI becomes self-aware. RUN."),
        ("1337-01-01", "CTF{N0t_Th3_R3al_0ne}")  # Fake flag
    ]

    for event in events:
        cur.execute("INSERT OR IGNORE INTO events (date, description) VALUES (?, ?)", event)

    conn.commit()
    conn.close()

# 🕵️ Fake WAF (Weak but Annoying)
def detect_sqli(input_str):
    bad_patterns = ["drop", "delete"]  # Allow ' OR '1'='1 and UNION SELECT
    return any(pattern in input_str.lower() for pattern in bad_patterns)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        date = request.form.get("date", "")

        if detect_sqli(date):
            return render_template("error.html")  # Fake security alert

        # 🎭 Debug Easter Egg
        fake_hash = hashlib.md5(date.encode()).hexdigest()[:6]
        if fake_hash == "1337c0":
            return render_template("debug.html")

        # 🕵️ **Fix SQL Query**
        conn = sqlite3.connect(DATABASE)
        cur = conn.cursor()
        
        try:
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

    app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=True)
