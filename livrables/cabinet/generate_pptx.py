from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import copy

# ── Couleurs ──────────────────────────────────────────────────────────────────
BG       = RGBColor(0x04, 0x04, 0x0f)
CYAN     = RGBColor(0x00, 0xf5, 0xff)
PURPLE   = RGBColor(0x9b, 0x59, 0xff)
PINK     = RGBColor(0xff, 0x2d, 0x78)
WHITE    = RGBColor(0xff, 0xff, 0xff)
DIM      = RGBColor(0x4a, 0x55, 0x68)
TEXT     = RGBColor(0xc8, 0xd6, 0xe5)

W = Inches(13.33)
H = Inches(7.5)

prs = Presentation()
prs.slide_width  = W
prs.slide_height = H

blank = prs.slide_layouts[6]  # layout vide


def new_slide():
    slide = prs.slides.add_slide(blank)
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = BG
    return slide


def add_rect(slide, left, top, width, height, fill=None, line_color=None, line_width=Pt(1)):
    shape = slide.shapes.add_shape(1, left, top, width, height)
    shape.line.fill.background()
    if fill:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    else:
        shape.fill.background()
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = line_width
    else:
        shape.line.fill.background()
    return shape


def add_text(slide, text, left, top, width, height,
             font_size=Pt(14), bold=False, color=WHITE,
             align=PP_ALIGN.LEFT, wrap=True):
    txb = slide.shapes.add_textbox(left, top, width, height)
    tf  = txb.text_frame
    tf.word_wrap = wrap
    p   = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size  = font_size
    run.font.bold  = bold
    run.font.color.rgb = color
    run.font.name  = "Calibri"
    return txb


def grid_lines(slide):
    for i in range(0, 14):
        x = Inches(i)
        add_rect(slide, x, 0, Pt(0.5), H, fill=RGBColor(0x0a, 0x0a, 0x20))
    for i in range(0, 8):
        y = Inches(i)
        add_rect(slide, 0, y, W, Pt(0.5), fill=RGBColor(0x0a, 0x0a, 0x20))


def accent_bar(slide, top, height=Inches(0.05)):
    add_rect(slide, 0, top, W, height, fill=CYAN)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 1 — HERO
# ══════════════════════════════════════════════════════════════════════════════
s1 = new_slide()
grid_lines(s1)

# Glow au centre
add_rect(s1, Inches(4.5), Inches(1.5), Inches(4.3), Inches(4.5), fill=RGBColor(0x00, 0x18, 0x1a))

# Tag
add_text(s1, "MÉTHODOLOGIE  ·  V1.0  ·  2026",
         Inches(3.5), Inches(1.4), Inches(6.3), Inches(0.4),
         font_size=Pt(10), color=CYAN, align=PP_ALIGN.CENTER)

