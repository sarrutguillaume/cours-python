REMISE_PRO = 0.10

class Client:
    def __init__(self, nom, ville):
        self.nom = nom
        self.ville = ville
        self._commandes = []

    def ajouter_commande(self, date, montant):
        if isinstance(montant, bool) or not isinstance(montant, (int, float)):
            raise TypeError(f"Le montant doit être un nombre : {montant!r}")
        if montant < 0 :
            raise ValueError(f"Montant négatif refusé : {montant}")
        commande = Commande(date, montant)
        self._commandes.append(commande)
    def total(self):
        return sum(commande.montant for commande in self._commandes)
    def nb_commandes(self):
        return len(self._commandes)
    def panier_moyen(self):
        if self.nb_commandes() == 0:
            return None
        return round(self.total() / self.nb_commandes(), 2)
    def __str__(self):
        debut = f"{self.nom} ({self.ville})"
        if self.nb_commandes() == 0:
            return f"{debut} : aucune commande"
        mot = "commande" if self.nb_commandes() == 1 else "commandes"
        return f"{debut} : {self.nb_commandes()} {mot}, total {self.total()} €"
    @property
    def commandes(self):
        return tuple(self._commandes) 
class ClientPro(Client):                      # ClientPro hérite de Client
    def __init__(self, nom, ville, siret):
        super().__init__(nom, ville)          # on laisse Client installer nom, ville, commandes
        self.siret = siret                    # puis on ajoute ce qui est propre au pro
    def total(self):
        return round(super().total() * (1 - REMISE_PRO), 2)
    
class Commande:
    def __init__(self, dates, montant):
        if isinstance(montant, bool) or not isinstance(montant,(int,float)) : 
            raise TypeError(f"Erreur de saisie : {montant!r}")
        if montant < 0 :
            raise ValueError(f"Montant négatif refusé : {montant}")
        self.dates = dates 
        self.montant = montant
    def __str__(self):
        return f"{self.dates} : {self.montant} €" 
       
if __name__ == "__main__":
    
    dupont = Client("Dupont", "Nice")
    martin = Client("Martin", "Antibes")
    durand = Client("Durand", "Nice")
    amazon = ClientPro("Amazon", "Paris", "12151566248627" )
    # dupont.ajouter_commande(45.0)
    # dupont.ajouter_commande("abc")
    # martin.ajouter_commande(120.5)
    amazon.ajouter_commande("2026-11-02", 200)
    amazon.ajouter_commande("2026-11-12", 1000)
    
    #----------TESTS---------------------
    # print(dupont.nom, dupont.total())     # Dupont 75.0
    # print(martin.nom, martin.total())     # Martin 120.5
    # print(dupont.panier_moyen(), dupont.nb_commandes())
    # print(durand.panier_moyen())
    # print(amazon.panier_moyen())
    # print(amazon)
    # try:
    #     dupont.ajouter_commande(-50)
    #     print("ERREUR : le montant négatif a été accepté")
    # except ValueError as erreur:
    #     print("Refus attendu :", erreur)

    # print(dupont)       # toujours 2 commandes, total 75.0 €
    dupont.ajouter_commande("2026-11-02", 45.0)
    dupont.ajouter_commande("2026-11-12", 30.0)
    print(dupont)                    # Dupont (Nice) : 2 commandes, total 75.0 €
    for commande in dupont.commandes:
        print(commande)              # 2026-11-02 : 45.0 €  puis  2026-11-12 : 30.0 €
    try:
        dupont.ajouter_commande("2026-12-01", -500)
    except (AttributeError, ValueError) as erreur:
        print("Refus attendu :", erreur)