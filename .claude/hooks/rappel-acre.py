"""Hook SessionStart : affiche le rappel ACRE tant qu'il n'est pas marqué comme fait."""
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

FICHIER = Path(__file__).resolve().parents[2] / "context" / "rappel-acre.md"


def main():
    if not FICHIER.exists():
        return
    texte = FICHIER.read_text(encoding="utf-8")

    statut = re.search(r"^Statut\s*:\s*(.+)$", texte, re.M)
    statut = statut.group(1).strip() if statut else "inconnu"
    if re.search(r"\b(faite|demandée le|obtenue|accordée)\b", statut, re.I) and "pas" not in statut.lower():
        return  # ACRE réglée, plus de rappel

    debut = re.search(r"^Date de début d'activité\s*:\s*(\d{2}/\d{2}/\d{4})", texte, re.M)
    if debut:
        d = datetime.strptime(debut.group(1), "%d/%m/%Y").date()
        limite = d + timedelta(days=60)
        reste = (limite - date.today()).days
        if reste < 0:
            echeance = f"date limite DÉPASSÉE depuis le {limite:%d/%m/%Y}"
        else:
            echeance = f"date limite le {limite:%d/%m/%Y}, il reste {reste} jours"
    else:
        echeance = "date de début d'activité inconnue, la date limite n'est pas calculable"

    court = f"Rappel ACRE : à demander à l'URSSAF sous 60 jours après le début d'activité ({echeance}). Statut : {statut}."
    contexte = (
        "RAPPEL ACRE, à présenter à Pascal en tout début de ta première réponse de la session, "
        "avec le détail ci-dessous (en français, sans tirets longs). "
        "Si la date de début d'activité est inconnue, demande-la lui et propose de mettre à jour context/rappel-acre.md.\n\n"
        f"Échéance : {echeance}\n\n{texte}"
    )
    print(json.dumps({
        "systemMessage": court,
        "hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": contexte},
    }, ensure_ascii=True))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # ne jamais bloquer l'ouverture de session
        print(json.dumps({"systemMessage": f"Rappel ACRE : erreur du hook ({e})"}, ensure_ascii=True))
    sys.exit(0)
