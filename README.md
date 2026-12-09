# Boutique fullstack : de la base de données à l'interface React

Projet réalisé en préparation de ma formation à l'IPSSI Nice (Bachelor 3 Développement d'applications & fullstack, rentrée décembre 2026). Il part d'exercices d'algorithmique en Python et aboutit à une **application fullstack complète** : une base de données, une **API REST** qui la protège et analyse les clients avec un **modèle de langage**, une **interface web** en JavaScript puis en **React**, des **tests automatisés**, et un déploiement dans un conteneur **Docker**.

**Stack :** Python 3.14 · SQLite · FastAPI · Pydantic · API Claude (Anthropic) · HTML · CSS · JavaScript · React (Vite) · pytest · Docker · Git

## Architecture

```
Interface React (Vite, port 5173) ─┐
Page web /app (HTML, CSS, JS) ─────┼──HTTP/JSON (fetch)──▶  API FastAPI  ──SQL (paramètres ?)──▶  SQLite
Documentation /docs ───────────────┘                         (port 8000)                           (volume Docker)
                                                                  │
                                                                  └──HTTPS──▶  API Claude (si une clé est fournie)
```

| Couche | Fichiers | Rôle |
| --- | --- | --- |
| Données | `schema.sql`, `init_db.py` | Tables `STRICT` clients et commandes, contraintes `NOT NULL`, `UNIQUE`, `CHECK`, clés étrangères |
| Logique métier | `poo.py`, `analyse.py` | Classes `Client`, `ClientPro`, `Commande` ; analyse des clients par Claude ou en mode démo |
| API | `main.py` | Points d'accès REST, validation, codes HTTP, CORS, service de la page web |
| Interfaces | `front/`, `boutique-react/` | Tableau des clients en JavaScript, puis en React avec recherche et résumé |
| Qualité | `test_poo.py`, `test_api.py` | 18 tests automatisés, dont la création de clients sur une base temporaire |
| Déploiement | `Dockerfile`, `.dockerignore` | L'API et la page web dans un conteneur, la base dans un volume |

## L'API

Elle :

- **valide les données à l'entrée** : types vérifiés par FastAPI et Pydantic, contraintes dans la base ;
- **se protège contre l'injection SQL** : toutes les requêtes utilisent des paramètres `?`, jamais de f-strings ;
- **renvoie des codes HTTP précis** : 200, 201, 404, 409, 422 ;
- **n'autorise que des origines précises** (CORS) : l'interface React de développement, jamais `*` ;
- **n'expose pas les e-mails** : elle ne renvoie que les données dont une application a besoin ;
- **analyse chaque client** : avec une clé d'API, l'analyse est rédigée par Claude ; sans clé, ou si le service est indisponible, l'API se replie sur une **analyse de démonstration** calculée en Python. Le projet se lance donc sans compte ni frais.

| Méthode | Adresse | Rôle | Codes |
| --- | --- | --- | --- |
| `GET` | `/clients` | Liste des clients (id, nom, ville, total des achats), triée par nom | 200 |
| `GET` | `/clients/{client_id}` | Un client | 200, 404, 422 |
| `GET` | `/clients/{client_id}/commandes` | Les commandes d'un client (liste vide s'il n'en a aucune) | 200, 404, 422 |
| `GET` | `/clients/{client_id}/analyse` | Analyse du client ; le champ `mode` vaut `demo`, `claude` ou `demo (API indisponible)` | 200, 404, 422 |
| `POST` | `/clients` | Créer un client : `{"nom": ..., "email": ..., "ville": ...}` | 201, 409 (e-mail déjà utilisé), 422 |
| `GET` | `/app/` | La page web en HTML, CSS et JavaScript | 200 |
| `GET` | `/docs` | La documentation interactive de l'API | 200 |

Exemple, sans clé d'API :

```json
GET /clients/1/analyse
{"mode": "demo", "analyse": "2 commandes, total 75.0 €, panier moyen de 37.5 €. Suggérer la livraison gratuite dès 50 €."}
```

## Lancer le projet

### Avec Docker (API et page web)

