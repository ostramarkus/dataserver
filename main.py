from flask import Flask, send_from_directory, jsonify
import json
import random
import pathlib

app = Flask(__name__)

# Routes

@app.route('/')
def index():
    routes = []
    for rule in app.url_map.iter_rules():
        routes.append((rule.endpoint, rule.rule))
    return routes


@app.route('/quote')
def random_quote():
    
    with open(
        app.root_path + "/static/json/quotes.json",
        encoding="utf-8"
    ) as file:
        quotes = json.load(file)
        quote = random.choice(quotes['quotes'])
    return quote


@app.route('/quotes')
def all_quotes():
    return send_from_directory("static/json/", "quotes.json")


@app.route('/market')
def market():
    return send_from_directory("static/json/", "market.json")

if __name__ == "__main__":
    app.run()