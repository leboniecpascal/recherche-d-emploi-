# /tiktok

> Génère un concept complet de vidéo TikTok pour la chaîne InkRéaliste avec Luna.

---

## Mission

Quand je lance `/tiktok`, produis un package vidéo complet prêt à utiliser dans ReVid IA.

### Étape 1 : Récupérer le brief

Si je lance `/tiktok` sans préciser le sujet, pose ces deux questions :
1. **Le tatouage** : quel motif et quelle zone du corps ? (ex : "rose réaliste sur l'épaule", "tigre sur la cuisse", "constellation sur la nuque")
2. **L'ambiance** : sombre et mystérieuse, lumineuse et dorée, ou tu choisis ?

Si je fournis déjà ces infos dans ma commande, skip les questions et génère directement.

### Étape 2 : Générer le package complet

---

#### BLOC 1 — PROMPT REVID IA

Prompt en anglais, prêt à copier-coller dans ReVid. Toujours basé sur Luna.

```
[PROMPT REVID]
Cinematic short video, hyper-realistic style.
A stunning woman in her late 20s, golden tan skin, long wavy black hair, 
piercing grey-green eyes, confident and magnetic gaze, slender feminine figure.
She is wearing [TENUE ADAPTÉE À LA ZONE TATOUÉE].
[DESCRIPTION PRÉCISE DU TATOUAGE EN ANGLAIS] tattoo in ultra-realistic style, 
sharp focus on the tattoo, every detail visible.
[MOUVEMENT DE CAMÉRA : slow zoom in / pan across / close-up reveal].
Dramatic studio lighting, [FOND SELON AMBIANCE : dark concrete wall / warm golden bokeh / black textured background].
Slow and sensual movement, cinematic color grading, 8k quality.
Duration: 15-20 seconds.
```

#### BLOC 2 — STRUCTURE VIDÉO (13-30 secondes)

**[0-3 sec] HOOK**
Ce que montre la vidéo + texte d'accroche à superposer
Objectif : stopper le scroll en moins de 2 secondes

**[3-20 sec] REVEAL**
Comment le tatouage est révélé, les détails à mettre en valeur

**[20-30 sec] CTA**
Texte final + appel à l'action

#### BLOC 3 — TEXTES À SUPERPOSER (on-screen)

Textes exacts à afficher dans ReVid, avec timing :
- **Hook (0-3 sec)** : [texte court, max 5 mots, impactant]
- **Milieu (10 sec)** : [texte optionnel]
- **Final (25 sec)** : [CTA]

Tous en français. Courts, sans ponctuation excessive.

#### BLOC 4 — LÉGENDE TIKTOK

```
[LÉGENDE]
[Phrase d'accroche percutante]
[1-2 phrases sur le tatouage ou l'ambiance]
[Question ou CTA pour engager les commentaires]
```
Maximum 200 caractères. Emojis intégrés naturellement.

#### BLOC 5 — HASHTAGS

```
[HASHTAGS]
#inkrealiste #tattoo #tatouage #realistictattoo #tattooart 
#inklovers #tattooideas #tattoogirl #bodyart #tatouagefemme
#fyp #pourtoi #foryoupage #viral #trending
#[MOTIF EN FRANÇAIS] #[MOTIF EN ANGLAIS] #[ZONE DU CORPS]
#tattoolovers #realism #tattoorealism #ink #skinart
#tiktokfrance #contenufrancais #inkreel
```
30 hashtags adaptés au motif de la vidéo.

---

### Étape 3 : Sauvegarder

Sauvegarde dans `livrables/tiktok/` :
```
AAAA-MM-JJ_inkrealiste_[motif-court].md
```

---

## Règles

- Luna est toujours le personnage, cohérent avec `context/luna.md`
- Le tatouage est le sujet principal, Luna est le cadre artistique
- Ton : artistique, sensuel, jamais vulgaire (CGU TikTok)
- Prompts ReVid : anglais uniquement
- Légendes et textes on-screen : français uniquement
- Chaque vidéo doit fonctionner SANS son
