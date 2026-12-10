from flask import Flask, render_template, request

app = Flask(__name__)

library = {
    1: {
        "gameName": "Factorio",
        "dev": "Wube",
        "hours": 1194,
        "genre": "automation",
        "tags": ["Automation", "Base building", "Sandbox", "Multiplayer"],
        "platform": "PC",
        "achievementsMax": 88,
        "achievementsGot": 79,
        "rating": 10
    }
}

@app.route("/")
def hello_world():
    return render_template("index.html")

app.run(debug=True)