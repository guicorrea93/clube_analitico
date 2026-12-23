"""Baixa as páginas da Wikipédia em espanhol usadas pela par-supercopa (Supercopa Paraguay): a página-mãe (palmarés) e a de
cada edição jogada ou decidida (2021 a 2025), em data/coleta/par-supercopa/wikipedia/es_<chave>.txt. A de 2026 também é
guardada, só para registrar que ainda não foi jogada (não entra no pacote).

Uso: python coleta/par-supercopa/baixar_wikipedia.py   (baixa de novo só com --forcar)
"""
from __future__ import annotations

import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DESTINO = RAIZ / "data" / "coleta" / "par-supercopa" / "wikipedia"
UA = {"User-Agent": "clube-analitico/1.0 (projeto pessoal; estatisticas de futebol)"}
PAGINAS = {"supercopa": "Supercopa de Paraguay", **{f"supercopa_{a}": f"Supercopa Paraguay {a}" for a in range(2021, 2027)}}


def baixar(forcar: bool = False) -> None:
    DESTINO.mkdir(parents=True, exist_ok=True)
    for chave, titulo in PAGINAS.items():
        arq = DESTINO / f"es_{chave}.txt"
        if arq.exists() and not forcar:
            continue
        url = "https://es.wikipedia.org/w/index.php?" + urllib.parse.urlencode({"title": titulo, "action": "raw"})
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
            arq.write_text(r.read().decode("utf-8"), encoding="utf-8")
        print(f"{arq.name}: {titulo}")
        time.sleep(1.0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    baixar("--forcar" in sys.argv)
