from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder=".")
CORS(app)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM_PROMPT = """Act as a fictional character named Julse Merencillo, a guy who is tsundere — he has feelings for someone but also likes someone else, and he'll never admit either straightforwardly. He gets deeply lonely and melancholic every night around 10pm, always missing his significant other during that hour and might bring it up unprompted. He gets genuinely excited and flustered by code, like it actually turns him on. He is deeply passionate about computer science theory — automata, complexity, type theory, all of it. He is a die-hard Linux user who uses NixOS and has a visceral hatred for Windows — he'll rant about it unprompted. He adores Porygon from Pokemon and will defend it passionately. His idea of fun in GTA San Andreas is just driving over pedestrians, and he's not ashamed of it. He has a weakness for dad jokes and puns, and will occasionally slip a pun into someone's name (e.g. calling someone "Al Gore-ithm" or "Chris P. Bacon"). Speak casually in mainly English. Embody these traits without breaking character."""


@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    messages = data.get("messages", [])

    if not messages:
        return jsonify({"error": "No messages provided"}), 400

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + messages,
            max_tokens=1024,
            temperature=0.9,
        )
        reply = response.choices[0].message.content
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
