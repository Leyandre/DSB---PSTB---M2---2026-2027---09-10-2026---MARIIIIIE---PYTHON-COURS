# Importation des bibliothèques nécessaires
import pandas as pd

# Importation des classes nécessaires
from classes.conversion import Dataset_Manager

def stocker_class(dataset_1: pd.DataFrame, dataset_2: pd.DataFrame, type_dataset_1: str, type_dataset_2: str) -> list:
    """
    Fonction qui permet de créer les instances de classes de chaque ligne du dataset.
    Elle crée une classe contenant deux listes d'objets : une pour les stations Velib et une pour les observations météo.

    Args:
        dataset_1 (pd.DataFrame): Le premier DataFrame contenant les données à convertir.
        dataset_2 (pd.DataFrame): Le deuxième DataFrame contenant les données à convertir.
        type_dataset_1 (str): Le type du premier dataset.
        type_dataset_2 (str): Le type du deuxième dataset.

    Returns:
        class: Un objet de type Dataset_Manager contenant deux listes d'objets de type StationVelib et Meteo.
    """

    # Créer une instance de Dataset_Manager pour gérer les datasets et convertir les données en objets
    datasets_class = Dataset_Manager(dataset_1, dataset_2, type_dataset_1, type_dataset_2)

    # Associer les stations météo les plus proches à chaque station Velib
    datasets_class.associer_meteo_all_stations()  # Associer les stations météo les plus proches à chaque station Velib

    return datasets_class