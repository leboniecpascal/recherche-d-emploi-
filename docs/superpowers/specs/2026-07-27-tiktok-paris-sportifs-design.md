# Chaîne TikTok "Paris sportifs" — Design

**Date :** 2026-07-27
**Auteur :** Pascal (via Claude Code)
**Statut :** Approuvé, prêt pour plan d'implémentation
**Nom de travail de la chaîne :** Le Combiné

---

## Contexte

Pascal a déjà :
- Une skill `/pari` (`. claude/skills/parieur-expert/SKILL.md`) qui analyse les matchs du jour et compose un combiné (cote finale 1.70-2.00) à partir de la forme des équipes, H2H, cotes, signaux d'alerte
- Une architecture d'automatisation TikTok déjà conçue pour une autre niche (foot/actu, `livrables/tiktok/architecture-tiktok-foot.pdf`, mai 2026) : 5 agents Make en chaîne (veille → script → génération vidéo → validation → publication), budget ~72-82€/mois

L'objectif ici : adapter cette architecture existante pour publier automatiquement du contenu vidéo autour des analyses de paris sportifs, en réutilisant la méthodologie de la skill `/pari` comme moteur de contenu.

## Contrainte légale (déterminante pour ce design)

En France, la promotion par des influenceurs d'abonnements à des conseils/pronostics de paris sportifs est explicitement interdite (article D320-9, 5° du Code de la Sécurité Intérieure ; loi du 9 juin 2023 sur l'influence commerciale ; positions DGCCRF/ANJ de 2026). Des comptes existants (La Team Parieur, Le Flash Prono) opèrent sur ce créneau, mais le risque juridique est réel, en particulier dès qu'il y a vente d'abonnement, "VIP", "tickets sûrs" ou lien affilié vers un bookmaker.

**Décision de Pascal** : contenu 100% gratuit, jamais d'abonnement ou de "VIP" payant, jamais de lien affilié ou de code promo vers un bookmaker. Positionnement "avis personnel de passionné", pas "service de pronostics fiables". Pas de monétisation directe pour l'instant — l'objectif est de construire une audience, pas de vendre des tips.

Cette contrainte doit être respectée à chaque étape du contenu, pas seulement mentionnée une fois.

## Positionnement éditorial

- Ton : passionné qui partage son avis, pas expert qui vend un service
- Jamais : "mes pronos VIP", "abonne-toi pour gagner", lien vers un bookmaker, code promo
- Toujours : disclaimer responsable ("jouer comporte des risques : endettement, isolement, dépendance — 09 74 75 13 13")
- Les cotes sont traduites en gain potentiel plutôt qu'annoncées en valeur brute (ex : cote 1,50 → "+50% si le pari passe") pour rester accessible à un public qui ne lit pas les cotes couramment

## Architecture technique

Réutilisation de l'architecture 5 agents Make existante (voir `livrables/tiktok/architecture-tiktok-foot.pdf` pour la mécanique de référence), adaptée niche par niche :

| Agent | Rôle | Adaptation pour "Paris sportifs" |
|---|---|---|
| **1 — Veille** | Identifie le contenu du jour | Récupère les matchs du jour/48h (foot, tennis, basket) et les cotes (Winamax, Betclic, PMU, Unibet) — reprend la Phase 1 de la skill `/pari` |
| **2 — Script** | Génère script + prompts visuels | Réutilise la méthodologie complète `/pari` (Phases 2-4 : forme, H2H, contexte, signaux d'alerte, sélection, combiné 1.70-2.00), reformatée en script court et punchy ; cotes traduites en % de gain ; inclut systématiquement le disclaimer responsable |
| **3 — Génération vidéo** | Produit voix + visuels + montage | ElevenLabs (voix off), visuels simples (logos équipes, cotes/gains affichés à l'écran), Shotstack (montage + sous-titres) — pas besoin de génération d'images complexe (Kling/Runway) pour cette niche |
| **4 — Validation** | Contrôle qualité avant publication | Critères techniques identiques à la version foot (durée, accroche, audio, format) **+ critère légal obligatoire** : présence du disclaimer, absence de tout lien/code promo/vocabulaire de vente de pronostics. Si ce critère légal échoue, la vidéo est bloquée, pas juste régénérée |
| **5 — Publication** | Poste aux bons horaires | Créneaux avant-match, pause déjeuner (12h-13h), soir (18h30-20h30), samedi après-midi — mêmes créneaux que la version foot |

**Outils — Phase 1 (économique, 0€/mois)** :
- Script : généré dans une conversation Claude classique (déjà inclus dans l'abonnement de Pascal), pas d'API payante au démarrage
- Voix off : voix automatique gratuite de CapCut
- Montage : CapCut manuel (Pascal le connaît déjà)
- Publication : programmation native TikTok (gratuite)
- Cotes/matchs : source gratuite si disponible (ex. the-odds-api.com, tier gratuit), sinon récupération manuelle quotidienne

**Outils — Phase 2 (automatisation, une fois le format validé)** : Make (orchestration), Claude API (script), ElevenLabs (voix), Shotstack (montage), Publer (publication). Budget alors proche de la version foot (~70-80€/mois), légèrement inférieur car pas de génération d'images IA complexe nécessaire.

La Phase 1 sert à valider que le contenu plaît avant d'investir dans l'automatisation payante.

## Plateformes

1. **Phase 1 — TikTok** : lancement et rodage du système
2. **Phase 2 — Instagram (Reels)** : une fois TikTok stabilisé, republication du même contenu vidéo 9:16 (format compatible tel quel), ajout de l'Agent 5 vers une deuxième plateforme

Instagram n'est pas construit en parallèle de TikTok : on valide d'abord que le contenu et le système fonctionnent sur une seule plateforme avant de dupliquer l'effort.

## Hors périmètre (pour l'instant)

- Toute monétisation (Creator Rewards, sponsoring, affiliation)
- Vente de pronostics ou abonnement VIP
- Génération d'images IA complexes (Kling/Runway) — visuels simples suffisent pour cette niche
- Automatisation complète de la veille (Agent 1) dès le départ — comme pour la version foot, construction progressive agent par agent
