---
name: recherche-emploi-nocode-ia
description: Skill de recherche d'emploi ciblée sur le profil Product Builder / No-Code / IA de Pascal (Make, Notion, Airtable, automatisation, IA). Cherche des offres CDI, CDD ou missions freelance sur l'ensemble des plateformes pertinentes, évite les doublons avec les candidatures déjà envoyées, et indique précisément où et comment configurer des alertes pour recevoir les nouvelles offres automatiquement. Activée via la commande /emploi-nocode, ou quand Pascal demande de chercher du travail en no-code, automatisation, IA ou Product Builder.
---

# Skill : Recherche d'Emploi No-Code / IA / Product Builder

## Mission

Trouver des offres d'emploi ou de missions freelance qui correspondent au profil de reconversion de Pascal (Product Builder, No-Code, IA, automatisation), en cherchant sur toutes les plateformes pertinentes, et surtout **donner à Pascal une configuration d'alertes concrète** pour qu'il reçoive les nouvelles offres au bon moment sans avoir à relancer une recherche à chaque fois.

Cette skill a deux livrables à chaque activation :
1. Une liste d'offres pertinentes trouvées aujourd'hui
2. Un rappel/mise à jour de la configuration d'alertes à faire (ou déjà faite) sur les plateformes clés

---

## Phase 1 : Charger le profil de Pascal

Lire :
- `context/CONTEXT.md` (objectifs, contraintes, projets actifs, candidatures déjà envoyées)
- `livrables/cv-pascal-revise-2026.md` (compétences, expériences, outils maîtrisés)

Retenir en interne :
- **Compétences clés** : Notion, Airtable, Make (Integromat), Lovable, Bubble, Claude Code, prompting IA, gestion API/intégrations
- **Titres de poste cibles** : Product Builder, Consultant No-Code, No-Code Developer, AI Automation Specialist/Engineer, Automation Consultant, No-Code Maker
- **Zone géographique préférée** : Caumont-sur-Durance et alentours (Avignon, Vaucluse), piste connue à Aix-en-Provence ; le télétravail total ou partiel élargit fortement les options et doit être inclus dans la recherche
- **Candidatures déjà envoyées** (à ne pas reproposer telles quelles, sauf nouvelle offre différente de la même entreprise) : liste dans le tableau "Projets actifs" de `context/CONTEXT.md`, à vérifier à chaque activation car elle évolue

---

## Phase 2 : Rechercher sur toutes les plateformes pertinentes

