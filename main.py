import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException

CHEMIN_BASE = Path(__file__).parent / "boutique.db"
app = FastAPI(title="API de la boutique")

def ouvrir_connexion():
    connexion = sqlite3.connect(CHEMIN_BASE)
    connexion.row_factory = sqlite3.Row
    connexion.execute("PRAGMA foreign_keys = ON")
    return connexion

@app.get("/")
def accueil():
    return {"message": "Bienvenue sur l'API de la boutique"}

@app.get("/bonjour/{prenom}")

def bonjour(prenom: str):
    return {"message" : f"Bonjour {prenom} !"}

@app.get("/clients")
def liste_clients():
    connexion = ouvrir_connexion()
    lignes = connexion.execute("SELECT nom, id, ville FROM clients ORDER BY nom DESC").fetchall()      # 1. la requête : id, nom, ville, triés par nom
    connexion.close()
    return [dict(ligne) for ligne in lignes]                                    # 2. une liste de dictionnaires


@app.get("/clients/{client_id}")
def un_client(client_id: int):
    connexion = ouvrir_connexion()
    ligne = connexion.execute(
        "SELECT id, nom, ville FROM clients WHERE id = ?",
        (client_id,),
    ).fetchone()
    connexion.close()

    if ligne is None:
        raise HTTPException(status_code=404, detail=f"Client {client_id} introuvable")
    return dict(ligne)