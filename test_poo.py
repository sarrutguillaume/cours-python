import pytest

from poo import Client, Commande, ClientPro


def test_total_client():
    dupont = Client("Dupont", "Nice")
    dupont.ajouter_commande("2026-11-02", 45.0)
    dupont.ajouter_commande("2026-11-12", 30.0)
    assert dupont.total() == 75.0

def test_panier_moyen_client():
    dupont = Client("Dupont", "Nice")
    dupont.ajouter_commande("2026-11-02", 45.0)
    dupont.ajouter_commande("2026-11-12", 30.0)
    assert dupont.panier_moyen() == 37.5

def test_montant_negatif_refuse():
    with pytest.raises(ValueError):
        Commande("2026-12-01", -500)

def test_client_0_commandes():
    durand = Client("Durand", "Antibes")
    assert durand.panier_moyen() is None


def test_clientspro():
    amazon = ClientPro("Amazon", "Paris", "12151566248627" )
    amazon.ajouter_commande("2026-11-02", 200.0)
    amazon.ajouter_commande("2026-11-02", 100.0)
    assert amazon.total() == 270 #remise pour les pros


def test_client_ordinaire():
    martin = Client("Martin", "Antibes")
    martin.ajouter_commande("2026-03-21", 120.0)
    assert martin.total() == 120.0 #Pas de remise pour les clients ordianires


def test_affichage_client_sans_commande():
    durand = Client("Durand", "Antibes")
    assert str(durand) == "Durand (Antibes) : aucune commande"
    

def test_commande_montant_str():
    dupont = Client("Dupont", "Nice")
    with pytest.raises(TypeError):
        dupont.ajouter_commande("2026-11-02", "abc")

def test_ajout_commande_propriete():
    dupont = Client("Dupont", "Nice")
    dupont.ajouter_commande("2026-11-02", 45.0)
    dupont.ajouter_commande("2026-11-12", 30.0)
    with pytest.raises(AttributeError):
        dupont.commandes.append(["2026-12-01", 500])