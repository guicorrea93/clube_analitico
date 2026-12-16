"""Baixa da Wikipédia em espanhol o texto-fonte das páginas das temporadas da 2ª divisão boliviana para
data/coleta/bol-2/wikipedia/es_<chave>.txt: "Copa Simón Bolívar <ano> (Bolivia)" (1989-2010, 2016-17 a 2026) e a Nacional B
(2011-12 a 2015-16, vários títulos tentados). Título que redireciona: o download segue e grava a página de destino.

São a base dos jogos onde a RSSSF só tem as tabelas ou a final e a segunda fonte do campeão e do vice.

Uso: python coleta/bol-2/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "bol-2" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"
_CSB = "Copa Simón Bolívar {} (Bolivia)"
PAGINAS: dict[str, list[str]] = {
    **{str(a): [_CSB.format(a)] for a in range(1989, 2011)},
    **{f"{a}-{(a + 1) % 100:02d}": [f"Nacional B {a}-{(a + 1) % 100:02d} (Bolivia)", f"Nacional B {a}-{(a + 1) % 100:02d}",
                                     f"Torneo Nacional B {a}-{(a + 1) % 100:02d}",
                                     f"Simón Bolívar Nacional B {a}-{(a + 1) % 100:02d}"] for a in range(2011, 2016)},
    "2016-17": [_CSB.format("2016-17")],
    **{str(a): [_CSB.format(a)] for a in range(2017, 2027)},
}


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
