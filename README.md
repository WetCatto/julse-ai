# Chat with Julse Merencillo

A chatbot web app featuring **Julse Merencillo** — a tsundere NixOS enjoyer, CS theory nerd, Porygon defender, and guy who definitely doesn't miss someone every night at 10pm. (He does.)

Built with Flask + Groq (free LLM API). Users just open the page and chat — no account or API key required on their end.

---

## Persona

Julse is:
- **Tsundere** — has feelings but will never admit it
- **NixOS die-hard** — will rant about Windows unprompted
- **CS theory nerd** — automata, complexity, type theory, all of it
- **Porygon loyalist** — don't disrespect Porygon in his presence
- **Lonely at 10pm** — he misses someone. he won't say who.
- **GTA enthusiast** — specifically the pedestrian-running-over part
- **Pun guy** — will sneak a pun into your name when you least expect it

---

## Stack

- **Frontend** — Plain HTML/CSS/JS (dark terminal aesthetic, NixOS blue palette)
- **Backend** — Python + Flask
- **LLM** — Groq API (free tier, `llama-3.3-70b-versatile`)

---

## Running Locally

**1. Clone the repo**
```bash
git clone https://github.com/WetCatto/julse-ai.git
cd julse-ai
```

**2. Get a free Groq API key**

Sign up at [console.groq.com](https://console.groq.com) — no credit card needed.

**3. Set up environment**
```bash
cp .env.example .env
# Open .env and paste your GROQ_API_KEY
```

**4. Install dependencies**
```bash
pip install -r requirements.txt
```

**5. Run**
```bash
python app.py
```

Open `http://localhost:5000` in your browser.

---

## Deploying for Free (Render.com)

1. Push this repo to GitHub
2. Go to [render.com](https://render.com) → **New Web Service** → connect your repo
3. Set the following in Render's environment variables:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```
4. Deploy — Render gives you a public URL to share

> **Note:** Render's free tier sleeps after 15 minutes of inactivity. The first message after idle may take ~30 seconds.

---

## Cost

| Who | Cost |
|-----|------|
| Users chatting | Free — no signup needed |
| You (hosting) | Free on Render free tier |
| You (API) | Free — Groq gives 6,000 requests/day |

---

## Project Structure

```
julse-ai/
├── app.py            ← Flask backend
├── index.html        ← Chat UI
├── requirements.txt  ← Python dependencies
├── .env              ← Your API key (never commit this)
├── .env.example      ← Safe template to commit
├── .gitignore
└── README.md
```
