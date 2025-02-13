from flask import Flask, request, render_template_string
import sqlite3
import os
import time

app = Flask(__name__)
DATABASE = 'vuln.db'

def init_db():
    conn = sqlite3.connect(DATABASE)
    conn.execute('''CREATE TABLE IF NOT EXISTS events 
                  (id INTEGER PRIMARY KEY, d TEXT, info TEXT)''')  # Obfuscated column names
    conn.execute("INSERT INTO events (d, info) VALUES ('1970-01-01', 'CTF{Ep0ch_Unl0ck_1970}')")
    conn.execute("INSERT INTO events (d, info) VALUES ('2000-01-01', 'FAKE{Y2K_FLAG_NOT_REAL}')")  # Decoy flag
    conn.execute("INSERT INTO events (d, info) VALUES ('1999-12-31', 'Nothing to see here... or is there? 🤔')")
    conn.commit()
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        date = request.form.get('date', '1970-01-01')

        # Fake security measures
        if any(x in date.lower() for x in ['union', 'select', '--', '#', '/*', 'drop', 'insert', 'update']):
            return "🚨 SQL Injection detected! Try again. This isnt *THAT* easy. 🚨"

        conn = sqlite3.connect(DATABASE)
        results = conn.execute(f"SELECT * FROM events WHERE d = '{date}'").fetchall()
        conn.close()

        if date.lower() == 'admin':
            return '''
            <h1>Welcome, Administrator.</h1>
            <p>System logs cleared. Self-destruct sequence initiated. 💥</p>
            <pre>
            ████████▄  
            ███   ███  
            ███   ███  
            ███   ███  
            ████████▀  
            </pre>
            <p>Just kidding. But no flag for you. 😈</p>
            '''

        # Easter egg: Exact time-based trick
        if date == "1970-01-01" and time.strftime('%S') == "00":
            return "🕰️ Time-travel successful! The flag is: CTF{Ep0ch_Unl0ck_1970}"

        return f'Results: {results if results else "No records found. Maybe try a different year?"}'

    return '''
    <h2>Museum of Digital Antiquities</h2>
    <p>Enter a date to look up historical records:</p>
    <form method="POST">
        <input type="text" name="date" placeholder="YYYY-MM-DD">
        <button>Search</button>
    </form>
    '''

if __name__ == '__main__':
    if not os.path.exists(DATABASE):
        init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
