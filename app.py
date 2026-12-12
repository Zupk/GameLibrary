from flask import Flask, render_template, request

app = Flask(__name__)

library = {
    1: {
        "gameName": "Factorio",
        "dev": "Wube",
        "hours": 1194,
        "genre": "Automation",
        "tags": ["Automation", "Base building", "Sandbox", "Multiplayer"],
        "platform": "PC",
        "achievementsMax": 88,
        "achievementsGot": 79,
        "rating": 10
    }
}

@app.route("/")
def hello_world():
    error = ""

    if request.method == "POST":
        gameName = request.form["gameName"].strip()
        dev = request.form["dev"]
        hours = request.form["hours"]
        genre = request.form["genre"]
        platform = request.form["platform"]
        tags = request.form["tags"]
        achievementsMax = request.form["achievementsMax"]
        achievementsGot = request.form["achievementsGot"]
        rating = request.form["rating"]

        if "" in [gameName, dev.strip(), tags.strip()]:
            error = "Field cannot be blank"
        elif int(hours) < 0 or achievementsMax < 0 or achievementsGot < 0:
            error = "Hours cannot be negative"

    return render_template("index.html", error=error)

app.run(debug=True)