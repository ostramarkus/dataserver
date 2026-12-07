from flask import Flask, send_from_directory, jsonify
import json
import random

app = Flask(__name__)

# Routes

@app.route('/')
def index():
    return 'Data server'


@app.route('/quote')
def random_quotes():
    with open("static/json/quotes.json") as file:
        quotes = json.load(file)
        quote = random.choice(quotes)
    return quote


@app.route('/quotes')
def all_quotes():
    return send_from_directory("static/json/", "quotes.json")


@app.route('/market')
def home():
    return send_from_directory("static/json/", "market.json")

if __name__ == "__main__":
    app.run()