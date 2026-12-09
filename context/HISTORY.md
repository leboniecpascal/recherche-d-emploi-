# HISTORY.md

Journal des sessions. Mis à jour automatiquement par Claude via `/update`.

---

## 2026-11-29 au 2026-12-09

### Première mission facturée, candidature Hubcycle, portfolio Malt
- **Première mission réelle pour PL AUTOMATISATION**, sur l'activité bricolage et hors Malt : 3 jours de sous-traitance pour MSM (26, 27 et 30/11, chantiers Fermaud et Alstom), 450 € HT. Facture 2026-001 en brouillon, coordonnées du client et IBAN à compléter
- Modèle de contrat de sous-traitance créé pour les petits travaux (travaux réglementés et de structure exclus). Point de vigilance : rester sur de l'aide ou de l'assistance sur les chantiers, pas sur de la réalisation de structure
- Candidature spontanée **Hubcycle** (Avignon) rédigée le 02/12 et envoyée, angle terrain + automatisation (agroalimentaire, déchets, no-code)
- **Profil Malt publié et partagé**, avec un schéma "Jarvis" créé pour le portfolio (08/12)
- Rappels : ACRE à demander avant le 02/01/2027, retraits Binance avant le 31/12
- **Debrief terrain MSM (09/12)**, en repartant de zéro sans le plan de juin. MSM monte en sous-traitance pour Provost (plusieurs commerciaux), reçoit les dossiers par mail (plans, jours, budget qui fixe la taille de l'équipe), les met dans son agenda, échange avec ses équipes sur WhatsApp. Idées retenues : fiche résumé automatique par chantier (budget, location, trajet et frais de déplacement) et mail de demande de location au loueur habituel (chariot élévateur, nacelle, livrés sur chantier), validé d'un clic par MSM en V1. Piste d'un bot WhatsApp (API officielle, numéro dédié). Page Notion "MSM, debrief et projet d'automatisation", questions à lui poser en attente
- Outil choisi pour MSM : **n8n**, Pascal se forme dessus, Make en plan B
- **Le client s'appelle MSM, pas MSN** (nom corrigé partout). Coordonnées récupérées sur la facture d'un autre sous-traitant. Tarif journalier passé de 150 à **160 €**, facture 2026-001 refaite à 480 € HT (IBAN à compléter). Journées Notion rattachées au client MSM, chantier dans le champ Lieu. Repère tarifaire : l'autre sous-traitant facture 250 €/jour plus ses frais
- Modèle Notion "Questionnaire debrief client" créé pour les futurs clients, compatible avec /audit

## 2026-11-29

### Micro-entreprise immatriculée, modèle de facture, sortie de Binance
- **Synthèse INPI reçue : micro-entreprise immatriculée au RNE le 18/11/2026.** Nom commercial PL AUTOMATISATION, SIRET 132 511 387 00012, APE 6202A, début d'activité le 03/11/2026. Deux activités : automatisation (principale, libérale) et petit bricolage "homme toutes mains" (secondaire, artisanale)
- **ACRE : date limite calculée au 02/01/2027.** Date de début d'activité renseignée dans `context/rappel-acre.md`, le hook calcule désormais le délai restant à chaque session
- Point soulevé : régime déclaré en Micro BIC alors que l'activité principale est libérale (normalement BNC). À faire vérifier par le SIE ou l'URSSAF
- Le SIRET débloque la finalisation du profil Malt
- Modèle de facture créé à partir d'une facture d'exemple (celle d'un autre auto-entrepreneur, à laquelle il manquait plusieurs mentions obligatoires) : `livrables/administration/factures/modele-facture-pl-automatisation.pdf`. Ajouts : mention EI, échéance, pénalités de retard et indemnité de 40 €, nature de l'opération, SIREN du client. Fonctionnement retenu : Pascal donne le client, la prestation et le montant, Claude génère la facture numérotée
- Binance France ferme les comptes de ses clients français le 31/12/2026 (pas d'agrément MiCA, frais de tenue de compte depuis le 29/11, achats et ventes suspendus, retraits seuls possibles). Destination retenue pour les cryptos : Trust Wallet, dont Pascal a récupéré la phrase secrète. Ledger évoquée pour plus tard si le montant le justifie

## 2026-11-16 au 2026-11-18

### Micro-entreprise déclarée, profil Malt lancé, potager et poker
- **Micro-entreprise déclarée**, en attente de validation et du SIRET. Rappel posé : demander l'ACRE à l'URSSAF dans les 60 jours suivant le début d'activité
- **Compte Malt créé et profil commencé** : titre "Consultant No-Code & Automatisation IA" (le titre prévu dans la to-do dépassait la limite Malt de 50 caractères), 5 compétences clés conseillées (Make, Airtable, Automatisation, No-code, Agent IA). Le reste du profil sera fini à réception du SIRET
- Recherche CAC 40 à Avignon : livrable `livrables/cac40-avignon-recrutement.md` transformé en fiche Notion "CAC 40 à Avignon, qui recrute" avec une base de 14 entreprises et une colonne de suivi. Constat : aucune offre no-code/IA chez ces groupes à Avignon
- Recherche Indeed France entière (n8n, Make, agent IA, consultant no-code) : deux pistes sérieuses, Enerlia (Product Builder, Caen en partie à distance) et ID Group (Growth & Agents IA, télétravail). Tut Tut (Avignon) repéré via un stage automatisation, Pascal a refusé la candidature spontanée proposée
- Nouveau projet **potager** : page Notion "Mon potager débutant, le protocole" (pleine terre en lasagne recommandée plutôt que des bacs, pour le coût), avec schéma de la méthode lasagne
- Nouveau projet **poker** : cours Notion "Poker, de débutant à pro" en 6 niveaux, schémas interactifs (positions, ranges avec quiz, cote du pot), journal de sessions. Séance d'exercices sur la cote du pot : méthode acquise, 5 exercices corrigés ajoutés au niveau 3. Correction faite : outs × 2 dans le cas normal, × 4 seulement à tapis au flop
- Recette du quotidien envoyée dans Notion (escalopes de porc sauce champignons, poêlée de légumes)
- Préférence notée : Pascal veut avancer question par question dans les exercices, sans qu'on donne la réponse à sa place

## 2026-09-23

### Réexamen IPR accepté, le blocage micro-entreprise tombe
- **Réexamen IPR accepté.** C'est le déblocage de la piste freelance : la déclaration de micro-entreprise sur l'INPI n'a plus de raison d'attendre. Droits à l'ARE ouverts
- Création de la page Notion de la to-do Malt à partir de `livrables/malt/profil-malt-todo-notion.md` : "Profil Malt, de zéro à publié", page privée, 23 cases à cocher et les blocs de contenu copiables pour le profil
- Recherche sur le cumul ARE et micro-entreprise. Points retenus : créer la micro n'annule pas les allocations, il faut rester inscrit et déclarer son CA chaque mois ; abattement sur le CA (34 % en BNC libéral, 50 % en BIC services) puis déduction de 70 % du montant retenu sur l'allocation du mois ; les jours non versés sont reportés, donc la date de fin de droits recule et rien n'est perdu en facturant
- **Deux échéances identifiées.** Depuis le 1er avril 2025, le cumul ARE/revenus est plafonné à 60 % du nombre de jours de droits restants **à la date de création**, donc pas de déclaration trop en avance si aucune facturation n'est prévue. Et l'ACRE est passée à 25 % pour les activités créées depuis le 1er juillet 2026, elle n'est plus automatique et doit être demandée à l'URSSAF dans les 60 jours suivant le début d'activité, sinon elle est perdue
- Décision : **ARCE écartée**. Toucher 60 % des droits en capital couperait l'ARE mensuelle, incompatible avec la priorité CDI qui reste le cap
- Mail à la conseillère France Travail rédigé puis simplifié à la demande de Pascal (demander une explication du fonctionnement plutôt que poser une liste de questions techniques), **envoyé le 23/09**, réponse en attente. Livrable : `livrables/mail-conseillere-micro-entreprise-ipr.md`
- Mail et explications intégrés directement dans la page Notion, sous la tâche concernée : encadré récapitulatif du cumul et toggle contenant le mail
- Note de méthode : les connecteurs MCP fonctionnaient cette fois, contrairement aux sessions du 30/07, 19/08 et 21/09

## 2026-09-21

### Lancement concret du profil Malt, découverte du blocage SIRET
- Veille du matin : Malt Tech Trends 2026 (demande n8n x14 en un an, compétences agents IA x60 en France, TJM des intégrateurs d'automatisation entre 700 et 1500 euros, PME de moins de 1000 salariés en moteur de la demande) et seuils réels du TikTok Creator Rewards Program (10 000 abonnés, 100 000 vues sur 30 jours, vidéos de plus d'une minute obligatoires pour être rémunéré)
- Constat important : les 5 commits "skill ... Malt" du 27/08 sont des documents de design dans `docs/superpowers/specs/`, pas des skills. Aucun fichier dans `.claude/skills/`, aucune commande `/mission-brief` ou `/mission-suivi` ne fonctionne. 5 plans écrits, 0 outil opérationnel
- Point de départ clarifié : aucun compte Malt créé, et surtout **micro-entreprise pas encore déclarée**. Sans SIRET, un profil Malt ne peut pas être validé ni rendu visible, quelle que soit sa qualité
- Décision de positionnement tarifaire : TJM affiché à 400 euros/jour, contre 250 à 300 dans le brouillon du 19/08. Raisonnement : un TJM trop bas signale un manque d'expérience aux PME et place sur le segment le plus concurrentiel. Fourchettes forfait revues à la hausse également (scénario Make simple passé de 150-300 à 300-500 euros)
- Correction du positionnement de la bio : suppression de la mention "Product Builder en reconversion", ajout d'un paragraphe de cas d'usage concrets lisibles par un dirigeant de TPE
- Point de vigilance soulevé : vérifier auprès de la conseillère France Travail l'impact d'une création de micro-entreprise sur le réexamen IPR en cours avant de déclarer
- Livrable produit : `livrables/malt/profil-malt-todo-notion.md`, to-do complète en 4 blocs (déclaration INPI, remplissage du profil, contenu prêt à copier-coller, entretien après publication), formatée pour être collée directement dans une page Notion
- Connecteurs MCP toujours déconnectés dans la session (même problème que le 30/07 et le 19/08). Choix de produire le livrable en markdown collable plutôt que de redémarrer et perdre la session

## 2026-08-27 au 2026-09-20

### Rattrapage : pipeline Malt conçu, skills de veille emploi, ouverture d'un second canal de recherche
> Entrée reconstituée à partir des commits et des livrables, les sessions n'avaient pas été tracées.

- Conception du pipeline complet de missions Malt en 5 briques, toutes au stade design uniquement : `mission-brief-malt` (analyse du brief et devis), suivi des missions sur Airtable, `mission-build-malt` (construction de l'automatisation), `relation-client-malt` (relances et points d'avancement), `mission-cloture-malt`. Décision au passage : suivi des missions sur Airtable et non sur Notion
- Création de deux skills de recherche d'emploi, `recherche-emploi-nocode-ia` et `recherche-emploi-cariste`, puis ajout d'un filtre de fraîcheur des offres sur les deux (1 à 2 jours, 3 jours le lundi)
- Ouverture d'un second canal de recherche d'emploi, terrain et tertiaire, en parallèle du canal no-code/IA : candidatures Le Roy Logistique (chef d'équipe), MSA Avignon, Koesio, Dalkia, OMAG Mollégès, approvisionneur Saint-Rémy, technicien surveillance Saint-Rémy, police municipale de Châteaurenard, Terre de Provence (conseiller numérique)
- Suivi administratif intérim et courriers divers (mail à l'agence sur le refus du 2x8, mail à la conseillère d'indemnisation France Travail)
- Production de deux documents d'orientation : `livrables/fiche-metier-ai-automation-builder.md` et `livrables/opportunites-revenus-ia-2026.md`

## 2026-08-19

### Piste complément de revenu freelance no-code, statut micro-entreprise
- Recherche complète sur les moyens légitimes de gagner un complément de revenu depuis la France (sites US comme MyPoints/InboxDollars écartés, inaccessibles hors USA/Canada)
- Décision : miser sur les missions freelance no-code/automatisation via Malt (meilleur rapport temps/argent, s'appuie sur les compétences réelles de Pascal) plutôt que sur les sondages rémunérés (Toluna, YouGov), gardés comme complément d'appoint en attendant les premières missions
- Profil Malt préparé (titre, bio, portfolio basé sur Jarvis, l'audit PME BTP, et les scénarios Make du cabinet MSN/Evolias), avec tarifs indicatifs
- Comparatif des statuts juridiques (micro-entreprise, EURL, SASU, portage salarial) : recommandation micro-entreprise pour démarrer, sans risque financier et compatible avec la recherche de CDI en priorité
- Tous les fichiers sauvegardés en local sur le bureau de Pascal plutôt que dans le projet, suite à un souci récurrent de déconnexion des connecteurs Notion/Google Drive et à sa préférence pour des fichiers `.txt` accessibles directement (pas de `.md` qui s'ouvrent dans VS Code)

## 2026-08-07

### Vague de candidatures, skill /audit, entraînement Make, exploration TikTok foot
- Envoi de plusieurs candidatures (Xefi, Bienfait, Data Lumen, Gojob Product Builder, Keyrus AI Engineer, We Smart Nocode) + CV révisé, toutes en attente de réponse
- Création de la commande/skill /audit : méthodologie interne pour analyser une entreprise et proposer un plan d'automatisation, utilisée pour structurer et simplifier le travail de Pascal (pas un service client)
- Séance d'entraînement Make pour un ami : scénarios MSN (plan, proposition commerciale, détail scénarios) et Evolias (récap mails), sans lien avec une mission cabinet réelle
- Exploration d'une nouvelle idée de chaîne TikTok foot, distincte du projet "Le Combiné" (paris sportifs), livrable d'architecture initial produit

## 2026-07-30 (suite)

### Skill /pari mise à jour + combiné du jour + candidature Xefi
- Mise à jour de `.claude/skills/parieur-expert/SKILL.md` : nouvelle règle non négociable, jamais de victoire sèche sur un favori dans un sport avec match nul possible, toujours double chance (1X/X2), pour se protéger d'un aléa (penalty, carton rouge). Exception gardée pour les sports sans nul (tennis, etc.)
- Lancement de `/pari` avec cette nouvelle règle : combiné du jour construit en double chance (Maccabi Tel Aviv 1X après un aller à 5-0, Corinthians 1X, Cruzeiro X2), cote combinée estimée à ~1,68-1,70. Recherche étendue sur demande de Pascal aux qualifs Europa/Conference League et à la WTA Memphis (confirmation que son pari perso "set gagnant Joint" était pertinent vu la cote très serrée du match Liutova-Joint)
- Rédaction d'une candidature spontanée pour Xefi (réseau d'agences informatiques de proximité pour TPE/PME, agence à Avignon), livrable `livrables/candidature-xefi.md`. Angle choisi : leur recrutement "sans CV" axé personnalité/potentiel (Xefi Academy) plutôt qu'un poste technique réseau classique, en s'appuyant sur l'audit PME BTP et Jarvis comme preuves concrètes
- Tentative d'envoi vers Google Docs bloquée : connecteur Google Drive MCP déconnecté en cours de session ; Pascal a relancé la reconnexion côté claude.ai mais elle n'a pas été prise en compte dans cette session (à revérifier à la prochaine session, potentiellement après redémarrage de VS Code)

## 2026-07-30

### Suivi chaîne TikTok paris sportifs "Le Combiné" / "Parieuse Amateur 87"
- Rappel du design (27/07) et du plan d'implémentation en 6 tâches de la chaîne TikTok paris sportifs : contenu 100% gratuit, jamais de VIP ni de lien affilié (contrainte légale française), basé sur la skill /pari, disclaimer jeu responsable obligatoire, cotes traduites en % de gain, objectif d'au moins un pari à cote ~1,50 par jour, cycle de test de 7 jours avant automatisation payante (Phase 2)
- Pascal a créé le compte TikTok : nom choisi "Parieuse Amateur 87" (différent du nom de travail "Le Combiné" prévu dans le plan), pas encore de première publication
- Reste à faire côté plan : vérifier la bio (disclaimer, pas de mention VIP/lien, compte public), créer `livrables/tiktok/le-combine/regles-editoriales.md` (Task 1), scénario Make de veille quotidienne des cotes (Task 3), produire et publier la première vidéo test (Task 4)
- Mise à jour de CONTEXT.md (tableau des projets actifs) pour refléter le nom du compte et l'avancement

## 2026-07-10

### Recap emploi multi-plateformes et clarification de la feuille de route
- Récap des candidatures en cours : Prozon (refusé le 25/06), Data Lumen (en attente depuis le 24/06), Nexti (en attente depuis le 12/06, après échec d'envoi à PTX Infocom)
- Recherche élargie d'offres CDI en IA/no-code/automatisation (Indeed peu fiable sur cet environnement, recherche faite via HelloWork, Welcome to the Jungle, APEC) : meilleure piste trouvée à Aix-en-Provence (Senior Product Builder, Make/Airtable/Retool)
- Clarification de la stratégie long terme avec Pascal : priorité n°1 = décrocher un CDI en IA/no-code/automatisation proche de chez lui ; une fois en poste, investissement immobilier en achat-revente en parallèle ; en même temps, lancement d'une chaîne TikTok automatisée (niche à trouver) et mise en place d'une analyse quotidienne de paris sportifs (skill /pari)
- Mise à jour de CONTEXT.md (objectifs court/long terme et tableau des projets actifs) pour refléter cette feuille de route

## 2026-05-26

**Session d'initialisation**
- Création du workspace Jarvis
- Création de CONTEXT.md et HISTORY.md
- Lancement de la commande /prime pour la première fois
- Workspace opérationnel, prêt pour les sessions suivantes

