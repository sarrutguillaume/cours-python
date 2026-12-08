const bouton = document.getElementById("bouton-actualiser");
const titre = document.querySelector("h2");
const clients = [
    { nom: "Dupont", ville: "Nice", total: 75.0 },
    { nom: "Martin", ville: "Antibes", total: 150.5 },
    { nom: "Durand", ville: "Nice", total: 0 },
];

const corps = document.getElementById("corps-tableau");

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

afficherClients(clients);
let compteur = 0;
bouton.addEventListener("click", function () {
    clients.push({nom: "Durand", ville: "Nice", total: 0});
    afficherClients(clients);
    const maintenant = new Date().toLocaleTimeString("fr-FR");
    titre.textContent = `Clients (mis à jour à ${maintenant})`;
    compteur += 1;
    bouton.textContent = `Actualiser (${compteur})`;
    if (compteur === 1) {
        console.log(`Compteur : 1 clic`);
    } else {
        console.log(`Compteur : ${compteur} clics`);
    }
    
});

