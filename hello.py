from flask import Flask

app = Flask(__name__)

# Route 1 — Home page
@app.route("/")
def home():
    return "Welcome to FitBot!"

# Route 2 — About page
@app.route("/about")
def about():
    return "This is a Health and Fitness Chatbot!"

# Route 3 — Receives data and sends back a reply
@app.route("/greet/<name>")
def greet(name):
    return "Hello " + name + "! Stay fit!"

if __name__ == "__main__":
    app.run(debug=True)

