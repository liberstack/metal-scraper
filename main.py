"""Ponto de entrada: coleta todos os metais e exporta o relatório."""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from export import load_previous, save
from scraper_apis import SOURCES, yahoo


def main():
    config = json.loads((Path(__file__).parent / "config.json").read_text(encoding="utf-8"))
    previous = load_previous()
    old = {m["symbol"]: m for m in previous.get("metals", [])}
    metals, ok = [], 0

    for item in config["metals"]:
        try:
            history = SOURCES[item["source"]](item["id"])
            date, price = history[-1]
            before = history[-2][1] if len(history) > 1 else price
            metals.append({**item, "price": price, "date": date, "history": history,
                           "change_pct": round((price / before - 1) * 100, 2), "stale": False})
            ok += 1
            print(f"ok    {item['name']}: {price}")
        except Exception as error:  # uma fonte fora do ar não derruba as outras
            print(f"falha {item['name']}: {error}", file=sys.stderr)
            if item["symbol"] in old:
                metals.append({**old[item["symbol"]], "stale": True})

    if not ok:
        sys.exit("Nenhuma fonte respondeu; relatório anterior mantido.")

    try:
        usd_brl = yahoo(config["fx"])[-1][1]
    except Exception as error:
        print(f"falha câmbio: {error}", file=sys.stderr)
        usd_brl = previous.get("usd_brl")

    save({"updated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
          "usd_brl": usd_brl, "metals": metals})


if __name__ == "__main__":
    main()
