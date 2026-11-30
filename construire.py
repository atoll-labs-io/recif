# Writes index.html from modele.html and souhaits.json: the page stays plain HTML, with no script to run.
# Usage: python3 construire.py
import html
import json
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
data = json.loads((HERE / "souhaits.json").read_text())


def euros(n):
    return f"{n:,.0f}".replace(",", " ") + " €"


items = []
for s in data["souhaits"]:
    nom, pour = html.escape(s["nom"]), html.escape(s["pour"])
    if s["objectif"]:
        pct = min(100, round(100 * s["recu"] / s["objectif"]))
        jauge = (
            f'<div class="jauge" role="img" aria-label="{pct} % financé"><span style="width:{pct}%"></span></div>'
            f'<p class="montant">{euros(s["recu"])} sur {euros(s["objectif"])}</p>'
        )
    else:
        jauge = '<p class="montant">Prix en cours de choix</p>'
    items.append(f'<li class="souhait"><h3>{nom}</h3><p>{pour}</p>{jauge}</li>')

maj = date.fromisoformat(data["maj"]).strftime("%d/%m/%Y")
page = (HERE / "modele.html").read_text().replace("{{SOUHAITS}}", "\n    ".join(items)).replace("{{MAJ}}", maj)
(HERE / "index.html").write_text(page)
print("index.html")
