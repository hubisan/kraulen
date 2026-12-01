"""Erzeugt Typst-Daten aus dem Org-Trainingsplan."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
source = (root / "naechstes-training.org").read_text(encoding="utf-8")
title = re.search(r"^#\+title:\s*(.+)$", source, re.M).group(1)

def section(name):
    match = re.search(r"^\* " + re.escape(name) + r"\s*\n(.*?)(?=^\* |\Z)", source, re.M | re.S)
    if not match:
        raise ValueError(f"Abschnitt fehlt: {name}")
    return match.group(1).strip()

rows = []
for line in section("Ablauf").splitlines():
    if not line.startswith("|") or line.startswith("|-"):
        continue
    cells = [s.strip() for s in line.strip("|").split("|")]
    if cells[0] == "Min.":
        continue
    if len(cells) != 4:
        raise ValueError("Vier Spalten erwartet")
    cells = [re.sub(r"\[\[[^\]]+\]\[([^\]]+)\]\]", r"\1", s) for s in cells]
    rows.append(cells)
if not rows or any(int(r[0]) <= 0 for r in rows) or sum(int(r[0]) for r in rows) > 60:
    raise ValueError("Ungültiges Zeitbudget")
data = dict(titel=title, ziel=section("Ziel"), zeilen=rows,
            anpassung=section("Anpassung"), erfolg=section("Erfolgskriterien"))
(root / "druck" / "trainingsdaten.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
