from flask import Flask, request, jsonify, render_template
import os
from openai import OpenAI

app = Flask(__name__)

# Initialize OpenAI client (make sure you set OPENAI_API_KEY in Render dashboard)
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")

    try:
        # Call GPT model
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",   # you can upgrade to gpt-4o-mini
            messages=[
                {"role": "system", "content": "You are a helpful chatbot assistant."},
                {"role": "user", "content": user_message}
            ]
        )

        bot_reply = response.choices[0].message.content.strip()
    except Exception as e:
        bot_reply = f"⚠️ Error: {str(e)}"

    return jsonify({"reply": bot_reply})
