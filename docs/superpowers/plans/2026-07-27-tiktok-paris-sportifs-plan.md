# Chaîne TikTok "Le Combiné" — Plan d'implémentation

> **Pour l'exécution :** ce plan mélange des tâches que Claude peut faire directement (fichiers, scénario Make via MCP, base Notion via MCP) et des tâches qui nécessitent une action humaine de Pascal (créer le compte TikTok, tourner/monter la vidéo, publier). Chaque tâche précise qui fait quoi.

**Objectif :** Lancer la Phase 1 (économique, 0€/mois) de la chaîne TikTok "Le Combiné" : contenu gratuit d'analyse paris sportifs, sans VIP ni lien affilié, avec un cycle de test sur 7 jours avant de décider de l'automatisation (Phase 2).

**Architecture :** Un fichier de référence éditoriale fixe les règles de contenu. Un scénario Make (gratuit, API cotes gratuite) automatise la récupération quotidienne des matchs/cotes. Le script, la voix (CapCut) et le montage (CapCut) restent manuels en Phase 1. Une base Notion suit la performance de chaque vidéo pour décider objectivement, à J+7, s'il faut passer à l'automatisation payante.

**Tech Stack :** Make (scénario veille), The Odds API (données cotes, tier gratuit), CapCut (voix + montage), TikTok (publication native), Notion (suivi performance).

## Global Constraints

- Jamais de lien affilié, code promo, ou mention d'abonnement/VIP payant (contrainte légale, voir spec)
- Disclaimer responsable obligatoire sur chaque vidéo : "Jouer comporte des risques : endettement, isolement, dépendance. Pour être aidé, appelez le 09 74 75 13 13 (appel non surtaxé)"
- Cotes toujours traduites en % de gain potentiel en plus du chiffre brut
- Positionnement : avis personnel de passionné, jamais "pronostics fiables" ou vocabulaire de vente
- Aucun outil payant en Phase 1 (Make lui-même est déjà payé par Pascal, donc autorisé)

---

### Task 1 : Fichier de référence éditoriale

**Qui :** Claude (peut être fait immédiatement)

**Files:**
- Create: `livrables/tiktok/le-combine/regles-editoriales.md`

**Interfaces:**
- Produit un document que Task 4 (génération de script) doit suivre à chaque vidéo

- [ ] **Étape 1 : Rédiger le fichier avec les règles non négociables**

Contenu à inclure texto :
```markdown
# Le Combiné — Règles éditoriales

## Toujours
- Disclaimer visible à l'écran ET dans la description : "Jouer comporte des risques : endettement, isolement, dépendance. Pour être aidé, appelez le 09 74 75 13 13 (appel non surtaxé)."
- Cotes annoncées en gain potentiel : "cote à 1,50" devient "+50% si ça passe"
- Ton : "voici mon avis sur ce match", jamais "voici mes pronostics gagnants"

## Jamais
- Lien vers un bookmaker (Winamax, Betclic, PMU, Unibet...)
- Code promo ou "clique dans ma bio"
- "Abonne-toi pour mes tips VIP" ou toute mention d'abonnement payant
- Affirmation de certitude ("ça va passer à 100%")

## Structure du script (30-60 secondes)
1. Accroche (3 premières secondes) : le match ou l'angle du jour
2. Analyse courte (forme, H2H, ou signal d'alerte) — méthodologie de la skill /pari
3. Le pari retenu + traduction en % de gain
4. Disclaimer + signature de fin

## Source de contenu
Utiliser la skill `/pari` (`.claude/skills/parieur-expert/SKILL.md`) pour l'analyse de fond, reformulée en script court.
```

- [ ] **Étape 2 : Vérifier**

Relire le fichier et cocher que les 4 éléments de la spec (`docs/superpowers/specs/2026-07-27-tiktok-paris-sportifs-design.md`, section "Positionnement éditorial") sont bien repris : ton, interdits, disclaimer, traduction des cotes.

- [ ] **Étape 3 : Commit**

```bash
git add livrables/tiktok/le-combine/regles-editoriales.md
git commit -m "ajout : règles éditoriales chaîne TikTok Le Combiné

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>"
```

---

### Task 2 : Créer le compte TikTok "Le Combiné"

**Qui :** Pascal (action humaine, Claude ne peut pas créer de compte)

**Files:** aucun (action externe)

- [ ] **Étape 1 : Créer le compte**

Sur l'app TikTok : nouveau compte, nom d'utilisateur type `@le.combine` ou `@lecombine.paris` (vérifier disponibilité).

- [ ] **Étape 2 : Rédiger la bio**

Texte suggéré (à ajuster) :
```
⚽🎾🏀 Mes analyses perso avant les matchs
18+ Jeu responsable : 09 74 75 13 13
```

- [ ] **Étape 3 : Vérifier**

La bio ne contient aucun lien vers un bookmaker, aucune mention "VIP"/"abonnement". Le compte est public (sinon pas de croissance possible).

---

### Task 3 : Scénario Make — Veille quotidienne matchs/cotes

