import os
from anthropic import Anthropic, APIError

MODELE = "claude-haiku-5-5"

def analyser_commandes(commandes):
    """Renvoie {"mode": ..., "analyse": ...} : avec Claude si une clé existe, sinon une analyse simulée."""
    if os.getenv("ANTHROPIC_API_KEY"):
        return analyse_claude(commandes)
    return analyse_demo(commandes)


def analyse_demo(commandes):
    """Analyse simple d'un client, calculée sans IA."""
    nb_commandes = len(commandes)
    if nb_commandes == 0:  # liste vide : on s'arrête, ce qui évite aussi la division par zéro
        return {"mode": "demo", "analyse": "Aucune commande pour ce client."}

    total = sum(commande["montant"] for commande in commandes)
    panier_moyen = round(total / nb_commandes, 2)
    mot_commande = "commande" if nb_commandes == 1 else "commandes"

    phrases = [f"{nb_commandes} {mot_commande}, total {total} €, panier moyen de {panier_moyen} €"]
    if panier_moyen < 50:
        phrases.append("Suggérer la livraison gratuite dès 50 €")
    if nb_commandes > 3:
        phrases.append("Client fidèle à remercier")

    return {"mode": "demo", "analyse": ". ".join(phrases) + "."}


def analyse_claude(commandes):
    """Analyse d'un client par Claude. En cas d'échec de l'API, repli sur l'analyse de démo."""
    if not commandes:
        return {"mode": "claude", "analyse": "Aucune commande pour ce client."}

    lignes = "\n".join(f"- {c['date_commande']} : {c['montant']} €" for c in commandes)
    prompt = (
        "Tu es analyste pour une petite boutique en ligne.\n"
        "Voici les commandes d'un client (date : montant) :\n"
        f"{lignes}\n\n"
        "En deux phrases maximum, en français : décris son comportement d'achat, "
        "puis propose une action commerciale concrète. N'invente aucune donnée."
    )

    try:
        client = Anthropic()
        message = client.messages.create(
            model=MODELE,
            max_tokens=200,
            messages=[{"role": "user", "content": prompt}],
        )
    except APIError:
        resultat = analyse_demo(commandes)
        resultat["mode"] = "demo (API indisponible)"
        return resultat

    return {"mode": "claude", "analyse": message.content[0].text}

if __name__ == "__main__":
    def commande(montant):
        return {"id": 1, "date_commande": "2026-11-30", "montant": montant}

    