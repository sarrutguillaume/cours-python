import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000";

function LigneClient({ client }) {
  let classe = "";
  if (client.total > 100) {
    classe = "montant-eleve";
  }
  if (client.total === 0) {
    classe = "aucun-achat";
  }
  return (
    <tr>
      <td>{client.nom}</td>
      <td className={classe}>{client.total} €</td>
      <td>{client.ville}</td>
    </tr>
  );
}
function Resume({ clients }) {
  let total = 0;
  for (const client of clients) {
    total += client.total;
  }
  return (
    <p>
      {clients.length} clients, {total} € de chiffre d'affaires
    </p>
  );
}
function App() {
  const [clients, setClients] = useState([]);
  const [erreur, setErreur] = useState(null);
  const [recherche, setRecherche] = useState("");

  async function chargerClients() {
    try {
      const reponse = await fetch(`${API}/clients`);
      if (!reponse.ok) {
        throw new Error(`Erreur ${reponse.status}`);
      }
      setClients(await reponse.json());
      setErreur(null);
    } catch (e) {
      setErreur("Impossible de charger les clients");
    }
  }

  useEffect(() => {
    chargerClients();
  }, []);
  const clientsAffiches = clients.filter((client) =>
  client.nom.toLowerCase().includes(recherche.toLowerCase())
  );


  return (
    <main>
      <h1>Ma boutique</h1>
      {erreur && <p>{erreur}</p>}
      <Resume clients={clientsAffiches} />
      <input
        value={recherche}
        onChange={(e) => setRecherche(e.target.value)}
        placeholder="Rechercher un client"
      />
      <table>
        <thead>
          <tr><th>Nom</th><th>Total</th><th>Ville</th></tr>
        </thead>
        <tbody>
          {clientsAffiches.map((client) => (
            <LigneClient key={client.id} client={client} />
          ))}        
        </tbody>
      </table>
      <button onClick={chargerClients}>Actualiser</button>
    </main>
  );
}

export default App;