"""Exportação dos dados: gera os arquivos baixados pelos botões do site."""
import csv
import json
from pathlib import Path

DATA = Path(__file__).parent / "data"
JSON_FILE = DATA / "report.json"
CSV_FILE = DATA / "report.csv"
FIELDS = ["name", "symbol", "group", "price", "unit", "change_pct", "date", "source", "stale"]
NUMBERS = ("price", "change_pct")


def load_previous():
    try:
        return json.loads(JSON_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def export_json(report):
    JSON_FILE.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")


def export_csv(report):
    # utf-8-sig, ";" e vírgula decimal: abre direto no Excel em português
    with open(CSV_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, FIELDS, delimiter=";", extrasaction="ignore")
        writer.writeheader()
        for metal in report["metals"]:
            writer.writerow({**metal, **{k: str(metal[k]).replace(".", ",") for k in NUMBERS}})


def save(report):
    DATA.mkdir(exist_ok=True)
    export_json(report)
    export_csv(report)
