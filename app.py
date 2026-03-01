from flask import Flask, render_template, request, jsonify
from fitbot import get_response    # your fitbot function!

app = Flask(__name__)

# Route 1: loads the chat page
@app.route("/")
def home():
    return render_template("index.html")

# Route 2: receives message, returns bot reply
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()           # get message from browser
    user_message = data["message"]      # extract the text
    bot_reply = get_response(user_message)  # your fitbot function!
    return jsonify({"response": bot_reply}) # send reply back

if __name__ == "__main__":
    print("Open http://localhost:5000")
    app.run(debug=True)