from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/info", methods=["POST"])
def info():
    data = request.json
    nom_pays = data.get("pays")

    # Vérification si champ vide
    if not nom_pays:
        return jsonify({"error": "Veuillez entrer un pays"}), 400

    try:
        url = f"https://restcountries.com/v3.1/name/{nom_pays}?fullText=true"
        r = requests.get(url)

        if r.status_code != 200:
            return jsonify({"error": "Pays introuvable"}), 400

        data = r.json()[0]

        info = {
            "capitale": data.get("capital", ["Inconnue"])[0],
            "population": data.get("population", "Inconnue"),
            "monnaie": ", ".join(data.get("currencies", {}).keys()),
            "continent": data.get("region", "Inconnu"),
            "langues": ", ".join(data.get("languages", {}).values()),
            "drapeau": data.get("flags", {}).get("png", ""),
            "fuseaux": ", ".join(data.get("timezones", []))
        }

        return jsonify(info)

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)