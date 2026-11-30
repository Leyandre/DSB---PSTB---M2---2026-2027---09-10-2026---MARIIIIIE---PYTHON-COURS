import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

class Cleaning:
    def __init__(self, df: pd.DataFrame, primary_keys: list):
        self.df = df
        self.primary_keys = primary_keys
        self.outlayers()
        self.format_datetime()
        self.missing_values()
        self.df = self.df.drop_duplicates(subset=self.primary_keys,keep="first")


    def get_df(self):
        return self.df

    def print_all_info(self):
        print("===== DESCRIPTION =====")
        print(self.df.describe().to_string())

        print("===== SHAPE =====")
        print(self.df.shape)
        
        print("===== HEAD =====")
        print(self.df.head().to_string())

        print("===== COLONNES =====")
        print(list(self.df.columns))

        print("===== INFO =====")
        self.df.info()

# etape 3 : identifier les problèmes les valeurs manquantes
    def missing_values(self):
        unkown_values = self.df.isna().sum()
        print("Nombre de valeurs manquantes :",unkown_values)

# etape 3 : identifier les problèmes les doublons
    def drop_doublons(self, col : str):
        print("===== DOUBLONS =====")
        print(type(self.df[col][0]))
        doublons = self.df[col].duplicated().sum()
        print(f"Nombre de doublons : {doublons}")
        if doublons >= 1:
            self.df = self.df.drop_duplicates(subset=[col])
        else:
            print("no doublons")  

#MAJ quantiles 
    def maj_quantiles(self, col: str):
        self.Q1 = self.df[col].quantile(0.25)
        self.Q3 = self.df[col].quantile(0.75)
        self.IQR = self.Q3 - self.Q1

# etape 4 : valeurs abérrantes (changer ne pas oublier d'enlever les colonnes categorielles et faire ca sur tout le dataset)
    def outlayers(self):
        for col in self.df.select_dtypes(include=['float64', 'int64']).columns:
            if col not in self.primary_keys:
                #On met à jour les quantiles gardés en cache dans la classe, pour récupérer ceux de cette colonne
                self.maj_quantiles(col)

                lower_bound = self.Q1 - 1.5 * self.IQR
                upper_bound = self.Q3 + 1.5 * self.IQR

                # Identifier les lignes contenant des outliers
                outliers = self.df[   (self.df[col] < lower_bound) |   (self.df[col] > upper_bound)
                ]

                print(f"Nombre de valeurs aberrantes dans la colonne {col} : {len(outliers)}")

                # Supprimer les lignes contenant des outliers
                self.df = self.df.drop(outliers.index)

    #supprimer les colonnes inutiles
    def drop_col(self, cols: list):
        for col in cols:
            if col in self.df.columns:
                self.df = self.df.drop(columns=[col])
                print(f"Colonne '{col}' supprimée.")
            else:   print(f"Colonne '{col}' non trouvée dans le DataFrame.")
        return self.df

    #transformer les colonnes de type datetime et avec le bon format :
    def format_datetime(self):
        for col in self.df.columns:
            try :
                self.df[col] = pd.to_datetime(self.df[col])

                # Arrondie l'heure à la valeur basse
                self.df[col] = (self.df[col].dt.floor("h"))

                # Heure
                self.df["heure"] = (self.df[col].dt.hour)
                self.df["jour"] = (self.df[col].dt.date)
                # Jour de la semaine (0=Lundi, 6=Dimanche)
                self.df["jour_semaine"] = (self.df[col].dt.weekday)
                self.df["nom_jour"] = (self.df[col].dt.day_name())
                self.df["weekend"] = (self.df[col].dt.weekday >= 5)
                self.df["mois"] = (self.df[col].dt.month)
                self.df["annee"] = (self.df[col].dt.year)

            except (ValueError, TypeError):
                continue