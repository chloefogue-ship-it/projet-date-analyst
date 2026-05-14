import sqlite3
import pandas as pd

# ── Chargement des données ────────────────────────────────
df = pd.read_csv("donnees_nettoyees.csv")
conn = sqlite3.connect(":memory:")
df.to_sql("financier", conn, index=False, if_exists="replace")

print("═" * 55)
print("🗄️  SIMULATION PL/SQL — ANALYSE FINANCIÈRE")
print("═" * 55)

# ═══════════════════════════════════════════════════════════
# 📌 1. CREATE VIEW — Vue analytique (comme une procédure)
# ═══════════════════════════════════════════════════════════
conn.execute("""
    CREATE VIEW vue_performance AS
    SELECT
        client,
        secteur,
        ROUND(SUM(chiffre_affaires), 2) AS ca_total,
        ROUND(SUM(charges), 2)          AS charges_total,
        ROUND(SUM(resultat_net), 2)     AS resultat_total,
        ROUND(AVG(marge_nette), 2)      AS marge_moyenne
    FROM financier
    GROUP BY client, secteur
""")
print("\n✅ Vue 'vue_performance' créée")

# ═══════════════════════════════════════════════════════════
# 📌 2. CASE WHEN — Classification des entreprises (IF/ELSE)
# ═══════════════════════════════════════════════════════════
print("\n📌 Classification des entreprises par performance :")
query_classif = """
    SELECT
        client,
        secteur,
        ca_total,
        marge_moyenne,
        CASE
            WHEN marge_moyenne >= 30 THEN '🟢 Excellente'
            WHEN marge_moyenne >= 20 THEN '🟡 Bonne'
            WHEN marge_moyenne >= 10 THEN '🟠 Moyenne'
            ELSE '🔴 Faible'
        END AS performance
    FROM vue_performance
    ORDER BY marge_moyenne DESC
"""
df_classif = pd.read_sql(query_classif, conn)
print(df_classif.to_string(index=False))

# ═══════════════════════════════════════════════════════════
# 📌 3. Sous-requête — Entreprises au-dessus de la moyenne
# ═══════════════════════════════════════════════════════════
print("\n📌 Entreprises au-dessus de la marge moyenne globale :")
query_above = """
    SELECT client, secteur, marge_moyenne
    FROM vue_performance
    WHERE marge_moyenne > (
        SELECT AVG(marge_moyenne) FROM vue_performance
    )
    ORDER BY marge_moyenne DESC
"""
df_above = pd.read_sql(query_above, conn)
print(df_above.to_string(index=False))

# ═══════════════════════════════════════════════════════════
# 📌 4. Rapport automatique — Synthèse par secteur
# ═══════════════════════════════════════════════════════════
print("\n📌 Rapport automatique par secteur :")
query_rapport = """
    SELECT
        secteur,
        COUNT(DISTINCT client)          AS nb_clients,
        ROUND(SUM(ca_total), 2)         AS ca_total_secteur,
        ROUND(AVG(marge_moyenne), 2)    AS marge_moyenne_secteur,
        ROUND(MAX(marge_moyenne), 2)    AS meilleure_marge,
        ROUND(MIN(marge_moyenne), 2)    AS moins_bonne_marge
    FROM vue_performance
    GROUP BY secteur
    ORDER BY ca_total_secteur DESC
"""
df_rapport = pd.read_sql(query_rapport, conn)
print(df_rapport.to_string(index=False))

# Sauvegarde
df_classif.to_csv("rapport_performance.csv", index=False)
print("\n✅ Rapport sauvegardé : rapport_performance.csv")

conn.close()