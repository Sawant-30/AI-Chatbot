from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def chatbot_response(message):

    message = message.lower()

    if "hello" in message:
        return "Hello! How can I help you?"

    elif "hi" in message:
        return "Hi! Nice to meet you."

    elif "how are you" in message:
        return "I am doing great!"

    elif "your name" in message:
        return "I am an AI Chatbot built using Python and Flask."

    elif "bye" in message:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I didn't understand that."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def get_response():

    user_message = request.json["message"]

    bot_reply = chatbot_response(user_message)

    return jsonify({
        "response": bot_reply
    })

if __name__ == "__main__":
    app.run(debug=True)