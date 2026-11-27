import sqlite3
from pathlib import Path

CHEMIN_BASE = Path(__file__).parent / "boutique.db"

connexion = sqlite3.connect(CHEMIN_BASE)
connexion.row_factory = sqlite3.Row      # juste après connect()


connexion.execute("PRAGMA foreign_keys = ON") # à refaire à chaque connexion

curseur = connexion.execute("SELECT nom, ville FROM clients ORDER BY nom")
for ligne in connexion.execute("SELECT nom, ville FROM clients"):
    print(ligne["nom"], ligne["ville"])
lignes = curseur.fetchall()

print(lignes)
for nom, ville in lignes:
    print(f"{nom} habite à {ville}")

connexion.close()