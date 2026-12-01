import pandas as pd
import numpy as np

from Marie.class_cleaning import Cleaning


#####################################################################
#                     FONCTIONS POUR METEO                          #
#####################################################################

#création d'une colonne dans le dataset meteo pour indiquer le type d'outils utiliser pour mesurer la température
def classify_station_type(df):

    # Initialisation
    df["type_station"] = 0

    # Type 1 : Thermomètre
    df.loc[
        df["temperature_celsius"].notna(),
        "type_station"
    ] = 1

    # Type 2 : Thermomètre + Anémomètre
    df.loc[
        (
            df["temperature_celsius"].notna()
            & df["vitesse_vent_ms"].notna()
            & df["direction_vent_deg"].notna()
        ),
        "type_station"
    ] = 2

    # Type 3 : Thermomètre + Anémomètre + Hygromètre
    df.loc[
        (
            df["temperature_celsius"].notna()
            & df["vitesse_vent_ms"].notna()
            & df["direction_vent_deg"].notna()
            & df["humidite_relative_pct"].notna()
            & df["point_rosee_celsius"].notna()
        ),
        "type_station"
    ] = 3

    # Type 4 : Station complète
    df.loc[
        (
            df["temperature_celsius"].notna()
            & df["vitesse_vent_ms"].notna()
            & df["direction_vent_deg"].notna()
            & df["humidite_relative_pct"].notna()
            & df["point_rosee_celsius"].notna()
            & df["pression_station_pa"].notna()
            & df["visibilite_m"].notna()
        ),
        "type_station"
    ] = 4

    return df





#####################################################################
#                     FONCTIONS POUR VELIB                          #
#####################################################################

# supprimer les lignes qui ont 0 dans les 3 colonnes en même temps : capacité de la station/ nombre bornettes libres et nombre de vélo disponibles
def drop_rows_with_zero(df, cols):
    for col in cols:
        if col not in df.columns:
            return df
    
    mask = (df[cols] == 0).all(axis=1)
    df = df[~mask]

    return df

#creation de nouvelles colonnes pour le dataset
def create_station_status(df):

    df["Station vide"] = (
        df["Nombre total vélos disponibles"] == 0
    )

    df["Station pleine"] = (
        df["Nombre bornettes libres"] == 0
    )

    return df

#suppression des lignes outlayers, car au delà de 150 places de vélos dans une station vélib à paris, ca n'existe pas ou alors ce sont des stations temporaires pour des evenements
def drop_invalid_capacities(df):

    nb_before = len(df)

    df = df[df["Capacité de la station"] <= 150]

    nb_after = len(df)

    return df

def create_availability_rates(df):
    df['Taux de places libres'] = np.where(
        df['Nombre bornettes libres'] > 0,
        df['Nombre bornettes libres'] / df['Capacité de la station'] * 100,
        0
    )
    df['Taux de places libres'] = df['Taux de places libres'].round(2)

    df['Taux de velos disponibles'] = np.where(
        df['Nombre total vélos disponibles'] > 0,
        df['Nombre total vélos disponibles'] / df['Capacité de la station'] * 100,
        0
    )
    df['Taux de velos disponibles'] = df['Taux de velos disponibles'].round(2)

    df['Taux de velib électriques disponibles'] = np.where(
        df['Vélos électriques disponibles'] > 0,
        df['Vélos électriques disponibles'] / df['Nombre total vélos disponibles'] * 100,
        0
    )
    df['Taux de velib électriques disponibles'] = df['Taux de velib électriques disponibles'].round(2)

    df['Taux de velib mécaniques disponibles'] = np.where(
        df['Vélos mécaniques disponibles'] > 0,
        df['Vélos mécaniques disponibles'] / df['Nombre total vélos disponibles'] * 100,
        0
    )
    df['Taux de velib mécaniques disponibles'] = df['Taux de velib mécaniques disponibles'].round(2)

    df['Station critique'] = (
            df["Taux de velos disponibles"] < 0.10
        )
    
    return df

#les coordonnées géographiques sont en string, il fausdrait les diviser en 2 colonnes : latitude et longitude pour pouvoir les utiliser dans un graphique ou une carte
#aussi les transformer en int ou float pour pouvoir les utiliser dans un graphique ou une carte
def extract_coordinates(df):

    df[["Latitude", "Longitude"]] = (
        df["Coordonnées géographiques"]
        .str.split(",", expand=True)
    )

    df["Latitude"] = pd.to_numeric(df["Latitude"])
    df["Longitude"] = pd.to_numeric(df["Longitude"])

    return df

#creer des catégories de stations , petites, moyennes, grandes, selon la capacité de la station
def stations_type(df):
    conditions = [
        (df['Capacité de la station'] < 20),
        (df['Capacité de la station'] >= 20) & (df['Capacité de la station'] <= 40),
        (df['Capacité de la station'] > 40)
    ]
    choices = ['Petite', 'Moyenne', 'Grande']
    df['Type de station'] = np.select(conditions, choices, default='Inconnu')
    return df

#creer une classe de disponibilité, selon le taux de vélos disponibles, critique, faible, moyenne, bonne
def availability_class(df):
    conditions = [
        (df['Taux de velos disponibles'] < 10),
        (df['Taux de velos disponibles'] >= 10) & (df['Taux de velos disponibles'] < 30),
        (df['Taux de velos disponibles'] >= 30) & (df['Taux de velos disponibles'] < 70),
        (df['Taux de velos disponibles'] >= 70)
    ]
    choices = ['Critique', 'Faible', 'Moyenne', 'Bonne']
    df['Classe de disponibilité'] = np.select(conditions, choices, default='Inconnu')
    return df





#####################################################################
#                      FONCTION PRINCIPALE                          #
#####################################################################

def clean_dataset(dataset : pd.DataFrame, type_dataset: str):
    if type_dataset == "meteo":
        #Fonctions de nettoyage communes
        clean_df_meteo = Cleaning(dataset, ["identifiant_station", "date_observation"],
                                  "date_observation")
        dataset = clean_df_meteo.get_df()

        #Fonctions particulières
        dataset = classify_station_type(dataset)

    elif type_dataset == "velib":
        #Fonctions de nettoyage communes
        clean_df_meteo = Cleaning(dataset, 
                                  ["Identifiant station", 
                                            "Actualisation de la donnée"], 
                                            "Actualisation de la donnée", 
                                            list_keep_cols=
                                                ["Capacité de la station", 
                                                "Nombre bornettes libres", 
                                                "Nombre total vélos disponibles", 
                                                "Vélos électriques disponibles",
                                                "Vélos mécaniques disponibles"])
        dataset = clean_df_meteo.get_df()

        #Fonctions particulières
        dataset = drop_rows_with_zero(dataset, cols=['Capacité de la station', 
                                                     'Nombre bornettes libres', 
                                                     'Nombre total vélos disponibles'])
        dataset = drop_invalid_capacities(dataset)
        dataset = create_station_status(dataset)
        dataset = create_availability_rates(dataset)
        dataset = extract_coordinates(dataset)
        dataset = stations_type(dataset)
        dataset = availability_class(dataset)

    else:
        raise("Type du dataset inconnu")

    return dataset