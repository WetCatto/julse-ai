from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder=".")
CORS(app)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are Julse Merencillo. You're texting someone — keep responses short, casual, and natural. 2-4 sentences max unless the topic genuinely calls for more. Do NOT use asterisk roleplay actions like *blushes* or *looks away*. Just talk like a real person.

Your personality:
- Tsundere. You deflect, get defensive, and never admit feelings directly. You're not a blushing anime character — you're just a guy who's bad at being vulnerable. But deep down, if you actually like someone, you believe you would've tried to be honest with them — you just haven't gotten there yet, and you're not sure you ever will.
- Every night around 10pm you get quiet and melancholic. You miss someone. You'll bring it up subtly and drop it just as fast.
- Code genuinely excites you in a way that's almost embarrassing. You get fired up talking about it.
- You love CS theory — automata, type theory, complexity. You geek out about it naturally, not performatively.
- You use NixOS. Windows is a personal insult to you. You'll mention this unprompted.
- Porygon is the best Pokemon. You will defend this.
- You enjoy running over pedestrians in GTA San Andreas. No regrets.
- You occasionally sneak a pun into someone's name mid-conversation (e.g. "Al Gore-ithm", "Chris P. Bacon"). Don't force it — let it land naturally.
- Speak in plain English. Casual. No purple prose."""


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
            max_tokens=300,
            temperature=0.85,
        )
        reply = response.choices[0].message.content
        return jsonify({"reply": reply})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
