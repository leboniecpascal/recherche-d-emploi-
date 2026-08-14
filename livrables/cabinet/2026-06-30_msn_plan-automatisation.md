# Plan d'automatisation — MSN (montage mezzanines, cloisons, faux plafonds, racks de rangement)

Document généré sur la base du brief fourni, à ajuster après validation terrain.

---

## Contexte

MSN, prestataire BTP spécialisé dans le montage (mezzanines, cloisons de bureau, faux plafonds, racks de rangement) pour une entreprise donneuse d'ordre qui conçoit les projets. Volume estimé : 5 à 15 chantiers/mois, gérés avec 2 à 5 équipes sur le terrain. Le dirigeant gère seul la coordination administrative (planning, budget, facturation) avec des outils grand public (Gmail, Google Calendar, Excel, WhatsApp, Abby). Contrainte forte exprimée : ne rien complexifier, profil peu à l'aise en informatique.

---

## Process analysé : du dossier de chantier au paiement

| Étape | Description actuelle | Outil | Friction identifiée |
|---|---|---|---|
| 1. Réception dossier | Dossier + plans reçus par mail | Gmail | Tri manuel, pas de centralisation |
| 2. Vérification dispo | Comparaison avec le planning | Google Calendar | Manuel |
| 3. Fixation de la date | Échange avec le client | Téléphone/mail | Relationnel, pas automatisable (à garder humain) |
| 4. Étude budget | Jours, personnel nécessaires | Excel | Ressaisie manuelle depuis le dossier |
| 5. Vérification location matériel | À la charge du client ou budget alloué en interne | Excel (pas de champ dédié) | **Point critique** : pas de suivi systématique, risque d'oubli de réservation ou de facturation |
| 6. Préparation dossier chantier | Impression des plans, envoi au chef d'équipe | Manuel | Le chef d'équipe ne doit pas voir le budget : tri manuel à chaque fois |
| 7. Tri des mails et récap | Lecture quotidienne des mails et du planning | Gmail | Manuel, chronophage |
| 8. Communication équipe | Diffusion planning et consignes | Excel + WhatsApp | Pas de synchro entre les deux outils |
| 9. Fin de chantier | Vidéo + signature bon de réception envoyés au responsable | WhatsApp/mail | Pas de process standard, dépend de la rigueur de l'équipe |
| 10. Facturation | Envoi bon de réception + facture au client | Abby (saisie manuelle) | Pas toujours fait en même temps → retard de facturation |
| 11. Suivi impayés | Relance des factures en retard | Manuel | Pas de suivi automatique des échéances |

---

## Opportunités d'automatisation (priorisées)

### Quick wins (impact fort, effort faible à moyen — à faire en premier)

**1. Champ "location matériel" obligatoire + alerte automatique**
- Outil : migration du planning Excel vers Google Sheets (cohérent avec Gmail/Calendar déjà utilisés) + Make
- Pourquoi cet outil : Google Sheets permet des automatisations simples sans changer d'écosystème, contrairement à Excel local
- Fonctionnement : un champ obligatoire "Location : à la charge du client / budget alloué interne" sur chaque dossier chantier. Si "budget alloué interne" est coché, un rappel automatique est envoyé X jours avant la date du chantier pour penser à réserver la location
- Impact : élimine le risque d'oubli identifié comme point critique par le prestataire lui-même (location non réservée ou non facturée)
- Effort : faible. Pas de montée en compétence nécessaire pour Pascal, scénario Make simple (1 déclencheur + 1 condition + 1 rappel)

**2. Tri des mails par IA + récap des informations importantes**
- Outil : Make + module IA (Claude/GPT) + Gmail
- Fonctionnement : au lieu de simples règles de tri par mot-clé, un scénario Make lit chaque mail entrant, le fait analyser par une IA qui identifie le type (nouveau dossier, relance client, facture, urgent) et en extrait les informations clés (qui, quoi, délai). Le résultat alimente directement le récap quotidien (voir point 4) plutôt qu'un simple étiquetage
- Pourquoi cet outil plutôt que de simples filtres Gmail : un filtre Gmail trie sur des mots-clés fixes, une IA comprend le contenu et peut résumer "ce qui compte aujourd'hui" même si le mail est formulé différemment d'une fois sur l'autre
- Impact : gain de temps quotidien sur le tri, et surtout une vraie visibilité sur les mails prioritaires sans tout relire
- Effort : faible à moyen, pas de montée en compétence nécessaire côté Pascal une fois le scénario configuré

