# Importation des bibliothèques nécessaires
import pandas as pd

from api.api_client import fetch_dataset
from classes.conversion import convertir_station_velib, convertir_meteo

# USE_CACHE = True  -> utilisation de données locales
# USE_CACHE = False -> utilisation de données API en directe
USE_CACHE = True

# Chargement du DataFrame
#df = pd.read_csv("../../api/data/backup/velib.csv")
#df = pd.read_csv("../../api/data/backup/meteo.csv")

#df_velib = fetch_dataset("velib", use_cache = USE_CACHE)
#df_meteo = fetch_dataset("meteo", use_cache = USE_CACHE)

df_velib = fetch_dataset("velib")
df_meteo = fetch_dataset("meteo")


# Test de vérification de la récupération des données
# print(df_velib.describe())
# print(df_meteo.describe())

# Conversion des lignes du dataframe en objets
stations = convertir_station_velib(df_velib)
meteo_observations = convertir_meteo(df_meteo)

# Affichage
print("Liste des stations Velib :\n")
for station in stations[10]:
    print(station)

print("\n--------------------\n")

print("Liste des observations météo :\n")
for observation in meteo_observations[10]:
    print(observation)