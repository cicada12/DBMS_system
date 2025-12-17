from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB_NAME = "resource.db"

def get_db():
    return sqlite3.connect(DB_NAME)

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/users", methods=["POST"])
def create_user():
    data = request.json
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO users (name, email) VALUES (?, ?)", (data["name"], data["email"]))
    conn.commit()
    conn.close()
    return {"message": "User created"}

@app.route("/users", methods=["GET"])
def list_users():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, name, email FROM users")
    users = cur.fetchall()
    conn.close()
    return jsonify(users)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
