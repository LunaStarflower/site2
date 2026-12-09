import random

from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/powitanie/<name>")
def greetings(name):
    return f"<p>Cześć, {name}!</p>"

@app.route("/porzegnanie/<name>")
def goodbye(name):
    return f"<p>Żegnaj, {name}!</p>"

@app.route("/sekret")
def coinflip():
    coin = random.choice([1, 2])
    if coin == 1:
        return "Orzeł"
    else:
        return "Reszka"