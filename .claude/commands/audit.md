# /audit

> Active le mode expert audit d'entreprise + plan d'automatisation, via la skill `audit-automatisation`.

---

## Mission

Quand je lance `/audit`, utilise la skill **audit-automatisation** pour :
1. Récupérer les informations sur l'entreprise à auditer (notes données dans le chat, ou document dans `context/import/`)
2. Analyser les process et les frictions
3. Identifier et prioriser les opportunités d'automatisation (Make, Airtable, Notion, IA)
4. Produire les deux livrables : plan d'automatisation technique + proposition commerciale
5. Sauvegarder dans `livrables/cabinet/`

Si je lance `/audit` sans contexte, pose les questions de cadrage prévues dans la skill avant de te lancer dans l'analyse.

---

## Règles

- Suis la structure complète définie dans `.claude/skills/audit-automatisation/SKILL.md`
- Ne jamais sauter la phase de priorisation impact/effort
- Communication en français, pas de tirets longs (em dashes)
