# Scénario Make — Récap mails 2x/jour (module Temps — Evolias Partners)

Scénario "flagship" du module Temps : standardisable, industrialisable, un seul squelette technique pour tous les clients (industrie, négoce, services), seule la config de catégories change.

---

## Vue d'ensemble

| | |
|---|---|
| **Déclencheur** | Scheduler, 2x/jour (ex. 8h00 et 14h00, Europe/Paris) |
| **Volume IA** | 1 seul appel par exécution (lot de mails), pas 1 par mail |
| **Outils** | Gmail, Google Sheets, module IA (Claude/GPT), Make |
| **Objectif coût** | Réduire les appels IA et les opérations Make au minimum tout en garantissant qu'aucun mail n'est perdu ni traité deux fois |

---

## Étapes détaillées

### 1. Scheduler
Déclenche le scénario à heure fixe, 2x/jour. Timezone à fixer explicitement (Europe/Paris) pour éviter les décalages heure d'été/hiver.

### 2. Google Sheets — Get a Cell
Lit la cellule "Dernier passage" (feuille "Config scénario"), qui contient l'horodatage de fin du run précédent.
**Pourquoi cette étape et pas juste "mails des 6 dernières heures" en dur** : un scénario qui tourne en retard (bug Make, maintenance, exécution manuelle) ne doit ni perdre de mails ni les traiter en double. L'horodatage réel du dernier passage réussi est la seule référence fiable.

### 3. Gmail — Search Emails
Requête : `after:{{2.valeur_dernier_passage}} -label:Traité-IA`
Récupère tous les mails reçus depuis le dernier passage, en excluant ceux déjà marqués comme traités (sécurité redondante avec l'horodatage, voir section erreurs).

### 4. Router — Aucun mail trouvé ?
Si 0 résultat : le scénario s'arrête proprement ici (pas d'appel IA inutile, pas de mail de récap vide envoyé). Sinon, on continue.

### 5. Array Aggregator
Regroupe tous les mails du lot (expéditeur, objet, corps tronqué à ~500 caractères, ID mail) en un seul texte structuré, pour ne faire qu'un seul appel IA.

### 6. Module IA — Create a Message (Claude ou GPT)
Un seul appel avec le lot complet. Prompt type :

> "Tu es un assistant pour un dirigeant de PME. Voici une liste de mails reçus. Pour chacun, réponds en JSON avec : id_mail, categorie (parmi : [liste configurable par client]), urgence (haute/normale), resume (1 phrase). Réponds uniquement avec un tableau JSON valide, sans texte autour."

**Point de vigilance coût** : si le lot dépasse un seuil (ex. 50 mails), le Router en amont scinde en plusieurs lots de 50 plutôt qu'un envoi unique risquant de dépasser la limite de tokens du modèle.

### 7. JSON — Parse JSON
Transforme la réponse texte de l'IA en tableau exploitable (id_mail, categorie, urgence, resume).

### 8. Array Sort
Trie le tableau : urgence "haute" en premier, puis par catégorie.

### 9. Text Aggregator
Compose le corps de l'email récap à partir du tableau trié.

### 10. Gmail — Send an Email
Envoie le récap au dirigeant. Objet : "Récap [matin/après-midi] du {{date}}".

### 11. Gmail — Add Label
Applique le label "Traité-IA" à chaque mail du lot traité (sécurité redondance, voir ci-dessous).

### 12. Google Sheets — Update a Cell
Met à jour "Dernier passage" avec l'horodatage de ce run, uniquement si toutes les étapes précédentes ont réussi (voir gestion des erreurs).

---

## Gestion des erreurs

C'est la partie qui distingue un scénario "démo" d'un scénario livrable à un client qui ne surveillera pas Make au quotidien.

### Principe général
Un scénario qui échoue silencieusement est pire qu'un scénario qui n'existe pas : le dirigeant croit être informé et ne l'est plus. Chaque point de rupture possible doit soit se rattraper automatiquement, soit prévenir quelqu'un.

### Étape 3 (Gmail Search) — panne ou quota API Gmail
**Erreur possible** : Gmail API temporairement indisponible ou quota atteint.
**Traitement** : gestionnaire d'erreur "Break" sur ce module. Make retente automatiquement l'exécution complète au prochain cycle programmé (le scénario n'avance pas, mais rien n'est perdu ni doublonné puisque l'horodatage "Dernier passage" n'a pas été mis à jour).

### Étape 6 (module IA) — le point le plus fragile
**Erreurs possibles** : timeout, rate limit, coût/quota API dépassé.
**Traitement** : gestionnaire d'erreur "Break" avec un nombre de tentatives limité (2-3), espacées de quelques minutes via un module Repeater/Sleep sur une route d'erreur dédiée. Si toutes les tentatives échouent, le scénario s'arrête sans mettre à jour "Dernier passage" : les mails seront repris intégralement au passage suivant, aucune perte.

**Erreur possible secondaire** : l'IA répond, mais pas en JSON valide (le module Parse JSON de l'étape 7 échoue).
**Traitement** : gestionnaire d'erreur "Resume" sur le Parse JSON, avec une valeur de repli = les mails bruts (expéditeur + objet, sans tri ni résumé). Le récap part quand même, moins bien formaté, mais le dirigeant reçoit l'information plutôt que rien. Ce cas doit aussi écrire une ligne dans le Sheet "Log erreurs" pour que Pascal soit alerté qu'un ajustement de prompt est peut-être nécessaire.

### Étape 10 (envoi du récap) — échec d'envoi
**Traitement** : gestionnaire d'erreur "Break" avec 1 nouvelle tentative après quelques minutes. Si l'échec persiste, écriture dans le Sheet "Log erreurs" (Gmail étant hors service, il n'y a de toute façon pas de canal de secours réaliste sans complexifier inutilement le scénario).

### Étapes 11-12 (label + mise à jour horodatage) — cohérence transactionnelle
**Règle stricte** : l'horodatage "Dernier passage" ne doit être mis à jour QUE si l'envoi du récap (étape 10) a réussi. Sinon, un échec après l'envoi laisserait croire que tout s'est bien passé alors que l'horodatage ne serait pas à jour pour le prochain run (risque de doublons). Le label "Traité-IA" sert de garde-fou supplémentaire indépendant de l'horodatage.

### Sheet "Log erreurs" (transverse)
Chaque gestionnaire d'erreur ci-dessus écrit une ligne : date, module en erreur, message d'erreur, action prise (retry / fallback / arrêt). Permet à Pascal de vérifier une fois par semaine que tout tourne bien sans avoir à surveiller Make en continu.

### Filet de sécurité Make natif
Activer l'option native de Make "Notifier en cas d'erreur" au niveau du scénario (envoi automatique d'un email à Pascal si un module échoue sans gestionnaire dédié). Sert de dernier filet si un cas d'erreur non prévu apparaît.

---

## Connexions nécessaires
Gmail, Google Sheets, module IA (Claude ou OpenAI)

## Pré-requis avant montage
- Créer la feuille "Config scénario" avec la cellule "Dernier passage" initialisée à la date de mise en service
- Créer le label Gmail "Traité-IA"
- Définir avec le client la liste des catégories de tri (seule variable entre secteurs)
- Créer la feuille "Log erreurs" (colonnes : date, module, erreur, action)
- Fixer le seuil de découpage en lots (ex. 50 mails) selon le volume réel du client

## Estimation opérations Make (ordre de grandeur)
- 2 exécutions/jour x ~10-12 modules = ~20-24 opérations/jour en fonctionnement normal
- +1 appel IA par exécution (2/jour), indépendamment du nombre de mails dans le lot
