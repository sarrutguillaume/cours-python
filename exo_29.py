import sqlite3
from pathlib import Path

CHEMIN_BASE = Path(__file__).parent / "boutique.db"




# def commandes_client(connexion, nom):
#     """Renvoie la liste des commandes d'un client : [{'date_commande': ..., 'montant': ...}, ...]"""
#     curseur = connexion.execute(REQUETE_COMMANDES, 
#     (nom,),)  # le nom, dans un tuple d'un élément
    
    
#     return [dict(ligne) for ligne in curseur]                      # chaque ligne transformée en dictionnaire

def commandes_client_vulnerable(connexion, nom):
    REQUETE_COMMANDES = f"""SELECT co.date_commande, co.montant
    FROM commandes AS co
    JOIN clients AS cl ON co.client_id = cl.id       -- 
    WHERE cl.nom ='{nom}'                     -- 
    ORDER BY co.date_commande;                           -- ta requête de l'étape 1, avec un ? à la place de 'Dupont'
    """
    print("requête envoyée : ", REQUETE_COMMANDES)
    curseur = connexion.execute(REQUETE_COMMANDES, ())  # le nom, dans un tuple d'un élément
    
    
    return [dict(ligne) for ligne in curseur]    






# --- Tests ---
connexion = sqlite3.connect(CHEMIN_BASE)
connexion.row_factory = sqlite3.Row


connexion.close()