# Design : Skill `mission-cloture-malt` (5/5 du pipeline missions Malt)

## Contexte

Cinquième et dernier sous-projet du pipeline d'agents IA pour l'activité freelance de Pascal sur Malt (voir [2026-08-27-mission-brief-malt-design.md](2026-08-27-mission-brief-malt-design.md) pour le découpage complet en 5 briques). Clôt le pipeline : brief/devis → suivi Airtable → construction → relation client → clôture.

## Objectif

Une fois une mission terminée (payée, avis éventuellement obtenu), produire :
1. Un résumé interne complet pour le suivi de Pascal
2. Une version anonymisée réutilisable comme cas client sur son profil Malt ou dans une candidature

## Commande

`/mission-cloture <client>`

## Entrée

La skill relit automatiquement tous les documents déjà produits pour ce client dans `livrables/malt/<client-slug>/` par les sous-projets précédents (`debrief.md`, `devis.md`, `plan-technique.md`, `doc-passation-client.md`), pour ne pas faire répéter à Pascal une information déjà écrite.

Pascal complète en chat les éléments qui ne sont pas déjà documentés :
- Durée réelle de la mission (si différente de l'estimation du devis)
- Montant final encaissé (si différent du devis initial)
- Avis Malt obtenu ou non
- Toute information de contexte utile non capturée ailleurs

Si un des documents attendus est manquant (ex : pas de doc de passation trouvé), la skill le signale plutôt que d'inventer son contenu.

## Sorties

### 1. Résumé interne (`livrables/malt/<client-slug>/résumé-interne.md`)
- Client, contact
- Prix final, mode de facturation, statut paiement (acompte/solde)
- Détail de la mission (ce qui a été livré)
- Outils utilisés
- Durée réelle vs estimée
- Avis Malt : obtenu / demandé / non demandé
- Notes de clôture (points d'attention pour une éventuelle future mission avec ce client)

### 2. Cas client anonymisé (`livrables/malt/portfolio/<slug-générique>.md`)
Format court, réutilisable tel quel :
- Secteur d'activité du client (sans nom ni élément identifiant)
- Problème/besoin initial
- Solution apportée (outils, approche)
- Résultat concret pour le client (temps gagné, fiabilisation, etc.)

Ce dossier `livrables/malt/portfolio/` est une collection commune à toutes les missions, qui s'enrichit au fil des clôtures. Il peut être relu et compilé plus tard pour mettre à jour le profil Malt ou une candidature.

## Hors scope

- La mise à jour effective du profil Malt ou du CV avec ces cas clients (action manuelle de Pascal)
- La mise à jour d'Airtable (Pascal la fait lui-même après coup, comme pour les autres sous-projets)

## Règles importantes

- Ne jamais inventer un résultat chiffré ou une satisfaction client non confirmée par Pascal
- Le cas client anonymisé doit rester suffisamment vague pour ne jamais permettre d'identifier le client (pas de nom d'entreprise, de ville précise si petite structure, ou de détail trop spécifique)
- Communication en français, tutoiement avec Pascal
- Pas de tirets longs (em dashes)
