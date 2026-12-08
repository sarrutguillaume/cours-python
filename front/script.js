const bouton = document.getElementById("bouton-actualiser");
const titre = document.querySelector("h2");
const corps = document.getElementById("corps-tableau");
const API = "http://127.0.0.1:8000";
async function chargerClients() {
    try {
        const reponse = await fetch(`${API}/clients`);
        if (!reponse.ok) {
            throw new Error(`Erreur ${reponse.status}`);
        }
        const clients = await reponse.json();
        afficherClients(clients);
        const maintenant = new Date().toLocaleTimeString("fr-FR");
        

    } catch (erreur) {
        titre.textContent = "Impossible de charger les clients";
        console.error(erreur);
    }
}


function afficherClients(liste) {
    corps.innerHTML = "";                        // vider le tableau
    for (const client of liste) {
        let classe ="";
        if (client.total > 100){
            classe = "montant-eleve";
        }
        if (client.total === 0){
            classe = "aucun-achat";
        }
        const ligne = document.createElement("tr");
        ligne.innerHTML = `
            <td>${client.nom}</td>
            <td class="${classe}">${client.total} €</td>
            <td>${client.ville}</td>
        `;
        corps.appendChild(ligne);                // ajouter la ligne au tableau
    
    }
}


chargerClients();
let compteur = 0;
bouton.addEventListener("click", function () {
    chargerClients(); 
    titre.textContent = `Clients (mis à jour à ${maintenant})`;
    compteur += 1;
    bouton.textContent = `Actualiser (${compteur})`;
    if (compteur === 1) {
        console.log(`Compteur : 1 clic`);
    } else {
        console.log(`Compteur : ${compteur} clics`);
    };   
});

