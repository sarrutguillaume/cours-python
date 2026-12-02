# Cours Python : du script à l'API conteneurisée

Exercices réalisés en préparation de ma formation **AI engineer** à l'IPSSI Nice (rentrée décembre 2026), et mini-projet final : une **API REST** qui expose une base de données de boutique, conteneurisée avec **Docker**.

**Stack :** Python 3.14 · SQLite · FastAPI · Pydantic · Docker · Git

## Le projet : l'API de la boutique

```
Navigateur / application  ──HTTP/JSON──▶  API FastAPI  ──SQL (paramètres ?)──▶  SQLite
                                           (conteneur Docker)                   (volume)
```

L'API permet de consulter les clients et leurs commandes, et d'ajouter des clients. Elle :

- **valide les données à l'entrée** : types vérifiés par FastAPI et Pydantic, contraintes `NOT NULL`, `UNIQUE`, `CHECK` et clés étrangères dans la base (tables `STRICT`) ;
- **se protège contre l'injection SQL** : toutes les requêtes utilisent des paramètres `?`, jamais de f-strings ;
- **renvoie des codes HTTP précis** : 200, 201, 404, 409, 422 ;
- **se documente toute seule** : la page `/docs` liste les points d'accès et permet de les tester.

### Points d'accès

| Méthode | Adresse | Rôle | Codes |
| --- | --- | --- | --- |
| `GET` | `/` | Message d'accueil | 200 |
| `GET` | `/clients` | Liste des clients (id, nom, ville), triés par nom | 200 |
| `GET` | `/clients/{client_id}` | Un client | 200, 404, 422 |
| `GET` | `/clients/{client_id}/commandes` | Les commandes d'un client (liste vide s'il n'en a aucune) | 200, 404, 422 |
| `POST` | `/clients` | Créer un client : `{"nom": ..., "email": ..., "ville": ...}` | 201, 409 (e-mail déjà utilisé), 422 |

Les e-mails ne sont jamais renvoyés par l'API : elle n'expose que les données dont une application a besoin.

### Lancer l'API avec Docker (recommandé)

Prérequis : [Docker Desktop](https://www.docker.com/products/docker-desktop/) lancé.

```powershell
# 1. Créer la base de départ (une seule fois)
py init_db.py

# 2. Construire l'image
docker build -t api-boutique .

# 3. Lancer un conteneur, avec la base montée en volume pour conserver les données
docker run --rm -p 8000:8000 -v "${PWD}/boutique.db:/app/boutique.db" api-boutique
```

Puis ouvrir **http://127.0.0.1:8000/docs**.

> Sans l'option `-v`, le conteneur travaille sur une copie de la base enfermée dans l'image : les clients ajoutés disparaissent au redémarrage.

### Lancer l'API sans Docker

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python init_db.py
fastapi dev main.py
```

### Exemple de requête

```bash
curl -X POST http://127.0.0.1:8000/clients \
  -H "Content-Type: application/json" \
  -d '{"nom": "Garcia", "email": "garcia@mail.fr", "ville": "Nice"}'
```

Réponse (201) :

```json
{"id": 6, "nom": "Garcia", "ville": "Nice"}
```

## Les exercices

| Leçon | Thème |
| --- | --- |
| 1 à 2 | Algorithmique, listes et dictionnaires |
| 3 | Lecture et écriture de fichiers JSON et CSV (`exo_7.py`, `exo9.py`) |
| 4 | Gestion des erreurs avec `try / except` (`exo_10.py`) |
| 5 à 7 | Git et GitHub : commits, branches, fusions, conflits |
| 8 à 10 | SQL : requêtes, agrégations, jointures (SQLiteStudio) |
| 11 | Python + SQLite, paramètres et injection SQL (`exo_sql.py`, `exo_28.py`, `exo_29.py`) |
| 12 | API REST avec FastAPI (`main.py`) |
| 13 | Docker (`Dockerfile`, `.dockerignore`, `requirements.txt`) |

## Structure

```
.
├── main.py            # l'API FastAPI
├── schema.sql         # tables et données de départ
├── init_db.py         # crée boutique.db à partir de schema.sql
├── requirements.txt   # bibliothèques et versions figées
├── Dockerfile         # recette de l'image
├── .dockerignore      # fichiers exclus de l'image
└── exo_*.py           # exercices des leçons 3 à 11
```

`boutique.db`, `.venv/` et les rapports générés (`rapport*.csv`) ne sont pas versionnés : la base se recrée avec `init_db.py`.
