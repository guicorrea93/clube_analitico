"""Baixa da Wikipédia em espanhol o texto-fonte das páginas da Copa Bolivia (3º nível boliviano, bol-3) para
data/coleta/bol-3/wikipedia/es_<chave>.txt: "Copa Bolivia <ano>" (2012-2016). Título que redireciona: o download segue e
grava a página de destino.

São a base dos jogos de 2012 (a RSSSF não tem a Copa Bolivia de 2012) e a segunda fonte do campeão e do vice.

Uso: python coleta/bol-3/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "bol-3" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"
PAGINAS: dict[str, list[str]] = {str(a): [f"Copa Bolivia {a}"] for a in range(2012, 2017)}
# artigos de clubes e da competição (parecer de 23/12/2026: BOL3-002, a compra da franquia do Enrique Happ; BOL3-007, o
# formato da Nacional B; D-208, a Copa Bolivia de Ascenso)
PAGINAS.update({"clube_enrique_happ": ["Escuela de Fútbol Enrique Happ"], "clube_real_tropico": ["Real Trópico"],
                "nacional_b_2013-14": ["Campeonato Nacional B 2013-14 (Bolivia)"],
                "copa_bolivia_ascenso": ["Copa Bolivia (Segunda División de Bolivia)"]})


def baixar(chave: str, titulos: list[str]) -> str | None:
    destino = PASTA / f"es_{chave}.txt"
    for titulo in titulos:
        for _ in range(3):   # segue até dois redirecionamentos
            b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), destino, espera=1.0)
            if b is None:
                break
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
    for chave, titulos in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        t = baixar(chave, titulos)
        print(f"{chave}:{'404' if t is None else len(t)}", end="  ", flush=True)
    print()
