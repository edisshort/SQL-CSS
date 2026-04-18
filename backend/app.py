from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from validation import validate_input
from query_analyzer import analyze_query
import database

app = Flask(__name__)
CORS(app)

def get_user(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", 
                   (username, password))

    user = cursor.fetchone()
    conn.close()
    return user


@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get("username", "")
    password = data.get("password", "")

    # 🔒 Security checks
    if not validate_input(username) or not validate_input(password):
        return jsonify({"status": "attack", "message": "SQL Injection Detected 🚨"})

    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"

    if not analyze_query(query):
        return jsonify({"status": "attack", "message": "SQL Injection Detected 🚨"})

    # ✅ Actual DB check
    user = get_user(username, password)

    if user:
        return jsonify({"status": "success", "message": "Login Successful ✅"})
    else:
        return jsonify({"status": "fail", "message": "Invalid Credentials ❌"})


if __name__ == '__main__':
    app.run(debug=True)

database.init_db()