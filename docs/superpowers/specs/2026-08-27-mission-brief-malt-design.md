# Design : Skill `mission-brief-malt` (1/5 du pipeline missions Malt)

## Contexte

Pascal veut une "équipe d'agents IA" pour son activité freelance no-code/automatisation sur Malt. Après clarification, ce n'est pas un besoin de sous-agents ou d'agent teams Claude Code (pas de mémoire persistante entre appels, coûteux), mais une suite de **skills** dans la lignée de `/audit` et `/pari`, qui tournent dans la session principale et gardent le contexte.

Le pipeline complet se découpe en 5 sous-projets indépendants, à construire un par un :
1. **`mission-brief-malt`** (ce document) : analyse du brief + devis
2. Suivi des missions (Notion, sur le modèle du tracker paris sportifs)
3. Construction de l'automatisation (méthodologie/checklist de livraison)
4. Relation client (relances, points d'avancement)
5. Clôture de mission (résumé, tracking final)

Cette skill est indépendante de `/audit` (qui reste dédiée à la prospection/l'analyse d'entreprise en amont) : `mission-brief-malt` démarre une fois la mission Malt déjà signée.

## Objectif

À partir d'un brief client (texte, transcript d'appel, ou document), produire :
1. Un **debrief** structuré du besoin, à renvoyer au client pour validation avant de chiffrer
2. Un **devis détaillé**, prêt à envoyer

## Entrée

Trois formats possibles, à détecter automatiquement :
- Texte collé directement dans le chat (notes, résumé du call)
- Transcript d'un outil de transcription d'appel (texte collé ou fichier)
- Document déposé dans `context/import/` (PDF, Word, cahier des charges)

Si l'entrée est insuffisante pour cadrer le besoin, la skill pose des questions de cadrage avant de continuer (comme `/audit`), plutôt que d'inventer des hypothèses.

## Phases

### Phase 1 — Analyse du besoin
Identifier le besoin métier réel du client : process concerné, outils actuels, frictions, résultat attendu. Distinguer ce qui est explicitement demandé de ce qui est sous-entendu ou à clarifier.

### Phase 2 — Debrief
Produire un résumé structuré (reformulation du besoin, périmètre proposé, points à clarifier) à envoyer au client pour validation avant chiffrage. Objectif : éviter les malentendus et le scope creep plus tard dans la mission.

Sauvegardé dans `livrables/malt/<client-slug>/debrief.md`.

### Phase 3 — Devis détaillé
Découpage en phases/livrables avec chiffrage par phase. Mode de tarification mixte :
- **Forfait** par défaut si la mission est cadrée et bornée (cas le plus fréquent pour du no-code)
- **TJM à 270€** si la mission est floue, longue, ou évolutive (à la journée estimée)

Éléments obligatoires du devis :
- Détail des phases/livrables et prix associés
- Mention "TVA non applicable, art. 293 B du CGI" (micro-entreprise)
- Conditions de paiement : **40% à la commande / 60% à la livraison**
- Délai de livraison estimé

Sauvegardé dans `livrables/malt/<client-slug>/devis.md`.

## Hors scope (sous-projets suivants)

- La construction technique de l'automatisation elle-même (sous-projet 3)
- Le suivi/tracking Notion de la mission (sous-projet 2) — cette skill ne crée pas encore d'entrée Notion, ce sera ajouté quand ce sous-projet existera
- La relation client pendant la mission (sous-projet 4)
- La clôture de mission (sous-projet 5)

## Commande

`/mission-brief` — déclenche la skill `mission-brief-malt`.

## Règles importantes

- Ne jamais inventer un élément du besoin client non mentionné ; si le brief est ambigu, poser la question plutôt que de supposer
- Ne jamais chiffrer sans avoir clairement identifié le périmètre en Phase 1
- Toujours présenter le debrief avant le devis, ne pas fusionner les deux dans un seul document
- Communication en français, tutoiement avec Pascal ; le contenu des livrables (debrief, devis) reste en vouvoiement puisqu'il s'adresse au client
- Pas de tirets longs (em dashes)
