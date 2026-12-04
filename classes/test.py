# Importation des bibliothèques nécessaires
import pandas as pd

from api.api_client import fetch_dataset
from Marie.cleaning import clean_dataset
from classes.stockage import stocker_class

# USE_CACHE = True  -> utilisation de données locales
# USE_CACHE = False -> utilisation de données API en directe
USE_CACHE = True

# Chargement du DataFrame
#df = pd.read_csv("../../api/data/backup/velib.csv")
#df = pd.read_csv("../../api/data/backup/meteo.csv")

#df_velib = fetch_dataset("velib", use_cache = USE_CACHE)
#df_meteo = fetch_dataset("meteo", use_cache = USE_CACHE)

# Chargement des DataFrame
df_velib = fetch_dataset("velib")
df_meteo = fetch_dataset("meteo")

# Nettoyage des DataFrame
df_velib = clean_dataset(df_velib, "velib")
df_meteo = clean_dataset(df_meteo, "meteo")

# Test de vérification de la récupération des données
# print(df_velib.describe())
# print(df_meteo.describe())

# Conversion des lignes du dataframe en objets
#stations = convertir_station_velib(df_velib)
#meteo_observations = convertir_meteo(df_meteo)

# Appel de stockage pour tester si tout fonctionne correctement
datasets = stocker_class(df_velib, df_meteo)


# Affichage
print("Liste des stations Velib :\n")
for i in range(10):
    station = datasets.list_stations_velib[i]
    print(station)

print("\n--------------------\n")

print("Liste des observations météo :\n")
for i in range(10):
    observation = datasets.list_meteo[i]
    print(observation)