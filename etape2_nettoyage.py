import pandas as pd
import sqlite3
import numpy as np

# ── 1. Chargement du dataset ──────────────────────────────
df = pd.read_csv("donnees_financieres.csv")

print("═" * 50)
print("📊 EXPLORATION DU DATASET")
print("═" * 50)

# Dimensions
print(f"\n📌 Dimensions : {df.shape[0]} lignes x {df.shape[1]} colonnes")

# Types des colonnes
print("\n📌 Types des colonnes :")
print(df.dtypes)

# Statistiques générales
print("\n📌 Statistiques générales :")
print(df.describe())

# Valeurs manquantes
print("\n📌 Valeurs manquantes :")
print(df.isnull().sum())

# ── 2. Nettoyage ──────────────────────────────────────────
print("\n═" * 50)
print("🧹 NETTOYAGE DES DONNÉES")
print("═" * 50)

# Convertir la date en format datetime
df["date"] = pd.to_datetime(df["date"])

# Ajouter des colonnes utiles
df["annee"] = df["date"].dt.year
df["mois"] = df["date"].dt.month
df["marge_nette"] = round((df["resultat_net"] / df["chiffre_affaires"]) * 100, 2)

print("\n✅ Colonnes ajoutées : annee, mois, marge_nette")
print(df.head(5))

# ── 3. SQL avec SQLite ────────────────────────────────────
print("\n═" * 50)
print("🗄️ REQUÊTES SQL")
print("═" * 50)

# Créer une base de données SQLite en mémoire
conn = sqlite3.connect(":memory:")
df.to_sql("financier", conn, index=False, if_exists="replace")

# Requête 1 : CA total par secteur
print("\n📌 CA total par secteur :")
query1 = """
    SELECT secteur,
           ROUND(SUM(chiffre_affaires), 2) AS ca_total,
           ROUND(AVG(marge_nette), 2) AS marge_moyenne
    FROM financier
    GROUP BY secteur
    ORDER BY ca_total DESC
"""
print(pd.read_sql(query1, conn))

# Requête 2 : Top 5 entreprises les plus rentables
print("\n📌 Top 5 entreprises les plus rentables :")
query2 = """
    SELECT client,
           ROUND(SUM(resultat_net), 2) AS resultat_total,
           ROUND(AVG(marge_nette), 2) AS marge_moyenne
    FROM financier
    GROUP BY client
    ORDER BY resultat_total DESC
    LIMIT 5
"""
print(pd.read_sql(query2, conn))

# Requête 3 : Evolution du CA moyen par année
print("\n📌 Evolution du CA moyen par année :")
query3 = """
    SELECT annee,
           ROUND(AVG(chiffre_affaires), 2) AS ca_moyen,
           ROUND(AVG(marge_nette), 2) AS marge_moyenne
    FROM financier
    GROUP BY annee
    ORDER BY annee
"""
print(pd.read_sql(query3, conn))

# Sauvegarde du dataset nettoyé
df.to_csv("donnees_nettoyees.csv", index=False)
print("\n✅ Dataset nettoyé sauvegardé : donnees_nettoyees.csv")

conn.close()