import os, secrets, sqlite3
from contextlib import closing
from flask import Flask, jsonify, render_template, request, session
from bot import reply

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(16)
DB = "chat.db"

def run(sql, args=()):
    with closing(sqlite3.connect(DB)) as con, con:
        con.execute(sql, args)

run("""CREATE TABLE IF NOT EXISTS logs(id INTEGER PRIMARY KEY, user_id TEXT,
       message TEXT, response TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP)""")

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/chat")
def chat():
    text = str((request.get_json(silent=True) or {}).get("message", "")).strip()[:500]
    if not text:
        return jsonify(error="Type a message first."), 400
    session.setdefault("uid", secrets.token_hex(8))
    answer, session["topic"] = reply(text, session.get("topic"))
    run("INSERT INTO logs(user_id,message,response) VALUES(?,?,?)", (session["uid"], text, answer))
    return jsonify(reply=answer)

if __name__ == "__main__":
    app.run()
