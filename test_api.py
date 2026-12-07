from fastapi.testclient import TestClient

from main import app

import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

import main
from main import app

client = TestClient(app)

@pytest.fixture
def base_test(tmp_path, monkeypatch):
    chemin = tmp_path / "test.db"
    connexion = sqlite3.connect(chemin)
    schema = (Path(__file__).parent / "schema.sql").read_text(encoding="utf-8")
    connexion.executescript(schema)
    connexion.close()
    monkeypatch.setattr(main, "CHEMIN_BASE", chemin)
    return chemin

def test_accueil():
    reponse = client.get("/")
    assert reponse.status_code == 200
    assert reponse.json() == {"message": "Bienvenue sur l'API de la boutique"}


def test_client_inexistant():
    reponse = client.get("/clients/999")
    assert reponse.status_code == 404


def test_appel_un_client():
    reponse = client.get("/clients/1")
    assert reponse.json()["nom"] == "Dupont"


def test_numero_client_str():
    reponse = client.get("/clients/abc")
    assert reponse.status_code == 422
 
    
def test_client_sans_commandes():
    reponse = client.get("/clients/5/commandes")
    assert reponse.json() == []
    

def test_mode_demo():
    reponse = client.get("/clients/1/analyse")
    assert reponse.json()["mode"] == "demo"


def test_envoi_client_sans_ville():
    reponse = client.post("/clients", json={"nom": "Aramis", "email": "aramis@mail.fr"})
    assert reponse.status_code == 422 
    

def test_creation_client(base_test):
    reponse = client.post("/clients/", json={"nom": "Aramis", "email": "aramis@mail.fr", "ville" : "Paris"})
    assert reponse.status_code == 201
    assert reponse.json()["id"] == 6
    

def test_creation_client_email_deja_utilise(base_test):
    reponse = client.post("/clients/", json={"nom": "Aramis", "email": "dupont@mail.fr", "ville" : "Paris"})
    assert reponse.status_code == 409
