from flask import Flask, request
import sqlite3
import os

app = Flask(__name__)
DATABASE = 'vuln.db'

def init_db():
    conn = sqlite3.connect(DATABASE)
    conn.execute('''CREATE TABLE IF NOT EXISTS events 
                  (id INTEGER PRIMARY KEY, date TEXT, description TEXT)''')
    conn.execute("INSERT INTO events (date, description) VALUES ('1970-01-01', 'CTF{Ep0ch_Unl0ck_1970}')")
    conn.commit()
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        date = request.form.get('date', '1970-01-01')
        conn = sqlite3.connect(DATABASE)
        results = conn.execute(f"SELECT * FROM events WHERE date = '{date}'").fetchall()
        conn.close()
        return f'Results: {results}'
    return '''
    <form method="POST">
        <input type="text" name="date" placeholder="Enter date (YYYY-MM-DD)">
        <button>Search</button>
    </form>
    '''

if __name__ == '__main__':
    if not os.path.exists(DATABASE):
        init_db()
    app.run(host='0.0.0.0', port=5000)
