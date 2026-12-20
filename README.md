# Gemini Domain Chatbots

Two small Flask web apps that turn a Gemini model into a topic-focused assistant using a system instruction.

| App | Topic |
|---|---|
| [`astrobot/`](astrobot) | Astronomy, space and cosmology |
| [`karnataka-tourism-bot/`](karnataka-tourism-bot) | Places, culture, food and travel in Karnataka, India |

## How it works

1. The browser sends each message to a Flask endpoint, `/get_response`.
2. Flask forwards it to Gemini through the `google-genai` SDK, with a system instruction that sets the topic.
3. Each browser session has its own chat, so follow-up questions keep their context.
4. The page shows the reply with a typing effect.

## Run it

You need Python 3.10 or newer and a [Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/codinpanda/chatbots-using-gemini-api-keys.git
cd chatbots-using-gemini-api-keys
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                              # then add your key
python astrobot/app.py                            # or karnataka-tourism-bot/app.py
```

Open http://localhost:5000. The key is read from `.env`, which Git ignores.

## Limitations

- Answers come straight from the model, without retrieval or source citations, so facts should be checked.
- Conversations are kept in memory and are lost when the server restarts.
- It runs on Flask's development server and has no rate limiting, so it is not ready for public deployment.

## Tech stack

Python, Flask, Google Gemini API, HTML, CSS, JavaScript.
