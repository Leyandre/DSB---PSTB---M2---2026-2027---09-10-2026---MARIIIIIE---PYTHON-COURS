# Importation des bibliothèques nécessaires
import pandas as pd

from classes.StationVelib import StationVelib
from classes.Meteo import Meteo

# Fonctions de conversion

# Conversion de OUI/NON en True/False
def convertir_bool(val : str) -> bool:
    if val == "OUI":
        return True
    elif val == "NON":
        return False
    else:
        return None

# Ajouter les données dans une liste d'objets StationVelib
def convertir_station_velib(dataframe: pd.DataFrame) -> list[StationVelib]:
    list_stations_velib = []

    for _, ligne in dataframe.iterrows():
        station = StationVelib(
            identifiant_station = int(ligne["Identifiant station"]),
            nom_station = ligne["Nom station"],
            en_fonctionnement = convertir_bool(ligne["Station en fonctionnement"]),
            capacite = int(ligne["Capacité de la station"]),
            nb_bornettes_libres = int(ligne["Nombre bornettes libres"]),
            nb_total_velo_dispo = int(ligne["Nombre total vélos disponibles"]),
            nb_velo_meca = int(ligne["Vélos mécaniques disponibles"]),
            nb_velo_elec = int(ligne["Vélos électriques disponibles"]),
            borne_paiement_dispo = convertir_bool(ligne["Borne de paiement disponible"]),
            retour_velib_possible = convertir_bool(ligne["Retour vélib possible"]),
            actualisation_donnee = ligne["Actualisation de la donnée"],
            coordonnees = ligne["Coordonnées géographiques"],
            commune = ligne["Nom communes équipées"],
            code_insee = ligne["Code INSEE communes équipées"],
            horaire_ouverture = ligne["station_opening_hours"]
        )

        list_stations_velib.append(station)

    return list_stations_velib


# Ajouter les données dans une liste d'objets Meteo
def convertir_meteo(dataframe: pd.DataFrame) -> list[Meteo]:
    list_meteo = []

    for _, ligne in dataframe.iterrows():
        observation = Meteo(
            identifiant_station = int(ligne["identifiant_station"]),
            latitude = float(ligne["latitude"]),
            longitude = float(ligne["longitude"]),
            date_observation = ligne["date_observation"],
            temperature_celsius = float(ligne["temperature_celsius"]),
            point_rosee_celsius = float(ligne["point_rosee_celsius"]),
            humidite_relative_pct = float(ligne["humidite_relative_pct"]),
            direction_vent_deg = float(ligne["direction_vent_deg"]),
            vitesse_vent_ms = float(ligne["vitesse_vent_ms"]),
            visibilite_m = float(ligne["visibilite_m"]),
            pression_station_pa = float(ligne["pression_station_pa"]),
            pression_mer_pa = float(ligne["pression_mer_pa"])
        )

        list_meteo.append(observation)

    return list_meteo