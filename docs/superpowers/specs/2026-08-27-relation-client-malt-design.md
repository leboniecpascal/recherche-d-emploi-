# Design : Skill `relation-client-malt` (4/5 du pipeline missions Malt)

## Contexte

Quatrième sous-projet du pipeline d'agents IA pour l'activité freelance de Pascal sur Malt (voir [2026-08-27-mission-brief-malt-design.md](2026-08-27-mission-brief-malt-design.md) pour le découpage complet en 5 briques).

Pas d'accès automatique en lecture/écriture à la base Airtable Clients/Missions (sous-projet 2) : Pascal fournit le contexte manuellement à chaque appel, et met à jour Airtable lui-même après coup. Aucun envoi automatique de message : cette skill produit toujours un brouillon que Pascal relit et envoie lui-même (email, Malt, ou autre canal).

## Objectif

Aider Pascal à entretenir la relation client à 3 moments clés de la mission, sans qu'il ait à rédiger chaque message de zéro.

## Commande

`/mission-suivi <client> <mode>`, avec `<mode>` parmi :

### Mode `avancement`
À utiliser pendant une mission qui dure (plusieurs semaines). Pascal décrit où en est la mission (ce qui est fait, ce qui reste, un éventuel blocage). La skill rédige un message de point d'étape clair pour le client : ce qui a été fait, ce qui vient, pas de jargon technique inutile.

### Mode `avis`
À utiliser environ 2 jours après la livraison d'une mission. Pascal confirme que la mission est livrée et satisfaisante. La skill rédige :
1. Un message demandant un avis/une recommandation Malt
2. Un brouillon d'avis prêt à copier-coller, rédigé du point de vue du client, basé sur la solution livrée (ce qu'elle apporte concrètement), pour lui faire gagner du temps et augmenter le taux de réponse

### Mode `relance`
À utiliser pour réactiver un client après un délai (mission déjà livrée depuis un moment). Pascal donne le contexte : satisfaction du client, opportunité repérée (champ "Opportunité identifiée" de la base Airtable, ou observation directe). La skill rédige un message de relance proposant une amélioration de l'existant ou une nouvelle mission, sans être insistant.

## Entrée

Contexte donné directement par Pascal dans le chat à chaque appel (nom du client, situation, ce qui a été livré). Pas de lecture automatique d'Airtable dans cette version.

## Sortie

Un brouillon de message affiché dans le chat (et sauvegardé si Pascal le souhaite dans `livrables/malt/<client-slug>/`), toujours en français, vouvoiement puisqu'il s'adresse au client. Jamais envoyé automatiquement.

## Hors scope

- Lecture/écriture automatique de la base Airtable (nécessiterait des scénarios Make dédiés, écarté pour l'instant)
- Envoi automatique de message (email ou Malt)
- La clôture formelle de la mission et son tracking final (sous-projet 5)

## Règles importantes

- Ne jamais halluciner un contexte client non fourni par Pascal (satisfaction, contenu livré) ; si l'information manque pour rédiger un message pertinent, la demander plutôt que de deviner
- Le brouillon d'avis Malt (mode `avis`) doit rester honnête et spécifique à ce qui a été livré, jamais un texte générique copiable pour n'importe quel client
- Toujours un ton professionnel mais pas robotique, cohérent avec le style des candidatures et propositions déjà rédigées par Pascal
- Pas de tirets longs (em dashes)
