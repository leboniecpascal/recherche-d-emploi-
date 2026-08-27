# Design : Suivi clients/missions Malt sur Airtable (2/5 du pipeline missions Malt)

## Contexte

Deuxième sous-projet du pipeline d'agents IA pour l'activité freelance de Pascal sur Malt (voir [2026-08-27-mission-brief-malt-design.md](2026-08-27-mission-brief-malt-design.md) pour le sous-projet 1 et le découpage complet en 5 briques).

Ce sous-projet pose la **structure de données Airtable** qui sert de colonne vertébrale au pipeline : suivi des missions en cours, et suivi de la relation client dans la durée (satisfaction, relances, opportunités de nouvelles missions). Il prépare aussi le terrain pour le sous-projet 4 (relation client), qui viendra lire/écrire dans cette même base.

## Objectif

Une base Airtable avec deux tables liées, permettant à Pascal de voir en un coup d'œil :
- où en est chaque mission (statut, paiement)
- quels clients sont à relancer, et pourquoi

## Structure

### Table 1 — Clients

| Champ | Type | Notes |
|---|---|---|
| Nom / Société | Texte (titre) | |
| Contact | Texte | email, téléphone |
| Source | Select | Malt / Direct / Recommandation |
| Statut relation | Select | Actif / À relancer / Dormant |
| Satisfaction | Select | Très content / Content / Mitigé / Insatisfait — renseigné après chaque mission livrée |
| Date dernière relance | Date | |
| Date prochaine relance prévue | Date | sert de base à une vue de rappel |
| Veille entreprise | Texte long | actu, croissance, besoins repérés |
| Opportunité identifiée | Texte long | ex : "pourrait bénéficier d'une automatisation devis/facturation" |
| Notes | Texte long | |

### Table 2 — Missions (liée à Clients)

| Champ | Type | Notes |
|---|---|---|
| Titre de la mission | Texte (titre) | |
| Client | Lien | vers Table 1 |
| Statut | Select | Brief reçu → Devis envoyé → Signé → En cours → Livré → Clôturé (+ Perdu) |
| Mode de facturation | Select | Forfait / TJM |
| Prix total | Nombre (euro) | |
| Acompte (40%) | Nombre (euro) | |
| Acompte reçu | Checkbox | |
| Date acompte reçu | Date | |
| Solde (60%) | Nombre (euro) | |
| Solde reçu | Checkbox | |
| Date solde reçu | Date | |
| Date de début | Date | |
| Date de livraison prévue | Date | |
| Date de livraison réelle | Date | |
| Outils utilisés | Multi-select | Make / Airtable / Notion / Claude-IA / Autre |
| Dossier livrables | Texte (URL/chemin) | pointe vers `livrables/malt/<client>/` |
| Notes | Texte long | |

## Vues à créer

- **Missions par statut** (vue par défaut) : regroupée par Statut, pour voir en un coup d'œil ce qui est en cours/à relancer/terminé
- **Impayés** : filtrée sur `Solde reçu` = non et `Statut` = Livré, pour ne rien oublier côté facturation
- **Relances à faire** : filtrée sur `Date prochaine relance prévue` ≤ aujourd'hui (Table Clients), pour savoir qui recontacter

## Hors scope (sous-projets suivants)

- La skill qui alimente automatiquement cette base depuis `/mission-brief` (créer l'entrée Mission dès le devis envoyé) — sera ajoutée quand la skill `mission-brief-malt` sera étendue ou quand le sous-projet 4 sera construit
- La logique de relance elle-même (quoi écrire au client, quand) — sous-projet 4
- La construction technique des automatisations livrées au client — sous-projet 3

## Règles importantes

- Cette base est un espace de données, pas encore reliée à une skill d'écriture automatique dans ce sous-projet : Pascal alimente la base manuellement pour commencer, l'automatisation de la saisie viendra avec les sous-projets suivants
- Pas de champ inventé au-delà de ce qui a été validé avec Pascal ; toute évolution de structure se fait par une nouvelle itération de ce spec, pas silencieusement dans le code
