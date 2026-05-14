import pandas as pd
import numpy as np

# Paramètres
np.random.seed(42)
n_clients = 20
mois = pd.date_range(start="2023-01-01", periods=24, freq="MS")

# Liste de clients (entreprises fictives)
clients = [f"Entreprise_{i}" for i in range(1, n_clients + 1)]
secteurs = ["BTP", "Commerce", "Services", "Industrie", "Agriculture"]

# Génération du dataset
rows = []
for client in clients:
    secteur = np.random.choice(secteurs)
    for date in mois:
        ca = np.random.randint(50000, 500000)
        charges = ca * np.random.uniform(0.5, 0.9)
        resultat = ca - charges
        rows.append({
            "client": client,
            "secteur": secteur,
            "date": date,
            "chiffre_affaires": round(ca, 2),
            "charges": round(charges, 2),
            "resultat_net": round(resultat, 2)
        })

df = pd.DataFrame(rows)
df.to_csv("donnees_financieres.csv", index=False)
print("✅ Dataset créé avec succès !")
print(df.head(10))