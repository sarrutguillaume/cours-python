import csv
import sqlite3
from pathlib import Path

DOSSIER = Path(__file__).parent
CHEMIN_BASE = DOSSIER / "boutique.db"
CHEMIN_RAPPORT = DOSSIER / "rapport_sql.csv"

REQUETE = """
    SELECT cl.nom,
           COUNT(co.id)                 AS nb_commandes,
           COALESCE(SUM(co.montant), 0) AS total_client
    FROM clients AS cl
    LEFT JOIN commandes AS co ON co.client_id = cl.id
    GROUP BY cl.id, cl.nom
    ORDER BY total_client DESC
"""

# 1. Lire
connexion = sqlite3.connect(CHEMIN_BASE)
connexion.row_factory = sqlite3.Row
rapport = [dict(ligne) for ligne in connexion.execute(REQUETE)]
connexion.close()

# 2. Écrire
with open(CHEMIN_RAPPORT, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["nom", "nb_commandes", "total_client"])
    writer.writeheader()
    writer.writerows(rapport)

print(f"Rapport écrit : {len(rapport)} clients")