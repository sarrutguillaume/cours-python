"""Crée boutique.db à partir de schema.sql (tables + données de départ).

Usage : python init_db.py
"""

import sqlite3
from pathlib import Path

DOSSIER = Path(__file__).parent
CHEMIN_BASE = DOSSIER / "boutique.db"
CHEMIN_SCHEMA = DOSSIER / "schema.sql"

if CHEMIN_BASE.exists():
    print(f"{CHEMIN_BASE.name} existe déjà : rien à faire.")
    print("Pour repartir de zéro, supprime le fichier puis relance ce script.")
    raise SystemExit

connexion = sqlite3.connect(CHEMIN_BASE)
connexion.executescript(CHEMIN_SCHEMA.read_text(encoding="utf-8"))
connexion.commit()
nb_clients = connexion.execute("SELECT COUNT(*) FROM clients").fetchone()[0]
nb_commandes = connexion.execute("SELECT COUNT(*) FROM commandes").fetchone()[0]
connexion.close()

print(f"{CHEMIN_BASE.name} créée : {nb_clients} clients, {nb_commandes} commandes.")