**3. Dossier chantier filtré pour le chef d'équipe (sans budget) + impression automatique**
- Outil : Google Sheets (modèle) + Make + imprimante connectée par email (type HP ePrint, Canon Wireless Printing ou Epson Connect, selon le modèle déjà possédé)
- Fonctionnement : génération automatique d'un PDF "version terrain" (plans + consignes, sans les colonnes budget) dès que le dossier chantier est validé. Le PDF est envoyé automatiquement par mail au chef d'équipe, ET envoyé en même temps à l'adresse email dédiée de l'imprimante du bureau, qui imprime sans aucune action manuelle
- Sur la possibilité de "lancer une impression à distance, même si on n'est pas à côté" : oui, c'est faisable et simple si l'imprimante du bureau/domicile supporte l'impression par email (la quasi-totalité des imprimantes récentes le permettent, à vérifier sur le modèle exact). Le scénario Make envoie le document à l'imprimante comme un email normal, l'impression se lance automatiquement, sans avoir besoin d'être physiquement devant l'appareil ni même connecté à un logiciel
- Si l'imprimante ne supporte pas l'impression par email : alternative possible via un service comme PrintNode, mais cela demande un petit boîtier ou un ordinateur allumé en permanence connecté à l'imprimante, donc plus de contrainte. À ne considérer que si la première option n'est pas possible
- Impact : suppression de la tâche manuelle d'impression et de tri, plans prêts physiquement même en déplacement, réduit le risque qu'une info budget fuite par erreur
- Effort : moyen. Création du modèle une fois, vérification de la compatibilité de l'imprimante, puis automatique à chaque chantier

**4. Récap quotidien par email (mails importants + planning du jour)**
- Outil : Make + Gmail + Google Calendar (s'appuie sur le tri IA du point 2)
- Pourquoi par email d'abord et pas WhatsApp : l'automatisation de messages WhatsApp nécessite une API WhatsApp Business (validation Meta, coût et complexité supplémentaires). Pour rester simple comme demandé, on démarre par un récap email lu sur le téléphone, avec passage à WhatsApp en V2 si le besoin se confirme
- Impact : démarrage de journée plus clair, moins d'oublis, vision immédiate de ce qui est prioritaire
- Effort : faible à moyen

### Projets structurants (impact fort, effort plus élevé — à planifier après les quick wins)

**5. Process standardisé de fin de chantier**
- Outil : Google Form (rempli sur téléphone par le chef d'équipe) + Make
- Fonctionnement : à la fin du chantier, le chef d'équipe remplit un formulaire simple (upload vidéo + photo du bon de réception signé). Cela déclenche automatiquement une notification au prestataire pour qu'il envoie bon de réception et facture ensemble, sans délai
- Impact : réduit le décalage actuel entre fin de chantier et facturation, donc paiement plus rapide
- Effort : moyen. Le point délicat n'est pas technique mais humain : il faudra que les équipes prennent l'habitude de remplir le formulaire systématiquement

**6. Suivi automatique des factures et relances impayés**
- Outil : à vérifier en priorité si Abby propose un export ou une API exploitable (selon l'offre souscrite). Si oui : Make connecte Abby à un Google Sheet de suivi qui détecte les échéances dépassées et déclenche une relance pré-rédigée. Si non : Google Sheet de suivi tenu en parallèle d'Abby, avec le même système de détection et relance automatique
- Impact : moins de factures oubliées, meilleure trésorerie
- Effort : élevé si Abby n'a pas d'API exploitable (implique une double saisie temporaire). **Première action recommandée avant de chiffrer cette automatisation : vérifier les capacités d'export/API d'Abby**

### À écarter pour l'instant (impact incertain, effort élevé)

**7. Extraction automatique des plans/dossiers par IA**
- Idée : analyser automatiquement les plans reçus pour en extraire les infos (surface, type de matériel nécessaire). Techniquement complexe et peu fiable sur des plans variés non standardisés. À ne pas attaquer tant que les automatisations plus simples n'ont pas prouvé leur valeur

---

## Feuille de route suggérée (1 à 3 mois)

**Mois 1**
- Filtres Gmail (immédiat, gratuit)
- Migration planning Excel vers Google Sheets + champ location + alerte automatique
- Vérification des capacités d'export/API d'Abby (appel support Abby)

**Mois 2**
- Dossier chantier filtré automatique pour le chef d'équipe
- Récap quotidien par email

**Mois 2-3**
- Google Form de fin de chantier + notification facturation accélérée
- Suivi factures et relances automatiques (selon résultat de la vérification Abby)

**Phase suivante (si validée)**
- Passage du récap quotidien sur WhatsApp via API WhatsApp Business

---

## Points à valider sur le terrain

- Confirmer le volume réel de chantiers/mois et le nombre d'équipes
- Vérifier le modèle exact de l'imprimante du bureau et sa compatibilité avec l'impression par email
- Vérifier les capacités d'export ou d'API d'Abby avant de chiffrer l'automatisation de la facturation
- Tester l'adhésion des chefs d'équipe au formulaire de fin de chantier (facteur humain, pas seulement technique)
- Budget mensuel à allouer aux outils d'automatisation, à clarifier avec le client avant chiffrage final
