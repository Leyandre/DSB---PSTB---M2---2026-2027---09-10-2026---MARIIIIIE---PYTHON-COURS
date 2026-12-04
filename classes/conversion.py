# Importation des bibliothèques nécessaires
import pandas as pd
from datetime import date, datetime

# Importation des classes nécessaires
from classes.StationVelib import StationVelib
from classes.Meteo import Meteo


class Dataset_Manager ():

    def __init__(self, dataset_velib: pd.DataFrame, dataset_meteo: pd.DataFrame) -> None:
        """
        Classe permettant de gérer les datasets et de convertir les données en objets.

        Args:
            dataset_velib (pd.DataFrame): Le premier DataFrame contenant les données à convertir.
            dataset_meteo (pd.DataFrame): Le deuxième DataFrame contenant les données à convertir.
        

            dataset_2 (pd.DataFrame): Le deuxième DataFrame contenant les données à convertir.

        Raises:
            ValueError: Si les types de datasets ne sont pas reconnus. 
        """

        self.list_meteo = self.convertir_meteo(dataset_meteo)
        self.list_stations_velib = self.convertir_station_velib(dataset_velib)

    # Fonctions de conversion

    # Conversion de OUI/NON en True/False
    def convertir_bool(self, val : str) -> bool:
        if val == "OUI":
            return True
        elif val == "NON":
            return False
        elif val == "VRAI":
                    return True
        elif val == "FAUX":
                    return False
        elif val == "TRUE":
                    return True
        elif val == "FALSE":
                    return False
        else:
            return None

    # Conversion des coordonnées géographiques en tuple (latitude, longitude) 
    # car les coordonnées dans le dataset sont sous forme de string "lat,long"
    def convertir_coordonnees(self, val) -> tuple[float, float] | None:
        if pd.isna(val):    # On vérifie si la valeur est vide pour éviter les erreurs de conversion
            return None
        
        lat, long = str(val).split(",")

        return float(lat), float(long)

    def convertir_actualisation_donnee(self, val):
        if pd.isna(val) : # On vérifie si la valeur est vide pour éviter les erreurs de conversion
            return None
        if isinstance(val, pd.Timestamp):
            return val.to_pydatetime()
        if isinstance(val, datetime):
            return val
        return datetime.strptime(str(val), "%Y-%m-%d %H:%M:%S")
    

    # Ajouter les données dans une liste d'objets StationVelib
    def convertir_station_velib(self, dataframe: pd.DataFrame) -> list[StationVelib]:
        list_stations_velib = []

        for _, ligne in dataframe.iterrows():
            station = StationVelib(
                identifiant_station = int(ligne["Identifiant station"]),
                nom_station = ligne["Nom station"],
                en_fonctionnement = self.convertir_bool(ligne["Station en fonctionnement"]),
                capacite = int(ligne["Capacité de la station"]),
                nb_bornettes_libres = int(ligne["Nombre bornettes libres"]),
                nb_total_velo_dispo = int(ligne["Nombre total vélos disponibles"]),
                nb_velo_meca = int(ligne["Vélos mécaniques disponibles"]),
                nb_velo_elec = int(ligne["Vélos électriques disponibles"]),
                borne_paiement_dispo = self.convertir_bool(ligne["Borne de paiement disponible"]),
                retour_velib_possible = self.convertir_bool(ligne["Retour vélib possible"]),
                actualisation_donnee = self.convertir_actualisation_donnee(ligne["Actualisation de la donnée"]),
                coordonnees = self.convertir_coordonnees(ligne["Coordonnées géographiques"]),
                commune = ligne["Nom communes équipées"],
                code_insee = ligne["Code INSEE communes équipées"],
                horaire_ouverture = ligne["station_opening_hours"],
                observations_meteo = self.list_meteo
            )

            list_stations_velib.append(station)

        return list_stations_velib

    # Ajouter les données dans une liste d'objets Meteo
    def convertir_meteo(self, dataframe: pd.DataFrame) -> list[Meteo]:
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
                pression_mer_pa = float(ligne["pression_mer_pa"]),
                type_station = int(ligne["type_station"])
            )

            list_meteo.append(observation)

        return list_meteo


    # Fonction pour associer la station météo la plus proche de chaque station Velib
    def associer_meteo_all_stations(self) -> None:
        for station in self.list_stations_velib:
            station.associer_meteo(self.list_meteo)