
from flask import Flask, jsonify, render_template
import pandas as pd

app = Flask(__name__)

df_velib = pd.DataFrame()


def update_data(df):
    """Met à jour les données disponibles."""
    global df_velib
    df_velib = df.copy()


@app.route("/")
def index():
    """Affiche la carte Vélib."""
    return render_template("velib_map.html")



@app.route("/stations")
def get_stations():

    if df_velib.empty:
        return jsonify([])

    # Champs nécessaires à l'affichage
    colonnes = [
        "Identifiant station",
        "Nom station",
        "Latitude",
        "Longitude",
        "Taux de velos disponibles",
        "Nombre total vélos disponibles"
    ]

    # Sélection des colonnes utiles
    df_map = df_velib[colonnes].copy()

    # Suppression des stations sans coordonnées
    df_map = df_map.dropna(
        subset=[
            "Identifiant station",
            "Latitude",
            "Longitude",
            "Taux de velos disponibles"
        ]
    )

    # Conversion des valeurs manquantes restantes
    df_map = df_map.astype(object).where(
        pd.notna(df_map),
        None
    )

    return jsonify(df_map.to_dict(orient="records"))


def start_server():
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )
