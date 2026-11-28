import sqlite3
from pathlib import Path

DOSSIER = Path(__file__).parent
CHEMIN_BASE = DOSSIER / "boutique.db"


def ajouter_client(connexion, nom, email, ville):
    """Ajoute un client. Renvoie son id, ou None si l'e-mail existe déjà."""
    try:
        curseur = connexion.execute(
            "INSERT INTO clients (nom, email, ville) VALUES (?, ?, ?)",   # les colonnes, puis des ?
            (nom, email, ville),                                          # les variables, dans l'ordre
        )
        connexion.commit()                 # valider, sinon l'insertion est perdue
        return curseur.lastrowid           # l'id que SQLite vient d'attribuer
    except sqlite3.IntegrityError as erreur:
        print(f"Client refusé ({email}) : {erreur}")
        return None

#--- Tests ---
connexion = sqlite3.connect(CHEMIN_BASE)
connexion.execute("PRAGMA foreign_keys = ON")

print(ajouter_client(connexion, "Petit", "petit@mail.fr", "Menton"))   # 6 (un nouvel id)
print(ajouter_client(connexion, "Petit", "petit@mail.fr", "Menton"))   # message + None
print(ajouter_client(connexion, None, "nouveau@mail.fr", "Nice"))
connexion.close()