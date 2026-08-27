# Livrables

Ce dossier contient tous les outputs produits par Claude pour Pascal.

## Règle d'or

| Type | Emplacement |
|------|-------------|
| **Inputs** (documents fournis à Claude) | `context/import/` |
| **Outputs** (ce que Claude produit) | `livrables/` |

## Organisation des sous-dossiers

| Dossier | Contenu |
|---------|---------|
| `sites-web/` | Sites internet, landing pages, maquettes HTML/CSS |
| `applications/` | Outils, scripts, automatisations Make/n8n, code |
| `youtube/` | Briefs vidéos, scripts, hooks, calendriers éditoriaux |
| `tiktok/` | Contenus InkRéaliste : scripts, visuels, légendes, hashtags |
| `cabinet/` | Livrables conseil / formation : offres, supports, propositions |
| `ecole/` | Livrables pédagogiques : programmes, fiches, formations |
| `administration/` | Démarches administratives : listes de documents, suivi de dossiers |

## Convention de nommage

```
AAAA-MM-JJ_nom-du-projet_type-de-livrable.ext
```

Exemples :
- `2026-05-19_inkrealiste-lancement_script-tiktok.md`
- `2026-05_landing-page-offre-conseil_v1.html`
- `2026-05_automatisation-prospection_blueprint-make.json`

Règles :
- Dates en préfixe (AAAA-MM ou AAAA-MM-JJ selon la granularité utile)
- Minuscules, tirets à la place des espaces
- Suffixe `_v2`, `_v3` pour les versions successives d'un même livrable
- Suffixe `_FINAL` pour la version validée
