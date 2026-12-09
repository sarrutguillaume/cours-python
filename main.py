import sqlite3
from pathlib import Path
from analyse import analyser_commandes
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
load_dotenv()

CHEMIN_BASE = Path(__file__).parent / "boutique.db"

app = FastAPI(title="API de la boutique")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5173"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)


class NouveauClient(BaseModel):
    nom: str
    email: str
    ville: str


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
    return {"message": f"Bonjour {prenom} !"}


@app.get("/clients")
def liste_clients():
    connexion = ouvrir_connexion()
    lignes = connexion.execute("SELECT cl.id, cl.nom, cl.ville, COALESCE(sum(co.montant), 0) AS total  FROM clients AS cl LEFT JOIN commandes AS co ON cl.id = co.client_id GROUP BY cl.id, cl.nom, cl.ville ORDER BY cl.nom COLLATE NOCASE").fetchall()
    connexion.close()
    return [dict(ligne) for ligne in lignes]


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


@app.post("/clients", status_code=201)
def creer_client(client: NouveauClient):
    connexion = ouvrir_connexion()
    try:
        curseur = connexion.execute(
            "INSERT INTO clients (nom, email, ville) VALUES (?, ?, ?)",
            (client.nom, client.email, client.ville),
        )
        connexion.commit()
        nouvel_id = curseur.lastrowid
    except sqlite3.IntegrityError:
        connexion.close()
        raise HTTPException(
            status_code=409,
            detail=f"Un client avec l'e-mail {client.email} existe déjà",
        )
    connexion.close()
    return {"id": nouvel_id, "nom": client.nom, "ville": client.ville}

@app.get("/clients/{client_id}/commandes")
def commandes_client(client_id: int):
    un_client(client_id) #le raise permet de renvoyer l'erreur 404 si le client est introuvable. connexion ouverte et fermée.
    connexion = ouvrir_connexion() 
    lignes = connexion.execute(
        "SELECT id, date_commande, montant FROM commandes WHERE client_id = ?", #récupération des commandes
        (client_id,),
        ).fetchall()                               #objet en sqlite3
    commandes = [dict(ligne) for ligne in lignes] #conversion en dictionnaire
    connexion.close()                               #fermeture de connexion. pas de fuite

    return commandes

@app.get("/clients/{client_id}/analyse")
def analyse_client(client_id: int):
    commandes = commandes_client(client_id)
    return analyser_commandes(commandes)


app.mount("/app", StaticFiles(directory=Path(__file__).parent / "front", html=True), name="front")