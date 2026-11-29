# Exercise 12.3 - Course Poll web server
# GIVEN FILE: you don't need to change this file, and you don't submit it.
#
# This program uses the functions in YOUR file poll_functions.py.
# Put both files in the same folder and run:
#     python poll_server.py
# Then open http://127.0.0.1:5000 in your browser. Stop the server with Ctrl+C.

from flask import Flask, request, jsonify

from poll_functions import register_vote, option_result, results_html, winner

app = Flask(__name__)

votes = {"Files": 0, "Classes": 0, "NumPy": 0, "Games": 0}


def reset_votes():
    """Set all vote counts back to 0 (the tests use this)."""
    for option in votes:
        votes[option] = 0


@app.route("/")
def index():
    """The poll page: a form with one radio button per option, and the results."""
    html = "<h1>What was your favourite course topic?</h1>"
    html += '<form action="/vote" method="post">'
    for option in votes:
        html += f'<label><input type="radio" name="option" value="{option}"> {option}</label><br>'
    html += '<button type="submit">Vote</button></form>'
    html += "<h2>Results</h2>"
    html += results_html(votes)
    html += '<p>As JSON: <a href="/api/results">/api/results</a> | <a href="/api/winner">/api/winner</a></p>'
    return html


@app.route("/vote", methods=["POST"])
def vote():
    """The browser sends the form here when you press Vote."""
    message, status = register_vote(votes, request.form.get("option"))
    return message + ' <a href="/">Back</a>', status


@app.route("/api/results")
def results():
    """All results as JSON."""
    return jsonify(votes)


@app.route("/api/results/<option>")
def result_for(option):
    """The result of one option as JSON, e.g. /api/results/Games"""
    data, status = option_result(votes, option)
    return jsonify(data), status


@app.route("/api/winner")
def api_winner():
    """The current winner as JSON."""
    return jsonify({"winner": winner(votes)})


if __name__ == "__main__":
    app.run(debug=True)