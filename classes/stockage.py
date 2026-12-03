# Importation des bibliothèques nécessaires
import pandas as pd

# Importation des classes nécessaires
from classes.conversion import Dataset_Manager

def stocker_class(dataset_velib: pd.DataFrame, dataset_meteo: pd.DataFrame) -> Dataset_Manager:
    """
    Fonction qui permet de créer les instances de classes de chaque ligne du dataset.
    Elle crée une classe contenant deux listes d'objets : une pour les stations Velib et une pour les observations météo.

    Args:
        dataset_velib (pd.DataFrame): Le DataFrame contenant les données des stations Velib.
        dataset_meteo (pd.DataFrame): Le deuxième DataFrame contenant les données météo.

    Returns:
        class: Un objet de type Dataset_Manager contenant deux listes d'objets de type StationVelib et Meteo.
    """

    # Créer une instance de Dataset_Manager pour gérer les datasets et convertir les données en objets
    datasets_class = Dataset_Manager(dataset_velib, dataset_meteo)

    # Associer les stations météo les plus proches à chaque station Velib
    datasets_class.associer_meteo_all_stations()  # Associer les stations météo les plus proches à chaque station Velib

    return datasets_class