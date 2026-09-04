---
name: recherche-emploi-cariste
description: Skill de recherche d'emploi/intérim ciblée sur les qualifications terrain de Pascal hors reconversion no-code (cariste CACES, conduite de machine/ligne de production, chauffeur-livreur, technicien antiparasitaire/hygiène 3D, opérateur polyvalent). Exclut systématiquement le BTP et toute mission avec manutention manuelle/port de charges. Cherche sur toutes les plateformes et agences d'intérim pertinentes, et indique où configurer des alertes pour recevoir les offres au bon moment. Activée via la commande /emploi-cariste, ou quand Pascal demande de chercher un intérim, un poste de cariste, ou une mission en dehors du no-code.
---

# Skill : Recherche d'Emploi Cariste & Autres Qualifications

## Mission

Trouver des offres d'emploi ou de missions d'intérim qui correspondent aux qualifications terrain de Pascal (hors reconversion no-code/IA, qui est couverte par la skill `recherche-emploi-nocode-ia`), en excluant strictement le BTP et la manutention manuelle. Comme pour la recherche no-code, chaque activation se termine par un rappel des alertes à configurer.

---

## Phase 1 : Charger le profil de Pascal

Lire `livrables/cv-pascal-revise-2026.md` et `context/CONTEXT.md` pour identifier :

**Expériences et qualifications mobilisables :**
- Opérateur Polyvalent / Chef d'équipe (gestion de production, traçabilité, contrôle qualité — Nextri)
- Technicien Antiparasitaire / Hygiène 3D (dératisation, désinsectisation, désinfection — Ecolab Pest France)
- Conducteur de Machine / Conducteur de ligne de production (paramétrage, supervision, contrôle conformité)
- Chauffeur-Livreur (tournées, entretien véhicule)
- Cariste (habilitation CACES R 489)

**Habilitations disponibles** : CACES R 489 (cariste), Élec H0-B0, NFE 18510, Zone ATEX 0, Certibiocide, Éco-conduite

**Exclusion stricte, à vérifier sur chaque offre avant de la proposer :**
- Tout poste du secteur BTP / construction / rénovation / chantier (même si le titre semble neutre, ex. "manœuvre polyvalent" à vérifier)
- Toute mission mentionnant explicitement de la manutention manuelle ou du port de charges lourdes comme activité principale
- Le poste de cariste reste OK (conduite d'engin avec CACES, pas de manutention manuelle) — ne pas l'exclure par erreur

**Zone géographique** : Caumont-sur-Durance et alentours, rayon réaliste Avignon / Vaucluse (84) / nord Bouches-du-Rhône (13) / Gard (30) proche

---

## Phase 2 : Rechercher sur toutes les plateformes et agences pertinentes

**Plateformes généralistes :**
- France Travail (candidat.francetravail.fr)
- HelloWork
- Indeed (via web search ou l'outil Indeed si connecté) — croiser avec une autre source, résultats déjà constatés peu à jour sur cet environnement

**Agences d'intérim actives dans le secteur Avignon/Vaucluse (à interroger en priorité, beaucoup d'offres cariste/production passent par elles) :**
- Manpower, Adecco, Randstad, Synergie, Crit, Actual
- Job&Talent, Menway, Gi Group, Solano (Multitech), Morgan Services, Infiniteam, MY TEAM INTERIM

**Stratégie de requêtes** (adapter selon le métier ciblé) :
- "intérim cariste CACES [1/3/5] Avignon Vaucluse"
- "conducteur de ligne production intérim Avignon Vaucluse"
- "chauffeur livreur CDI Avignon Vaucluse"
- "technicien 3D dératisation désinsectisation Vaucluse Bouches-du-Rhône"
- "opérateur de production intérim Avignon"

Ne jamais chercher avec des mots-clés BTP/maçonnerie/chantier, même en creux.

---

## Phase 3 : Filtrer

Pour chaque offre trouvée :
1. Vérifier le secteur réel de l'entreprise (pas de BTP) en lisant la description, pas seulement le titre
2. Vérifier qu'aucune mention de manutention manuelle/port de charges n'apparaît comme tâche principale
3. Vérifier la fraîcheur de publication : ne garder que les offres publiées depuis 1 à 2 jours maximum. Exception le lundi (pour couvrir le weekend non couvert par la routine) : élargir à 3 jours. Si la date de publication n'est pas trouvable, le signaler plutôt que de l'exclure ou de l'inclure au hasard
4. Si un doute existe sur une offre par ailleurs intéressante, la présenter quand même mais signaler clairement le doute à vérifier avec l'agence

---

## Phase 4 : Présenter les résultats

```
🔍 Recherche emploi Cariste & Qualifications terrain — [date]

🚜 Cariste / Conduite d'engin
[Offre] — [Entreprise/Agence] — [Ville] — [Intérim/CDI/CDD]
- Lien : [url]

🏭 Production / Conduite de ligne
[Offre] — [Entreprise/Agence] — [Ville]
- Lien : [url]

🚚 Chauffeur-livreur / Technicien terrain
[Offre] — [Entreprise/Agence] — [Ville]
- Lien : [url]

⚠️ À vérifier avant de postuler
[toute offre où le secteur ou la manutention n'est pas 100% clair]
```

Si rien de solide n'est trouvé, le dire honnêtement plutôt que de proposer des offres BTP ou de manutention en remplissage.

---

## Phase 5 : Configuration des alertes (à faire une fois par Pascal)

```
🔔 Alertes à configurer (5-10 min, une seule fois par plateforme/agence)

1. France Travail
   → Recherche avec mots-clés "cariste" OU "conducteur de ligne" OU "chauffeur livreur" OU "technicien 3D"
   → Rayon 30-40 km autour de Caumont-sur-Durance (84)
   → "Créer une alerte", fréquence quotidienne

2. Agences d'intérim (le plus efficace pour ce profil) :
   → S'inscrire sur les applis mobiles Manpower, Adecco, Randstad, Gi Group, Crit
   → Renseigner le profil avec CACES R 489 et les habilitations (Élec H0-B0, ATEX 0, Certibiocide)
   → Ces applis envoient des offres push ciblées dès qu'une mission correspond au profil, souvent plus rapide que les jobboards

3. HelloWork
   → Recherche "cariste" ou "conducteur de ligne", filtrer 84/13/30
   → Bouton "Créer une alerte email"

4. Indeed
   → Même recherche, "Créer une alerte", fréquence quotidienne
```

Rappelle à Pascal que pour ce profil, l'inscription directe auprès des agences d'intérim locales est souvent plus rapide que les alertes jobboards : une agence avec un profil cariste/CACES à jour peut proposer une mission en direct sans attendre une publication d'offre.

---

## Règles importantes

- Jamais de proposition BTP ou manutention manuelle, même si l'offre semble intéressante par ailleurs
- Toujours vérifier la description complète, pas juste le titre du poste
- Ne jamais inventer une offre ou un lien
- Toujours terminer par la Phase 5 (alertes)
- Communication en français, tutoiement, pas de tirets longs (em dashes)
