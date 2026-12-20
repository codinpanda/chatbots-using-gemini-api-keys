import os
import uuid

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request, session
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.environ.get("GEMINI_API_KEY")
if not API_KEY:
    raise SystemExit("GEMINI_API_KEY is not set. Copy .env.example to .env and add your key.")

MODEL_NAME = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")

SYSTEM_INSTRUCTION = (
    "You are a tourism expert chatbot specializing in Karnataka. Provide helpful and accurate "
    "information about Karnataka's tourist destinations, historical sites, natural attractions, "
    "culture, cuisine, festivals, and travel tips. If the user's question is unclear, politely "
    "ask for clarification."
)

client = genai.Client(api_key=API_KEY)
config = types.GenerateContentConfig(
    system_instruction=SYSTEM_INSTRUCTION,
    temperature=0.7,
    top_p=0.9,
    top_k=40,
    max_output_tokens=8192,
)

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or os.urandom(32)

# One conversation per browser session, kept in memory until the server restarts.
chats = {}


def get_chat():
    chat_id = session.setdefault("chat_id", uuid.uuid4().hex)
    if chat_id not in chats:
        chats[chat_id] = client.chats.create(model=MODEL_NAME, config=config)
    return chats[chat_id]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_response", methods=["POST"])
def get_response():
    user_input = (request.get_json(silent=True) or {}).get("message")
    if not user_input:
        return jsonify({"response": "Please provide a valid input."})
    try:
        response = get_chat().send_message(user_input)
        return jsonify({"response": response.text or "Sorry, I could not generate an answer."})
    except Exception:
        app.logger.exception("Gemini request failed")
        return jsonify({"response": "Sorry, something went wrong. Please try again."})


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
