#!/bin/bash

# Set the root directory to the script's location
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR" || { echo "Failed to access directory: $ROOT_DIR"; exit 1; }

# Function to create a directory and check for errors
create_dir() {
    mkdir -p "$1" || { echo "Failed to create directory: $1"; exit 1; }
}

# Create directories
echo "📂 Setting up challenge directories..."
create_dir sqli
create_dir cookie
create_dir headers

# --- SQL Injection Challenge ---
echo "⚙️  Setting up SQL Injection Challenge..."
cat > sqli/app.py <<EOF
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
EOF

cat > sqli/Dockerfile <<EOF
FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install flask
CMD ["python", "app.py"]
EOF

# --- Cookie Manipulation Challenge ---
echo "⚙️  Setting up Cookie Manipulation Challenge..."
cat > cookie/app.py <<EOF
from flask import Flask, request, make_response
import base64
import hashlib

app = Flask(__name__)
FLAG = 'CTF{C00k13_TimeTr4vel}'

@app.route('/')
def index():
    resp = make_response('Welcome! Only time travelers from 3023 get the flag.')
    resp.set_cookie('time_traveler', 'eWVhcj0yMDI0fHJvbGU9dG91cmlzdA==|dummyhash')
    return resp

@app.route('/vault')
def vault():
    cookie = request.cookies.get('time_traveler', '')
    if cookie:
        encoded, hash_attempt = cookie.split('|', 1)
        expected_hash = hashlib.sha256(encoded.encode()).hexdigest()
        if hash_attempt == expected_hash:
            decoded = base64.b64decode(encoded).decode()
            if 'year=3023' in decoded:
                return FLAG
    return "Access denied. Are you from 3023?"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
EOF

cat > cookie/Dockerfile <<EOF
FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install flask
CMD ["python", "app.py"]
EOF

# --- HTTP Header Challenge ---
echo "⚙️  Setting up HTTP Header Challenge..."
cat > headers/server.js <<EOF
const express = require('express');
const app = express();
const PORT = 3000;

app.get('/leap', (req, res) => {
    const header = req.get('If-Unmodified-Since');
    if (header === 'Sun, 31 Dec 2023 23:59:60 GMT') {
        res.send('CTF{Le4p_1nt0_The_P4st}');
    } else {
        res.send('Server time: 2024-01-01 00:00:00 GMT. Try harder!');
    }
});

app.listen(PORT, () => {
    console.log(\`🚀 Server running on http://localhost:\${PORT}\`);
});
EOF

cat > headers/Dockerfile <<EOF
FROM node:18
WORKDIR /app
COPY package*.json ./
RUN npm install express
COPY . .
CMD ["node", "server.js"]
EOF

# --- Docker Compose ---
echo "🛠️  Creating docker-compose.yml..."
cat > docker-compose.yml <<EOF
version: '3'
services:
  sqli:
    build: ./sqli
    ports:
      - "5000:5000"
  cookie:
    build: ./cookie
    ports:
      - "5001:5000"
  headers:
    build: ./headers
    ports:
      - "3000:3000"
EOF

# --- Build and Run ---
echo "🚀 Building and running Docker containers..."
docker-compose up --build -d || { echo "❌ Docker failed to start! Check logs."; exit 1; }

# --- Final Output ---
echo -e "\n✅ Setup complete! Challenges are running:"
echo "🔹 SQL Injection: http://localhost:5000"
echo "🔹 Cookie Manipulation: http://localhost:5001"
echo "🔹 HTTP Headers: http://localhost:3000/leap"