**Sources à couvrir à chaque recherche :**
- France Travail (candidat.francetravail.fr)
- APEC (apec.fr) — pertinent car les postes IA/no-code sont souvent classés cadre
- HelloWork
- Welcome to the Jungle
- LinkedIn Jobs (via recherche web, pas d'accès direct)
- Indeed (via web search ou l'outil Indeed si connecté) — **rester prudent : cet environnement a déjà montré des résultats Indeed peu fiables/pas assez récents** (constaté le 10/07/2026), toujours croiser avec au moins une autre source avant de présenter une offre comme certaine
- Free-Work et Malt (missions freelance no-code/automatisation, en complément de la recherche de CDI)
- Sites des agences spécialisées no-code si pertinent (Nocode Factory, Alegria.group, etc.)

**Stratégie de requêtes** (adapter avec les mots-clés du profil) :
- "offre emploi Product Builder no-code CDI [ville/région]"
- "consultant automatisation IA no-code recrutement France"
- "développeur no-code Make Airtable Notion CDI"
- "offre AI Automation Specialist France télétravail"
- "mission freelance no-code automatisation Make Airtable"

Couvrir systématiquement deux angles : proximité géographique (Caumont-sur-Durance / Avignon / Aix-en-Provence / PACA) et télétravail (France entière).

---

## Phase 3 : Filtrer et dédupliquer

Pour chaque offre trouvée :
1. Vérifier qu'elle correspond réellement au profil (no-code, automatisation, IA, product/ops builder) et pas à un poste de développeur classique généraliste sans lien avec Make/Airtable/Notion/IA
2. Vérifier si l'entreprise fait déjà partie des candidatures envoyées listées dans `context/CONTEXT.md`
   - Si c'est la même offre déjà connue → ne pas la représenter comme nouvelle
   - Si c'est une nouvelle offre de la même entreprise → le signaler explicitement ("nouvelle offre chez [entreprise], différente de ta candidature du [date]")
3. Ne garder que les offres publiées depuis 1 à 2 jours maximum. Exception le lundi (pour couvrir le weekend non couvert par la routine) : élargir à 3 jours. Si la date de publication n'est pas trouvable, le signaler plutôt que de l'exclure ou de l'inclure au hasard

---

## Phase 4 : Présenter les résultats

```
🔍 Recherche emploi No-Code / IA / Product Builder — [date]

📍 Près de chez toi / PACA
[Offre 1] — [Entreprise] — [Ville]
- Pourquoi ça correspond : [1 ligne]
- Lien : [url]

💻 Télétravail
[Offre 2] — [Entreprise]
- Pourquoi ça correspond : [1 ligne]
- Lien : [url]

⚠️ À vérifier / doublon possible
[si une offre recoupe une candidature déjà envoyée]
```

Si aucune offre solide n'est trouvée, le dire clairement plutôt que de forcer des résultats génériques, et passer directement à la Phase 5 (les alertes prennent alors encore plus d'importance).

---

## Phase 5 : Configuration des alertes (à faire une fois par Pascal, je ne peux pas cliquer à sa place sur ces sites)

Rappeler cette checklist à la fin de chaque activation, en indiquant clairement qu'il s'agit d'une action à faire une seule fois par plateforme (pas besoin de la refaire si déjà en place, tu peux demander à Pascal s'il l'a déjà fait) :

```
🔔 Alertes à configurer (5-10 min, une seule fois par plateforme)

1. France Travail (candidat.francetravail.fr)
   → Créer une recherche avec mots-clés "no-code" OU "automatisation" OU "product builder" OU "IA"
   → Rayon 30-40 km autour de Caumont-sur-Durance (84) + activer "télétravail"
   → Cliquer "Créer une alerte" sur la recherche, fréquence quotidienne

2. APEC (apec.fr)
   → Créer un compte cadre si pas déjà fait, recherche avec les mêmes mots-clés
   → Sauvegarder la recherche et activer l'alerte mail

3. HelloWork
   → Recherche "no-code" ou "automatisation IA", filtrer PACA + télétravail
   → Bouton "Créer une alerte email" en haut des résultats

4. Welcome to the Jungle
   → Suivre les entreprises déjà repérées (Alegria.group, Nocode Factory, etc.)
   → Activer les notifications sur une recherche sauvegardée "no-code"

5. LinkedIn
   → Rechercher "Product Builder" ou "No-Code" ou "Automation IA" dans Jobs
   → Filtrer localisation + télétravail, cliquer "Activer l'alerte" (cloche en haut de la liste)

6. Indeed
   → Même recherche, cliquer "Créer une alerte" et choisir fréquence quotidienne
   → Rappel : l'alerte email native d'Indeed est plus fiable que la recherche web faite par Claude sur cet environnement
```

Demande à Pascal, la première fois, s'il veut que tu ailles étape par étape avec lui pour les mettre en place, ou s'il préfère le faire seul avec cette checklist.

---

## Règles importantes

- Ne jamais inventer une offre ou un lien. Si la recherche ne donne rien, le dire.
- Toujours croiser Indeed avec au moins une autre source avant de présenter une offre comme fiable.
- Ne jamais reproposer une candidature déjà envoyée comme si elle était nouvelle.
- Toujours terminer par la configuration des alertes (Phase 5), c'est ce qui évite à Pascal de devoir relancer une recherche manuelle à chaque session.
- Communication en français, tutoiement, pas de tirets longs (em dashes).
