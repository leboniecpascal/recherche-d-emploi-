# Design : Skill `mission-build-malt` (3/5 du pipeline missions Malt)

## Contexte

Troisième sous-projet du pipeline d'agents IA pour l'activité freelance de Pascal sur Malt (voir [2026-08-27-mission-brief-malt-design.md](2026-08-27-mission-brief-malt-design.md) pour le découpage complet en 5 briques).

Pascal garde la main sur la construction elle-même dans Make/Airtable/Notion : cette skill ne construit pas les scénarios à sa place, elle produit les documents qui le guident avant et pendant la construction, et qu'il livre ensuite au client.

## Objectif

À partir du devis validé, produire trois documents avant que Pascal se lance dans la construction :
1. Un plan technique étape par étape
2. Une checklist qualité à valider avant livraison
3. Un document de passation pour le client

## Entrée

`livrables/malt/<client-slug>/devis.md` (produit par `mission-brief-malt`). Si le devis n'existe pas encore pour ce client, la skill le signale plutôt que d'inventer un périmètre.

## Sorties

### 1. Plan technique (`livrables/malt/<client-slug>/plan-technique.md`)
- Découpage en modules/scénarios, dans l'ordre de construction logique
- Logique de déclenchement de chaque scénario (webhook, planning, watch RSS/mail, etc.)
- Mapping des données entre les outils : source → transformation → destination
- Estimation du nombre d'opérations Make, pour rester dans le plan tarifaire du client (Free/Core/Pro/Teams)

### 2. Checklist qualité (`livrables/malt/<client-slug>/checklist-qualite.md`)
- Gestion des erreurs et notifications d'échec sur chaque scénario
- Tests à faire avec des données réelles (pas seulement des données de démo) avant mise en prod
- Cas limites à vérifier : données manquantes, doublons, gros volumes, changements de format en amont
- Sécurité : clés API et connexions stockées correctement, pas d'identifiants en dur dans les scénarios

### 3. Doc de passation client (`livrables/malt/<client-slug>/doc-passation-client.md`)
- Explication simple (non technique) de comment fonctionne l'automatisation livrée
- Où sont les accès/identifiants et qui les détient
- Ce que le client peut modifier lui-même sans risque (ex : changer une valeur dans une base) vs ce qui nécessite de repasser par Pascal
- Limites connues de la solution livrée
- Contact en cas de bug

## Commande

`/mission-build` — déclenche la skill `mission-build-malt`.

## Hors scope

- La construction technique elle-même dans Make/Airtable/Notion, qui reste manuelle, faite par Pascal
- La relation client pendant la mission (sous-projet 4)
- Le tracking de l'avancement dans Airtable (sous-projet 2, alimentation automatique à voir plus tard)

## Règles importantes

- Ne jamais proposer un plan technique sans devis validé en entrée : le périmètre et le budget doivent rester cohérents avec ce qui a été signé
- Ne jamais inventer un détail technique non déductible du devis ou du debrief ; si une information manque pour construire le plan (ex: quel CRM exact le client utilise), le signaler comme point à clarifier avec le client plutôt que de deviner
- Communication en français, tutoiement avec Pascal ; le doc de passation client reste en vouvoiement puisqu'il s'adresse au client
- Pas de tirets longs (em dashes)
