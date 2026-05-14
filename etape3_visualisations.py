import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── Chargement ────────────────────────────────────────────
df = pd.read_csv("donnees_nettoyees.csv")
df["date"] = pd.to_datetime(df["date"])

# Style général
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (12, 5)

# ═══════════════════════════════════════════════════════════
# 📈 Graphique 1 — Evolution du CA total par mois
# ═══════════════════════════════════════════════════════════
ca_par_mois = df.groupby("date")["chiffre_affaires"].sum().reset_index()

plt.figure()
plt.plot(ca_par_mois["date"], ca_par_mois["chiffre_affaires"], color="#2196F3", linewidth=2)
plt.title("📈 Evolution du Chiffre d'Affaires mensuel", fontsize=14, fontweight="bold")
plt.xlabel("Date")
plt.ylabel("CA (€)")
plt.tight_layout()
plt.savefig("graph1_evolution_ca.png")
plt.show()
print("✅ Graphique 1 sauvegardé")

# ═══════════════════════════════════════════════════════════
# 🥧 Graphique 2 — Répartition du CA par secteur
# ═══════════════════════════════════════════════════════════
ca_par_secteur = df.groupby("secteur")["chiffre_affaires"].sum()

plt.figure()
plt.pie(ca_par_secteur, labels=ca_par_secteur.index, autopct="%1.1f%%",
        colors=sns.color_palette("pastel"))
plt.title("🥧 Répartition du CA par secteur", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("graph2_repartition_secteur.png")
plt.show()
print("✅ Graphique 2 sauvegardé")

# ═══════════════════════════════════════════════════════════
# 📊 Graphique 3 — Marge nette moyenne par secteur
# ═══════════════════════════════════════════════════════════
marge_par_secteur = df.groupby("secteur")["marge_nette"].mean().sort_values(ascending=False)

plt.figure()
sns.barplot(x=marge_par_secteur.index, y=marge_par_secteur.values, palette="Blues_d")
plt.title("📊 Marge nette moyenne par secteur", fontsize=14, fontweight="bold")
plt.xlabel("Secteur")
plt.ylabel("Marge nette (%)")
plt.tight_layout()
plt.savefig("graph3_marge_secteur.png")
plt.show()
print("✅ Graphique 3 sauvegardé")

# ═══════════════════════════════════════════════════════════
# 🔥 Graphique 4 — Heatmap performances mensuelles
# ═══════════════════════════════════════════════════════════
pivot = df.pivot_table(values="marge_nette", index="secteur", columns="mois", aggfunc="mean")

plt.figure(figsize=(14, 5))
sns.heatmap(pivot, annot=True, fmt=".1f", cmap="YlGn", linewidths=0.5)
plt.title("🔥 Heatmap — Marge nette par secteur et par mois", fontsize=14, fontweight="bold")
plt.xlabel("Mois")
plt.ylabel("Secteur")
plt.tight_layout()
plt.savefig("graph4_heatmap.png")
plt.show()
print("✅ Graphique 4 sauvegardé")

print("\n✅ Tous les graphiques sont sauvegardés dans ton dossier Analyst !")