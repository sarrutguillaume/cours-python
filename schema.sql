-- Schéma et données de départ de la base boutique.db
-- Usage : python init_db.py

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS clients (
    id    INTEGER PRIMARY KEY,
    nom   TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    ville TEXT NOT NULL
) STRICT;

CREATE TABLE IF NOT EXISTS commandes (
    id            INTEGER PRIMARY KEY,
    client_id     INTEGER NOT NULL REFERENCES clients(id),
    montant       REAL    NOT NULL CHECK (montant >= 0),
    date_commande TEXT    NOT NULL
) STRICT;

INSERT INTO clients (nom, email, ville) VALUES
    ('Dupont',  'dupont@mail.fr',  'Nice'),
    ('Martin',  'martin@mail.fr',  'Antibes'),
    ('Leroy',   'leroy@mail.fr',   'Nice'),
    ('Bernard', 'bernard@mail.fr', 'Cannes'),
    ('Durand',  'durand@mail.fr',  'Nice');

INSERT INTO commandes (client_id, montant, date_commande) VALUES
    (1, 45.0,  '2026-11-02'),
    (2, 120.5, '2026-11-05'),
    (1, 30.0,  '2026-11-12'),
    (3, 15.9,  '2026-11-15'),
    (2, 30.0,  '2026-11-20'),
    (4, 89.0,  '2026-11-25');