Prérequis : [Docker Desktop](https://www.docker.com/products/docker-desktop/) lancé.

```powershell
py init_db.py                                   # créer la base de départ (une seule fois)
docker build -t api-boutique .
docker run --rm -p 8000:8000 -v "${PWD}/boutique.db:/app/boutique.db" api-boutique
```

Puis ouvrir **http://127.0.0.1:8000/app/** (la page web) ou **http://127.0.0.1:8000/docs** (l'API).

Pour activer l'analyse par Claude : créer un fichier `.env` contenant `ANTHROPIC_API_KEY=...` (jamais versionné, exclu de l'image), et ajouter `--env-file .env` à la commande `docker run`.

> Sans l'option `-v`, le conteneur travaille sur une copie de la base enfermée dans l'image : les clients ajoutés disparaissent au redémarrage.

### Sans Docker, avec les tests

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt   # bibliothèques de l'API + pytest
python init_db.py
python -m pytest                                # 18 tests
fastapi dev main.py
```

### L'interface React

Prérequis : [Node.js](https://nodejs.org/) (version LTS). L'API doit tourner en parallèle, dans un autre terminal.

```powershell
cd boutique-react
npm install
npm run dev
```

Puis ouvrir **http://localhost:5173**. L'interface affiche les clients de l'API, un résumé (nombre de clients et chiffre d'affaires) et une recherche par nom qui filtre la liste pendant la frappe.

## Les tests

| Fichier | Ce qui est vérifié |
| --- | --- |
| `test_poo.py` | Totaux, paniers moyens, remise des clients professionnels, affichage, refus des montants invalides, lecture seule des commandes |
| `test_api.py` | Codes et contenus des réponses (200, 404, 422), liste vide, mode démo, création d'un client (201) et doublon (409) |

Les tests qui créent des clients travaillent sur une **base temporaire** recréée à partir de `schema.sql` (fixture `pytest` avec `tmp_path` et `monkeypatch`) : ils donnent le même résultat à chaque lancement, et la vraie base n'est jamais modifiée.

## Le parcours

| Leçons | Thème | Fichiers |
| --- | --- | --- |
| 1 à 4 | Algorithmique, listes et dictionnaires, fichiers JSON et CSV, gestion des erreurs | `fichier_de_cours.py`, `exo_7.py`, `exo9.py`, `exo_10.py` |
| 5 à 7 | Git et GitHub : commits, branches, fusions, conflits | |
| 8 à 11 | SQL (requêtes, agrégations, jointures), Python + SQLite, injection SQL | `exo_sql.py`, `exo_27.py`, `exo_28.py`, `exo_29.py` |
| 12 à 14 | API REST avec FastAPI, Docker, intégration d'un modèle de langage | `main.py`, `Dockerfile`, `analyse.py` |
| 15 à 16 | Programmation orientée objet, tests automatisés | `poo.py`, `test_poo.py`, `test_api.py` |
| 17 à 20 | HTML, CSS, JavaScript, `fetch`, CORS | `front/` |
| 21 | React : composants, état, recherche | `boutique-react/` |

## Structure

```
.
├── main.py              # l'API FastAPI (et le service de la page web)
├── analyse.py           # analyse des clients : Claude ou mode démo
├── poo.py               # classes Client, ClientPro, Commande
├── schema.sql           # tables et données de départ
├── init_db.py           # crée boutique.db à partir de schema.sql
├── test_poo.py          # tests des classes
├── test_api.py          # tests de l'API
├── requirements.txt     # bibliothèques de l'API, versions figées
├── requirements-dev.txt # + outils de développement (pytest)
├── Dockerfile           # recette de l'image
├── .dockerignore        # fichiers exclus de l'image
├── front/               # page web : index.html, style.css, script.js
├── boutique-react/      # interface React (Vite)
└── exo_*.py             # exercices des leçons 3 à 11
```

Ne sont pas versionnés : `boutique.db` (recréée par `init_db.py`), `.env` (la clé d'API), `.venv/`, `node_modules/` et les rapports générés (`rapport*.csv`).
