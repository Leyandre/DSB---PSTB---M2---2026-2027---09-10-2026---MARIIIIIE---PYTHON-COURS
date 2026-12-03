# Importation des bibliothèques nécessaires
from datetime import date, datetime
from math import sqrt

# Importation des classes nécessaires
from classes.Meteo import Meteo

class StationVelib():
    # Constructeur de la classe
    def __init__(self,
                identifiant_station: int,
                nom_station: str = None,
                en_fonctionnement: bool = False,
                nb_bornettes_libres: int = None,
                nb_total_velo_dispo: int = None,
                nb_velo_meca: int = None,
                nb_velo_elec: int = None,
                capacite: int = None,
                borne_paiement_dispo: bool = False,
                retour_velib_possible: bool = False,
                actualisation_donnee: datetime = None,
                coordonnees: tuple[float, float] = None,
                commune: str = None,
                code_insee: str = None,
                horaire_ouverture: str = None,
                observations_meteo: list[Meteo] = None
                ):

        self.identifiant_station = identifiant_station
        self.nom_station = nom_station
        self.en_fonctionnement = en_fonctionnement
        self.nb_bornettes_libres = nb_bornettes_libres
        self.nb_total_velo_dispo = nb_total_velo_dispo
        self.nb_velo_meca = nb_velo_meca
        self.nb_velo_elec = nb_velo_elec
        self.capacite = capacite
        self.borne_paiement_dispo = borne_paiement_dispo
        self.retour_velib_possible = retour_velib_possible
        self.actualisation_donnee = actualisation_donnee
        self.coordonnees = coordonnees
        self.commune = commune
        self.code_insee = code_insee
        self.horaire_ouverture = horaire_ouverture
        self.meteo = self.associer_meteo(observations_meteo)  # Attribut pour stocker les données météo associées à la station

    # Methodes de la classe

    # Calcul de la distance a vol d'oiseau en km entre la station et une station meteo
    def distance_km(self, point_a: tuple[float, float], point_b: tuple[float, float]) -> float:
        # Approximation simple : distance euclidienne
        distance = sqrt((point_b[0] - point_a[0]) ** 2 + (point_b[1] - point_a[1]) ** 2) 

        #dist_lat = (point_b[0] - point_a[0]) * 111                                         # 1° de latitude ≈ 111 km
        #dist_long = (point_b[1] - point_a[1]) * 111 * cos(radians(point_a[0]))             # 1° de longitude est plus court
        #dist_avancee = sqrt(dist_lat ** 2 + dist_long ** 2)

        return distance

    # Fonction permettant de trouver la station météo la plus proche de la station Velib
    def trouver_meteo_la_plus_proche(self, observations: list[Meteo]) -> Meteo | None:
        """
        Trouve la station météo la plus proche de cette station Velib.

        Args:
            observations (list[Meteo]): Liste de toutes les stations météo disponibles.

        Returns:
            Meteo | None: La station météo la plus proche ou None si aucune comparaison n'est possible.
        """

        # On ignore les stations sans coordonnées valides (de la station Velib ou de la météo)
        lat, long = self.coordonnees
        if lat is None or long is None:
            return None

        candidates = [meteo for meteo in observations]

        # Si la liste des stations météo candidates est vide, on retourne None
        if (candidates == []) or (len(candidates) == 0):
            return None

        # On calcule la distance entre la station Velib et chaque station météo, et on récupère la plus proche
        plus_proche = min(candidates, key=lambda m: self.distance_km(self.coordonnees, m.coordonnees))

        return plus_proche

    # Méthode pour associer les station météo la plus proche à la station
    def associer_meteo(self, observations: list['Meteo']) -> Meteo:
        """
        Associe les données météo à la station Velib.

        Args:
            observations (list[Meteo]): Liste de toutes les stations météo disponibles.
        """
        return self.trouver_meteo_la_plus_proche(observations)

    # Fonction permettant de creer un tableau permettant de creer un modele de machine learning

    # toString : méthode permettant d'afficher ce string quand on print l'instance de l'objet
    def __str__(self):
        return (f"Station {self.nom_station} d'identifiant {self.identifiant_station} et située à {self.commune}, "
                f"a été actualisée pour la dernière fois le {self.actualisation_donnee}. "
                f"Cette station possède actuellement {self.nb_total_velo_dispo} vélos disponibles, "
                f"dont {self.nb_velo_meca} mécaniques et {self.nb_velo_elec} électriques.")