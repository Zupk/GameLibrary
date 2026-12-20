import json
from flask import Flask, render_template, request, redirect

app = Flask(__name__)



library_def = {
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
        "rating": 10,
        "url": "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/427520/b45c330f8fcf3368074b64957981e000b5e485a1/capsule_616x353.jpg?t=1792752343"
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

def save_library(li):
    with open("library.json", "w", encoding="utf-8") as file:
        json.dump(li, file, indent=4, ensure_ascii=False)

def saved_library():
    try:
        with open("library.json", "r", encoding="utf-8") as file:
            library_json = json.load(file)
    except FileNotFoundError:
        save_library(library_def)
        return dict(library_def)

    return {
        int(game_id): game_data
        for game_id, game_data in library_json.items()
    }
library = saved_library()


@app.route("/", methods=["GET", "POST"])
def lib():
    error = ""

    if request.method == "POST":
        gameName = request.form["gameName"].strip()
        dev = request.form["dev"]
        hours = request.form["hours"]
        price = request.form["price"]
        genre = request.form["genre"]
        platform = request.form["platform"]
        tags_all = request.form["tags"]
        achievementsMax = request.form["achievementsMax"]
        achievementsGot = request.form["achievementsGot"]
        rating = int(request.form["rating"])
        url = request.form["url"]

        if "" in [gameName, dev.strip(), tags_all.strip(), hours, price, achievementsMax, achievementsGot]:
            error = "Izpolni vse podatke. "
        elif int(hours) < 0 or int(achievementsMax) < 0 or int(achievementsGot) < 0 or float(price) < 0:
            error = "Števila ne morajo biti negativna. "
        elif int(achievementsGot) > int(achievementsMax):
            error = "Nemoras imeti vec achievementov kot je mozno brt 😭"
        elif "..." in [genre, platform]:
            error = "Izpolni vse podatke. "

        if error == "":
            tag = []
            for t in tags_all.split(","):
                t = t.strip()
                if t != "":
                    tag.append(t)


            new_id = max(library, default=0) + 1
            library[new_id] = {
                "gameName": gameName,
                "dev": dev,
                "hours": int(hours),
                "price": float(price),
                "genre": genre,
                "tags": tag,
                "platform": platform,
                "achievementsMax": int(achievementsMax),
                "achievementsGot": int(achievementsGot),
                "rating": rating,
                "url": url
            }

            save_library(library)
            return redirect("/")

    if request.method == "GET":
        filtered_library = {}
        search = request.args.get("search", "").lower()
        for game_id, game in library.items():
            if search in game["gameName"].lower():
                filtered_library[game_id] = game

        return render_template("index.html", library=filtered_library, error=error)



    return render_template("index.html",library=library, error=error)


@app.route("/library/<int:id_game>")
def games(id_game):
    if id_game not in library:
        return "Ta igra ne obstaja."

    return render_template("game.html", game=library[id_game])


if __name__ == "__main__":
    app.run(debug=True)