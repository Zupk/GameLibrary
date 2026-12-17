import json
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

library = {
    1: {
        "gameName": "Factorio",
        "dev": "Wube",
        "hours": 1194,
        "price": 32,
        "genre": "Automation",
        "tags": ["Automation", "Base building", "Sandbox", "Multiplayer"],
        "platform": "PC",
        "achievementsMax": 88,
        "achievementsGot": 79,
        "rating": 10
        # add a category for images
    }
}
# library_save = json.dumps(library)
# print(library_save)
"""
with open("library.json", "w", encoding="utf-8") as file:
    json.dump(library, file, indent=4, ensure_ascii=False)

with open("library.json", "r") as file:
    library_json = json.load(file)
"""

def save_library(data):
    with open("library.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def saved_library():
    with open("library.json", "r") as file:
        library_json = json.load(file)

    conv = ("hours", "price", "achievementsMax", "achievementsGot", "rating")

    return {
        int(game_id): {
            **game_data,
            **{
                field: int(str(game_data[field]))
                for field in conv
                if field in game_data and game_data[field] not in ("", None)
            },
        }
        for game_id, game_data in library_json.items()
    }



@app.route("/", methods=["GET", "POST"])
def lib():
    error = ""

    if request.method == "POST":
        gameName = request.form["gameName"].strip()
        dev = request.form["dev"]
        hours = int(request.form["hours"])
        price = int(request.form["price"])
        genre = request.form["genre"]
        platform = request.form["platform"]
        tags_all = request.form["tags"]
        achievementsMax = int(request.form["achievementsMax"])
        achievementsGot = int(request.form["achievementsGot"])
        rating = int(request.form["rating"])

        if "" in [gameName, dev.strip(), tags_all.strip()]:
            error += "Izpolni vse podatke. "
        elif hours < 0 or achievementsMax < 0 or achievementsGot < 0 or price < 0:
            error += "Števila ne morajo biti negativna. "
        elif achievementsGot > achievementsMax:
            error += "Nemoras imeti vec achievementov kot je mozno brt 😭"
        elif "..." in [genre, platform]:
            error += "Izpolni vse podatke. "

        if error == "":
            tag = []
            for t in tags_all.split(","):
                t = t.strip()
                if t != "":
                    tag.append(t)


            new_id = len(library) + 1
            library[new_id] = {
                "gameName": gameName,
                "dev": dev,
                "hours": hours,
                "price": price,
                "genre": genre,
                "tags": tag,
                "platform": platform,
                "achievementsMax": achievementsMax,
                "achievementsGot": achievementsGot,
                "rating": rating
                # add a category for images
            }

            save_library(library)

            return redirect("/")

    return render_template("index.html",library=library, error=error)


@app.route("/library/<int:id_game>")
def games(id_game):
    if id_game not in library:
        return "Ta igra ne obstaja."

    return render_template("game.html", game=library[id_game])


if __name__ == "__main__":
    app.run(debug=True)