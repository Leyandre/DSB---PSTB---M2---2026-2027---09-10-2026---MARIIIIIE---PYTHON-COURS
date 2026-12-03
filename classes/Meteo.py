# Importation des bibliothèques nécessaires
from datetime import date, datetime

class Meteo() :
    def __init__(self,
                identifiant_station: str,
                latitude: float = None,
                longitude: float = None,
                date_observation: datetime = None,
                temperature_celsius: float = None,
                point_rosee_celsius: float = None,
                humidite_relative_pct: float = None,
                direction_vent_deg: float = None,
                vitesse_vent_ms: float = None,
                visibilite_m: float = None,
                pression_station_pa: float = None,
                pression_mer_pa: float = None,
                type_station: int = None
                ):
        
        self.identifiant_station = identifiant_station
        self.coordonnees = (latitude, longitude)
        self.date_observation = date_observation
        self.temperature_celsius = temperature_celsius
        self.point_rosee_celsius = point_rosee_celsius
        self.humidite_relative_pct = humidite_relative_pct
        self.direction_vent_deg = direction_vent_deg
        self.vitesse_vent_ms = vitesse_vent_ms
        self.visibilite_m = visibilite_m
        self.pression_station_pa = pression_station_pa
        self.pression_mer_pa = pression_mer_pa
        self.categorie = type_station

    # Methodes de la classe
    
    # toString : méthode permettant d'afficher ce string quand on print l'instance de l'objet
    def __str__(self):
        return (f"Station météo d'identifiant {self.identifiant_station} observée le {self.date_observation} et située aux coordonnées "
                f"{self.coordonnees}: la température est de {self.temperature_celsius} °C, et l'humidité est de "
                f"{self.humidite_relative_pct} %, avec un vent de {self.vitesse_vent_ms} m/s.")