# Titre
add_text(s1, "CONDUIRE UN PROJET\nD'AUTOMATISATION & IA\nDE A À Z",
         Inches(1.5), Inches(2.0), Inches(10.3), Inches(2.8),
         font_size=Pt(40), bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# Sous-titre
add_text(s1, "De la découverte client à la passation finale — une méthode terrain pour des projets qui livrent vraiment.",
         Inches(2.5), Inches(4.9), Inches(8.3), Inches(0.8),
         font_size=Pt(14), color=DIM, align=PP_ALIGN.CENTER)

# Pills des phases
phases = ["01 · DÉCOUVERTE", "02 · CADRAGE", "03 · DESIGN",
          "04 · CONSTRUCTION", "05 · TESTS", "06 · FORMATION"]
pill_w = Inches(1.9)
start_x = Inches(0.4)
for i, ph in enumerate(phases):
    x = start_x + i * (pill_w + Inches(0.12))
    add_rect(s1, x, Inches(6.0), pill_w, Inches(0.55),
             line_color=CYAN, line_width=Pt(0.8))
    add_text(s1, ph, x, Inches(6.05), pill_w, Inches(0.45),
             font_size=Pt(8), color=CYAN, align=PP_ALIGN.CENTER)

# Barre cyan bas
accent_bar(s1, Inches(7.35))


# ══════════════════════════════════════════════════════════════════════════════
# Fonction pour slides de phases
# ══════════════════════════════════════════════════════════════════════════════
def phase_slide(num, title, timing, questions, livrables):
    s = new_slide()
    grid_lines(s)
    accent_bar(s, Inches(0))

    # Numéro de phase
    add_text(s, f"// PHASE {num:02d}", Inches(0.5), Inches(0.3), Inches(3), Inches(0.4),
             font_size=Pt(10), color=CYAN)

    # Titre
    add_text(s, title.upper(), Inches(0.5), Inches(0.7), Inches(9), Inches(0.7),
             font_size=Pt(28), bold=True, color=WHITE)

    # Badge timing
    add_rect(s, Inches(10.5), Inches(0.75), Inches(2.5), Inches(0.5),
             line_color=CYAN, line_width=Pt(0.8))
    add_text(s, timing, Inches(10.5), Inches(0.78), Inches(2.5), Inches(0.45),
             font_size=Pt(10), color=CYAN, align=PP_ALIGN.CENTER)

    # Ligne séparatrice
    add_rect(s, Inches(0.5), Inches(1.55), Inches(12.3), Inches(0.02), fill=DIM)

    # Colonne gauche — Questions / Actions
    add_text(s, "QUESTIONS CLÉS" if num <= 2 else "ACTIONS", Inches(0.5), Inches(1.8),
             Inches(5.5), Inches(0.4), font_size=Pt(10), color=PURPLE, bold=True)

    add_rect(s, Inches(0.5), Inches(2.2), Inches(5.8), Inches(4.5),
             line_color=RGBColor(0x1a, 0x1a, 0x3a), line_width=Pt(0.8))
    add_rect(s, Inches(0.5), Inches(2.2), Inches(0.08), Inches(4.5), fill=CYAN)

    q_text = "\n".join(f"›  {q}" for q in questions)
    add_text(s, q_text, Inches(0.7), Inches(2.35), Inches(5.5), Inches(4.2),
             font_size=Pt(12), color=TEXT)

    # Colonne droite — Livrables
    add_text(s, "LIVRABLES", Inches(7.0), Inches(1.8), Inches(5.5), Inches(0.4),
             font_size=Pt(10), color=PURPLE, bold=True)

    add_rect(s, Inches(7.0), Inches(2.2), Inches(5.8), Inches(4.5),
             line_color=RGBColor(0x1a, 0x1a, 0x3a), line_width=Pt(0.8))
    add_rect(s, Inches(7.0), Inches(2.2), Inches(0.08), Inches(4.5), fill=PURPLE)

    l_text = "\n".join(f"✓  {l}" for l in livrables)
    add_text(s, l_text, Inches(7.2), Inches(2.35), Inches(5.5), Inches(4.2),
             font_size=Pt(12), color=TEXT)

    # Footer
    add_text(s, f"PHASE {num:02d} / 06", Inches(0.5), Inches(7.15), Inches(3), Inches(0.3),
             font_size=Pt(9), color=DIM)
    accent_bar(s, Inches(7.35))
    return s


# ══════════════════════════════════════════════════════════════════════════════
# SLIDES 2-7 — Les 6 phases
# ══════════════════════════════════════════════════════════════════════════════
phase_slide(1, "Découverte & Audit", "SEMAINE 1",
    ["Quelles tâches te prennent le plus de temps ?",
     "Qu'est-ce qui se répète et devrait être automatique ?",
     "Quels outils utilises-tu ? Se parlent-ils entre eux ?",
     "Où vivent tes données ? Qui les met à jour ?",
     "C'est quoi le succès pour toi dans 3 mois ?"],
    ["Compte-rendu d'audit (1-2 pages)",
     "Carte des flux actuels (avant / après)",
     "Liste des douleurs priorisées"])

phase_slide(2, "Cadrage & Proposition", "FIN SEMAINE 1",
    ["Ce qui est inclus dans la mission",
     "Ce qui n'est PAS inclus (hors scope)",
     "Architecture de la solution en 1 schéma simple",
     "Gains attendus et risques identifiés",
     "Jalons de paiement définis"],
    ["Proposition commerciale (1-3 pages)",
     "Planning validé par le client",
     "Tarif et conditions acceptés"])

phase_slide(3, "Design de la solution", "SEMAINE 2",
    ["Cartographier le flux cible (schéma visuel)",
     "Choisir les outils (Make, n8n, Claude API...)",
     "Identifier les triggers et les actions",
     "Valider le schéma avec le client avant de construire"],
    ["Schéma du flux validé par le client",
     "Liste des outils et accès nécessaires",
     "Fiche de collecte des accès client"])

phase_slide(4, "Construction & Déploiement", "SEMAINES 2-4",
    ["Récupérer tous les accès en une fois",
     "Avancer par blocs fonctionnels testables",
     "Nommer les scénarios Make clairement",
     "Prévoir un fallback si quelque chose échoue",
     "Documenter en cours de route, pas à la fin"],
    ["Solution déployée en production",
     "Documentation technique complète",
     "Scénarios nommés, logués, monitored"])

phase_slide(5, "Tests & Validation", "SEMAINES 3-4",
    ["Cas nominal : tout se passe bien → ça marche ?",
     "Cas limite : données manquantes, champs vides",
     "Cas d'erreur : outil tiers indisponible",
     "Test utilisateur : client seul, sans toi"],
    ["Rapport de tests (testé / passé / corrigé)",
     "Validation écrite du client",
     "Critères d'acceptation confirmés"])

phase_slide(6, "Formation & Passation", "SEMAINES 4-5",
    ["1h max en visio — montre, fais faire, laisse faire",
     "Enregistre la session avec Loom",
     "Guide utilisateur simple (non technique)",
     "Transférer les propriétés des comptes",
     "Proposer un forfait maintenance mensuel"],
    ["Guide utilisateur final",
     "Enregistrement Loom de la formation",
     "Passation des accès confirmée",
     "(Optionnel) Contrat de maintenance signé"])


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 8 — SYNTHÈSE LIVRABLES
# ══════════════════════════════════════════════════════════════════════════════
s8 = new_slide()
grid_lines(s8)
accent_bar(s8, Inches(0))

add_text(s8, "// 02 — SYNTHÈSE", Inches(0.5), Inches(0.3), Inches(5), Inches(0.4),
         font_size=Pt(10), color=CYAN)
add_text(s8, "CE QUE TU LIVRES À CHAQUE ÉTAPE",
         Inches(0.5), Inches(0.7), Inches(12), Inches(0.7),
         font_size=Pt(26), bold=True, color=WHITE)

cards = [
    ("🔍", "PHASE 1", "Audit + carte des flux\nDouleurs priorisées"),
    ("📋", "PHASE 2", "Proposition commerciale\nPérimètre + planning"),
    ("🗺️", "PHASE 3", "Schéma validé\nListe outils + accès"),
    ("⚙️", "PHASE 4", "Solution déployée\nDocumentation technique"),
    ("✅", "PHASE 5", "Rapport de tests\nValidation client écrite"),
    ("🎓", "PHASE 6", "Guide utilisateur\nLoom + passation accès"),
]

card_w = Inches(2.0)
card_h = Inches(2.4)
for i, (icon, title, body) in enumerate(cards):
    row = i // 3
    col = i % 3
    x = Inches(0.5) + col * Inches(2.15)
    y = Inches(1.8) + row * Inches(2.7)
    add_rect(s8, x, y, card_w, card_h, line_color=CYAN, line_width=Pt(0.8))
    add_rect(s8, x, y, Inches(0.06), card_h, fill=CYAN)
    add_text(s8, icon, x + Inches(0.15), y + Inches(0.1), Inches(0.5), Inches(0.5), font_size=Pt(18), color=WHITE)
    add_text(s8, title, x + Inches(0.15), y + Inches(0.6), card_w - Inches(0.2), Inches(0.4),
             font_size=Pt(10), bold=True, color=CYAN)
    add_text(s8, body, x + Inches(0.15), y + Inches(1.05), card_w - Inches(0.25), Inches(1.2),
             font_size=Pt(11), color=TEXT)

# Colonne droite — règle d'or
add_rect(s8, Inches(6.8), Inches(1.8), Inches(6.0), Inches(5.3),
         line_color=RGBColor(0x1a, 0x1a, 0x3a), line_width=Pt(0.8))
add_rect(s8, Inches(6.8), Inches(1.8), Inches(0.08), Inches(5.3), fill=PURPLE)
add_text(s8, "RÈGLE D'OR", Inches(7.05), Inches(2.0), Inches(5.5), Inches(0.4),
         font_size=Pt(10), bold=True, color=PURPLE)
add_text(s8,
    "Chaque phase a UN livrable.\n\nLe client sait toujours où on en est.\n\nPas de surprise à la livraison finale.",
    Inches(7.05), Inches(2.6), Inches(5.5), Inches(4.0),
    font_size=Pt(14), color=TEXT)

accent_bar(s8, Inches(7.35))


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 9 — TARIFS
# ══════════════════════════════════════════════════════════════════════════════
s9 = new_slide()
grid_lines(s9)
accent_bar(s9, Inches(0))

add_text(s9, "// 03 — COMMERCIAL", Inches(0.5), Inches(0.3), Inches(5), Inches(0.4),
         font_size=Pt(10), color=CYAN)
add_text(s9, "GRILLE TARIFAIRE INDICATIVE",
         Inches(0.5), Inches(0.7), Inches(12), Inches(0.7),
         font_size=Pt(26), bold=True, color=WHITE)
add_text(s9, "Marché PME / indépendants France — point de départ à ajuster selon tes retours terrain.",
         Inches(0.5), Inches(1.4), Inches(12), Inches(0.5),
         font_size=Pt(12), color=DIM)

pricing = [
    ("AUTOMATISATION\nSIMPLE",     "500 → 1 500 €",  "1-3 scénarios Make\nOutils existants",        False),
    ("AUTOMATISATION\nINTERMÉDIAIRE", "1 500 → 4 000 €", "Plusieurs flux\nCRM / Notion intégrés",  True),
    ("IMPLÉMENTATION\nIA",         "2 000 → 6 000 €", "Agent IA\nPrompt engineering",              False),
    ("MAINTENANCE\nMENSUELLE",     "150 → 500 €/mois", "1h/mois\nSurveillance + mises à jour",     False),
]

pw = Inches(3.0)
for i, (title, price, desc, featured) in enumerate(pricing):
    x = Inches(0.3) + i * Inches(3.2)
    y = Inches(2.1)
    border = CYAN if featured else RGBColor(0x1a, 0x1a, 0x3a)
    add_rect(s9, x, y, pw, Inches(4.8), line_color=border, line_width=Pt(1.2 if featured else 0.8))
    if featured:
        add_rect(s9, x, y, pw, Inches(0.08), fill=CYAN)
    add_text(s9, title, x + Inches(0.15), y + Inches(0.2), pw - Inches(0.3), Inches(0.7),
             font_size=Pt(10), bold=True, color=CYAN if featured else DIM, align=PP_ALIGN.CENTER)
    add_text(s9, price, x + Inches(0.1), y + Inches(1.0), pw - Inches(0.2), Inches(0.7),
             font_size=Pt(18), bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(s9, desc, x + Inches(0.15), y + Inches(1.9), pw - Inches(0.3), Inches(1.0),
             font_size=Pt(12), color=TEXT, align=PP_ALIGN.CENTER)

add_text(s9, "Ces fourchettes sont indicatives. Calibre avec tes 3 premiers projets.",
         Inches(0.5), Inches(7.05), Inches(12), Inches(0.35),
         font_size=Pt(10), color=DIM, align=PP_ALIGN.CENTER)
accent_bar(s9, Inches(7.35))


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 10 — ERREURS
# ══════════════════════════════════════════════════════════════════════════════
s10 = new_slide()
grid_lines(s10)
accent_bar(s10, Inches(0))

add_text(s10, "// 04 — RETOURS D'EXPÉRIENCE", Inches(0.5), Inches(0.3), Inches(6), Inches(0.4),
         font_size=Pt(10), color=CYAN)
add_text(s10, "ERREURS À ÉVITER",
         Inches(0.5), Inches(0.7), Inches(12), Inches(0.7),
         font_size=Pt(26), bold=True, color=WHITE)

errors = [
    "Commencer à construire sans valider le schéma avec le client",
    "Demander les accès au fil de l'eau au lieu d'une seule liste",
    "Livrer sans former — le client n'utilise pas et est déçu",
    "Oublier les cas d'erreur — ça plante en production",
    "Ne pas définir le hors-scope — le client revient avec 10 nouvelles demandes",
    "Sous-tarifer par manque de confiance sur ses premières missions",
]

for i, err in enumerate(errors):
    row = i // 2
    col = i % 2
    x = Inches(0.4) + col * Inches(6.5)
    y = Inches(1.9) + row * Inches(1.6)
    add_rect(s10, x, y, Inches(6.1), Inches(1.3),
             line_color=RGBColor(0x3a, 0x08, 0x18), line_width=Pt(0.8))
    add_rect(s10, x, y, Inches(0.08), Inches(1.3), fill=PINK)
    add_text(s10, "✗", x + Inches(0.2), y + Inches(0.1), Inches(0.5), Inches(0.5),
             font_size=Pt(18), bold=True, color=PINK)
    add_text(s10, err, x + Inches(0.7), y + Inches(0.2), Inches(5.2), Inches(1.0),
             font_size=Pt(12), color=TEXT)

accent_bar(s10, Inches(7.35))


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 11 — CONCLUSION
# ══════════════════════════════════════════════════════════════════════════════
s11 = new_slide()
grid_lines(s11)

add_rect(s11, Inches(4.5), Inches(1.5), Inches(4.3), Inches(4.5), fill=RGBColor(0x00, 0x18, 0x1a))

add_text(s11, "LA MÉTHODE EN 6 MOTS",
         Inches(1.5), Inches(1.8), Inches(10.3), Inches(0.6),
         font_size=Pt(14), color=CYAN, align=PP_ALIGN.CENTER)
add_text(s11, "DÉCOUVRIR · CADRER · DESIGNER\nCONSTRUIRE · TESTER · FORMER",
         Inches(1.0), Inches(2.5), Inches(11.3), Inches(2.0),
         font_size=Pt(32), bold=True, color=WHITE, align=PP_ALIGN.CENTER)
add_text(s11, "Chaque projet bien mené est une référence.\nChaque référence est un prochain client.",
         Inches(2.5), Inches(4.8), Inches(8.3), Inches(1.0),
         font_size=Pt(16), color=DIM, align=PP_ALIGN.CENTER)

add_text(s11, "PASCAL  ·  CONSULTANT AUTOMATISATION & IA  ·  2026",
         Inches(2.0), Inches(6.8), Inches(9.3), Inches(0.5),
         font_size=Pt(10), color=RGBColor(0x1a, 0x2a, 0x3a), align=PP_ALIGN.CENTER)

accent_bar(s11, Inches(7.35))


# ══════════════════════════════════════════════════════════════════════════════
# SAUVEGARDE
# ══════════════════════════════════════════════════════════════════════════════
output = r"c:\Users\jenni\Desktop\jarvis-starter-kit\livrables\cabinet\2026-05_methodologie-automatisation-ia.pptx"
prs.save(output)
print(f"OK — {output}")
