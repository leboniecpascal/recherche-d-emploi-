# HISTORY.md

Journal des sessions. Mis à jour automatiquement par Claude via `/update`.

---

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

