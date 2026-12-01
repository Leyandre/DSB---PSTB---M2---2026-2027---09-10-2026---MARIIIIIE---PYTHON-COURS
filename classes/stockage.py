# Importation des modules nécessaires
import pandas as pd
from classes.conversion import convertir_station_velib, convertir_meteo

def stocker_class(dataframe: pd.DataFrame, type_donnees: str) -> list:
    """
    Fonction qui permet de créer les instances de classes de chaque ligne du dataset.
    Elle crée deux listes d'objets : une pour les stations Velib et une pour les observations météo.

    Args:
        dataframe (pd.DataFrame): Le DataFrame contenant les données à convertir.
        type_donnees (str): Le type de données ("velib" ou "meteo").

    Returns:
        list: Une liste d'objets.
    """
    
    if type_donnees == "velib":
        return convertir_station_velib(dataframe)
    elif type_donnees == "meteo":
        return convertir_meteo(dataframe)
    else:
        raise ValueError("Type de données non reconnu. Les seules types existants sont 'velib' ou 'meteo'.")