# Détail des scénarios Make — MSN

À monter dans Make une fois l'équipe "MSN" créée (en attente de déblocage du plan Make). Chaque scénario est décrit avec son déclencheur, ses étapes, les connexions nécessaires et les champs à mapper, pour pouvoir le construire rapidement dans l'interface Make ou que Pascal le crée via l'API dès que l'accès est disponible.

---

## Scénario 1 — Alerte location matériel

**Déclencheur :** Google Sheets — Watch Rows (nouvelle ligne ou ligne modifiée dans l'onglet "Planning chantiers")

**Étapes :**
1. **Google Sheets** : Watch Rows sur la feuille "Planning chantiers"
2. **Router** : si colonne "Location" = "Budget alloué interne"
3. **Tools** : Set variable — date de rappel = date du chantier - X jours (X à définir avec Pascal, ex. 7 jours)
4. **Sleep/Scheduler** ou **Make Calendar trigger** : déclenche à la date de rappel calculée
5. **Gmail** : Send an Email — à Pascal, objet "Rappel location matériel — [Nom chantier]", corps avec date du chantier et détails

**Connexions nécessaires :** Google Sheets, Gmail
**Champs à mapper :** Nom chantier, Date chantier, Type de location, Email destinataire (Pascal)
**Fréquence :** déclenché par changement de ligne + vérification quotidienne des rappels à envoyer (scénario planifié 1x/jour)

---

## Scénario 2 — Tri des mails par IA + alimentation du récap

**Déclencheur :** Gmail — Watch Emails (nouveau mail dans la boîte de réception)

**Étapes :**
1. **Gmail** : Watch Emails
2. **Anthropic Claude (ou OpenAI)** : Create a Completion — prompt qui demande de classifier le mail (type : nouveau dossier / relance client / facture / urgent / autre) et d'extraire un résumé en 1 ligne
3. **Google Sheets** : Add a Row — dans un onglet "Mails du jour" (colonnes : date, expéditeur, type, résumé, lien mail)

**Connexions nécessaires :** Gmail, module IA (Claude ou OpenAI), Google Sheets
**Champs à mapper :** Expéditeur, Objet, Corps du mail (en entrée du prompt IA), Type et Résumé (en sortie)
**Prompt IA suggéré :** "Tu es un assistant pour un prestataire BTP. Analyse ce mail et réponds en JSON avec : type (nouveau_dossier / relance_client / facture / urgent / autre), resume (1 phrase claire de ce qui est important et l'action à prendre si besoin)."

---

## Scénario 3 — Dossier chantier filtré + impression automatique

**Déclencheur :** Google Sheets — Watch Rows (colonne "Statut" passe à "Validé" dans l'onglet "Planning chantiers")

**Étapes :**
1. **Google Sheets** : Watch Rows sur "Planning chantiers", filtre Statut = "Validé"
2. **Google Docs** : Create a Document from Template — modèle "Dossier terrain" (plans + consignes, sans colonnes budget), avec les variables du chantier injectées
3. **Google Docs** : Export to PDF
4. **Gmail** : Send an Email — au chef d'équipe concerné, avec le PDF en pièce jointe
5. **Gmail** : Send an Email — à l'adresse email de l'imprimante du bureau (ex. printername@hpconnected.com selon le modèle), avec le même PDF en pièce jointe, objet et corps vides ou minimalistes (certaines imprimantes sont strictes sur le format attendu)

**Connexions nécessaires :** Google Sheets, Google Docs, Gmail
**Pré-requis à valider avant montage :** modèle de dossier terrain créé dans Google Docs, adresse email de l'imprimante récupérée (à activer dans les paramètres de l'imprimante ou son application constructeur)
**Champs à mapper :** Nom chantier, Plans (lien ou fichier), Consignes, Email chef d'équipe assigné

---

## Scénario 4 — Récap quotidien par email

**Déclencheur :** Scheduler — tous les jours à une heure fixe (ex. 7h00)

**Étapes :**
1. **Google Sheets** : Search Rows — récupérer les lignes du jour dans "Mails du jour" (du scénario 2)
2. **Google Calendar** : Search Events — événements du jour
3. **Tools** : Aggregator/Text formatter — composer le corps de l'email avec la liste des mails importants + planning du jour
4. **Gmail** : Send an Email — à Pascal, objet "Ton récap du [date]"

**Connexions nécessaires :** Google Sheets, Google Calendar, Gmail
**Évolution V2 :** remplacer ou dupliquer l'étape 4 par un envoi WhatsApp Business une fois l'API validée chez Meta

---

## Scénario 5 — Process standardisé de fin de chantier

**Déclencheur :** Google Forms — New Response (formulaire "Fin de chantier" rempli par le chef d'équipe)

**Étapes :**
1. **Google Forms** : Watch Responses sur le formulaire "Fin de chantier" (champs : nom chantier, vidéo upload, photo bon de réception signé)
2. **Google Drive** : récupération automatique des fichiers uploadés (Forms les stocke dans un Drive dédié)
3. **Gmail** : Send an Email — à Pascal, objet "Chantier terminé — [Nom chantier], facture à préparer", avec lien vers la vidéo et le bon de réception
4. **Google Sheets** : Update a Row — passer le statut du chantier correspondant à "Terminé — facture à faire" dans "Planning chantiers"

**Connexions nécessaires :** Google Forms, Google Drive, Gmail, Google Sheets
**Pré-requis à valider avant montage :** création du Google Form, formation rapide des chefs d'équipe à le remplir systématiquement (facteur humain, pas technique)

---

## Scénario 6 — Suivi factures et relances impayés

**Pré-requis bloquant à vérifier avant de monter ce scénario :** capacités d'export/API d'Abby selon l'offre souscrite (contacter le support Abby)

**Si Abby propose une API/export exploitable :**
1. **Abby** (ou HTTP module si pas de connecteur natif Make) : récupérer la liste des factures et leur statut
2. **Router** : si échéance dépassée et statut "Non payée"
3. **Gmail** : Send an Email — relance pré-rédigée au client concerné
4. **Google Sheets** : Add/Update a Row — log de la relance envoyée (pour ne pas relancer 2x le même jour)

**Si Abby n'a pas d'export/API exploitable (solution de repli) :**
1. **Google Sheets** : tenir un onglet "Suivi factures" rempli manuellement en parallèle d'Abby (date facture, échéance, statut)
2. **Scheduler** : vérification quotidienne des échéances dépassées dans ce Sheet
3. **Gmail** : Send an Email — relance pré-rédigée
4. Même log qu'au-dessus pour éviter les doublons

**Connexions nécessaires :** Abby (si possible), Google Sheets, Gmail

---

## Ordre de montage recommandé

1. Scénario 1 (le plus simple, répond au point critique identifié par Pascal)
2. Scénario 2 (base pour le scénario 4)
3. Scénario 4 (dépend du 2)
4. Scénario 3 (dépend d'un modèle Google Docs et de l'adresse email imprimante)
5. Scénario 5 (dépend de la création du Google Form)
6. Scénario 6 (dépend de la vérification Abby, à faire en premier pour ce scénario spécifiquement)

## Pré-requis transverses avant de commencer le montage

- Équipe "MSN" créée et active sur Make
- Migration du planning Excel vers Google Sheets effectuée, avec les colonnes : Nom chantier, Date, Statut, Location, Budget, Chef d'équipe assigné, Email chef d'équipe
- Connexions Gmail, Google Sheets, Google Calendar, Google Docs, Google Forms, Google Drive autorisées dans Make
- Vérification du modèle d'imprimante et récupération de son adresse email
- Vérification des capacités Abby (export/API)
