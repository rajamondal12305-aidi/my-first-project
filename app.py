from flask import Flask, request, jsonify, render_template
from datetime import datetime

app = Flask(__name__)

# AI Bot Logic
def chatbot(message):
    message = message.lower().strip()

    if "hello" in message or "hi" in message:
        return "Hello Sir! How can I help you?"

    elif "how are you" in message:
        return "I'm fine. How about you?"

    elif "what is your name" in message:
        return "My name is Iris."

    elif "pizza price" in message:
        return "Our Pizza price is ₹200."

    elif "order pizza" in message:
        return "Your pizza order has been placed successfully."

    elif "time" in message:
        return datetime.now().strftime("Current Time: %I:%M %p")

    elif "date" in message:
        return datetime.now().strftime("Today's Date: %d-%m-%Y")

    elif "thanks" in message:
        return "You're welcome."

    elif "bye" in message:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand."

# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# Chat API
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    if not data:
        return jsonify({"reply": "No message received."})

    message = data.get("message", "")

    reply = chatbot(message)

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)