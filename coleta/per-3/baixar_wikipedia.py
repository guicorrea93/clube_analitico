"""Baixa as fontes do 3º nível peruano:
- da RSSSF, para data/coleta/per-3/rsssf/: as páginas da Copa Perú de 2006 a 2009 (copaperu06.html a copaperu09.html; de
  2010 em diante ela está nas páginas anuais da per-1) e o histórico da Copa Perú (perucuphist.html, lista de campeões);
- da Wikipédia em espanhol, para data/coleta/per-3/wikipedia/es_<chave>.txt: "Copa Perú <ano>" (2006-2024, sem 2020),
  "Liga3 2025 (Perú)" e "Liga3 2026 (Perú)" e o artigo "Copa Perú" (es_copa.txt), segunda fonte do campeão e fonte do
  vice.
Os títulos que redirecionam são seguidos e a página de destino é gravada.

Uso: python coleta/per-3/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "per-3"
PASTA = DADOS / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"
PAGINAS = {
    "copa": "Copa Perú",
    **{str(a): f"Copa Perú {a}" for a in range(2006, 2025) if a != 2020},
    "2025": "Liga3 2025 (Perú)", "2026": "Liga3 2026 (Perú)",
}


def baixar(chave: str, titulo: str) -> str | None:
    destino = PASTA / f"es_{chave}.txt"
    for _ in range(3):   # segue até dois redirecionamentos
        b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), destino, espera=1.0)
        if b is None:
            return None
        t = b.decode("utf-8", "ignore")
        m = re.match(r"#(?:REDIRECT|REDIRECCIÓN)\s*\[\[([^\]|#]+)", t, re.I)
        if not m:
            return t
        destino.unlink()
        titulo = m.group(1).strip()
    return None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    if not alvo:
        pegar("https://www.rsssf.org/tablesp/perucuphist.html", DADOS / "rsssf" / "perucuphist.html")
        for a in range(6, 10):
            b = pegar(f"https://www.rsssf.org/tablesc/copaperu{a:02d}.html", DADOS / "rsssf" / f"copaperu{a:02d}.html")
            print(f"copaperu{a:02d}", "404" if b is None else f"{len(b)} bytes", flush=True)
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        t = baixar(chave, titulo)
        print(chave, "404" if t is None else f"{len(t)} bytes", flush=True)
