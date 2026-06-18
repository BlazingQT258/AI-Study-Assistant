from flask import Flask, request, jsonify, render_template
import sqlite3
import google.generativeai as genai

app = Flask(__name__)

genai.configure(api_key="YOUR_GEMINI_API_KEY")
model = genai.GenerativeModel("gemini-1.5-flash")

def save_memory(key, value):
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO memory(key,value) VALUES (?,?)", (key, value))
    conn.commit()
    conn.close()

def get_memory(key):
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("SELECT value FROM memory WHERE key=? ORDER BY id DESC LIMIT 1", (key,))
    result = cur.fetchone()
    conn.close()
    return result[0] if result else None

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    message = request.json["message"].lower()

    if "my name is" in message:
        name = message.replace("my name is", "").strip()
        save_memory("name", name)
        return jsonify({"response": f"Nice to meet you {name}! I'll remember your name."})

    if "favorite subject is" in message:
        subject = message.replace("favorite subject is", "").strip()
        save_memory("subject", subject)
        return jsonify({"response": f"I'll remember that your favorite subject is {subject}."})

    if "what is my name" in message:
        name = get_memory("name")
        return jsonify({"response": f"Your name is {name}." if name else "I don't know your name yet."})

    if "what is my favorite subject" in message:
        subject = get_memory("subject")
        return jsonify({"response": f"Your favorite subject is {subject}." if subject else "I don't know your favorite subject."})

    response = model.generate_content(message)
    return jsonify({"response": response.text})

if __name__ == "__main__":
    app.run(debug=True)