**Qui :** Claude (via MCP Make), avec une action préalable de Pascal (créer un compte gratuit sur the-odds-api.com pour obtenir une clé API)

**Files:** aucun fichier repo — scénario créé directement dans l'espace Make de Pascal

**Interfaces:**
- Produit : un webhook/sortie listant les matchs du jour avec cotes 1X2, consommé manuellement par Pascal pour écrire le script (Task 4). En Phase 2, ce sera consommé automatiquement par l'agent Script.

- [ ] **Étape 1 (Pascal) : Créer une clé API gratuite**

Aller sur https://the-odds-api.com/, s'inscrire (aucune carte bancaire requise), copier la clé API du tier "Starter" (500 crédits/mois gratuits).

- [ ] **Étape 2 (Claude, via MCP Make) : Créer le scénario**

Utiliser `mcp__claude_ai_Make__scenarios_create` pour créer un scénario nommé "Le Combiné — Veille quotidienne", avec :
- Un module HTTP/API qui appelle `https://api.the-odds-api.com/v4/sports/soccer_epl/odds/?apiKey={clé}&regions=eu&markets=h2h` (et équivalents tennis/basket si crédits suffisants)
- Un module de mise en forme qui simplifie la réponse en liste : équipe A, équipe B, cote 1, cote N, cote 2, heure du match
- Une sortie (webhook ou stockage dans un Data Store Make) consultable chaque jour par Pascal

- [ ] **Étape 3 : Programmer le déclencheur**

1 exécution par jour (matin), largement dans les 500 crédits/mois gratuits (1 appel = 1 crédit avec un seul marché/région).

- [ ] **Étape 4 : Vérifier**

Utiliser `mcp__claude_ai_Make__scenarios_run` pour lancer une exécution manuelle, puis `mcp__claude_ai_Make__executions_get-detail` pour confirmer que la sortie contient bien des matchs avec des cotes cohérentes (pas d'erreur 401/429).

---

### Task 4 : Produire et publier la première vidéo test

**Qui :** Pascal (avec l'aide de Claude pour le script)

**Files:** aucun fichier repo

- [ ] **Étape 1 : Générer le script du jour**

Dans une conversation Claude, donner les matchs/cotes du jour (sortie de Task 3) et demander l'analyse via la skill `/pari`, puis demander la reformulation en script court en suivant `livrables/tiktok/le-combine/regles-editoriales.md`.

- [ ] **Étape 2 : Enregistrer la voix off**

Dans CapCut : coller le script dans l'outil de synthèse vocale automatique (gratuit), choisir une voix française.

- [ ] **Étape 3 : Monter**

Ajouter les visuels simples (texte à l'écran pour les cotes/gains, logos ou noms d'équipes), sous-titres automatiques CapCut, et le disclaimer en incrustation texte visible au moins 3 secondes.

- [ ] **Étape 4 : Vérifier avant publication**

Checklist manuelle contre `regles-editoriales.md` : disclaimer présent à l'écran et dans la description, aucune mention VIP/lien/code promo, cotes traduites en %.

- [ ] **Étape 5 : Publier**

Publication native TikTok, description incluant le disclaimer texte complet + 3-5 hashtags pertinents (#paris #foot #analyse...).

---

### Task 5 : Base Notion de suivi de performance

**Qui :** Claude (via MCP Notion)

**Files:** aucun fichier repo — base créée directement dans l'espace Notion de Pascal

**Interfaces:**
- Produit : une base consultée à J+7 (Task 6) pour décider de la suite

- [ ] **Étape 1 : Créer la base**

Utiliser `mcp__claude_ai_Notion__notion-create-database` pour créer "Le Combiné — Suivi vidéos" avec les colonnes :
- Date (date)
- Match(s) couvert(s) (texte)
- Lien TikTok (URL)
- Vues à J+1 (nombre)
- Vues à J+3 (nombre)
- Likes (nombre)
- Commentaires (nombre)
- Apprentissage (texte libre — ce qui a marché/pas marché)

- [ ] **Étape 2 : Vérifier**

Utiliser `mcp__claude_ai_Notion__notion-query-database-view` pour confirmer que la base est vide et interrogeable, colonnes conformes.

---

### Task 6 : Boucle de test 7 jours et décision

**Qui :** Pascal, avec Claude pour l'analyse à J+7

**Files:** aucun (revue de la base Notion de Task 5)

- [ ] **Étape 1 : Répéter Task 4 chaque jour pendant 7 jours**

Une vidéo/jour minimum, en renseignant la base Notion (Task 5) à chaque publication.

- [ ] **Étape 2 : Revue à J+7**

Relire la base Notion avec Claude : quelles vidéos ont le mieux marché (vues, engagement), quel format d'accroche fonctionne, où le rythme manuel a été le plus pénible pour Pascal.

- [ ] **Étape 3 : Décision**

Sur la base de la revue, décider si on passe à la Phase 2 (automatisation payante ~70-80€/mois : Agent script Claude API, ElevenLabs, Shotstack, Publer) ou si on ajuste le format en Phase 1 avant d'investir.
