# Importation des bibliothèques nécessaires
import pandas as pd

# Importation des classes nécessaires
from classes.StationVelib import StationVelib
from classes.Meteo import Meteo


class Dataset_Manager ():

    def __init__(self, dataset_1: pd.DataFrame, dataset_2: pd.DataFrame, type_dataset_1: str, type_dataset_2: str) -> None:
        """
        Classe permettant de gérer les datasets et de convertir les données en objets.

        Args:
            dataset_1 (pd.DataFrame): Le premier DataFrame contenant les données à convertir.
            dataset_2 (pd.DataFrame): Le deuxième DataFrame contenant les données à convertir.
            type_dataset_1 (str): Le type du premier dataset.
            type_dataset_2 (str): Le type du deuxième dataset.

        Raises:
            ValueError: Si les types de datasets ne sont pas reconnus. 
        """

        if (type_dataset_1 == "velib") and (type_dataset_2 == "meteo"):
            self.list_stations_velib = self.convertir_station_velib(dataset_1)
            self.list_meteo = self.convertir_meteo(dataset_2)
        elif (type_dataset_1 == "meteo") and (type_dataset_2 == "velib"):
            self.list_stations_velib = self.convertir_station_velib(dataset_2)
            self.list_meteo = self.convertir_meteo(dataset_1)
        else:
            raise ValueError("Type dataset inconnu, seules 'velib' et 'meteo' sont acceptés.")


    # Fonctions de conversion

    # Conversion de OUI/NON en True/False
    def convertir_bool(self, val : str) -> bool:
        if val == "OUI":
            return True
        elif val == "NON":
            return False
        else:
            return None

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
                actualisation_donnee = ligne["Actualisation de la donnée"],
                coordonnees = ligne["Coordonnées géographiques"],
                commune = ligne["Nom communes équipées"],
                code_insee = ligne["Code INSEE communes équipées"],
                horaire_ouverture = ligne["station_opening_hours"]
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
                pression_mer_pa = float(ligne["pression_mer_pa"])
            )

            list_meteo.append(observation)

        return list_meteo


    # Fonction pour associer la station météo la plus proche de chaque station Velib
    def associer_meteo_all_stations(self) -> None:
        for station in self.list_stations_velib:
            meteo_proche = station.trouver_meteo_la_plus_proche(self.list_meteo)
            station.meteo = meteo_proche