"""Baixa da Wikipédia em espanhol o texto-fonte das páginas da 2ª divisão equatoriana para data/coleta/ecu-2/wikipedia/:
"Campeonato Ecuatoriano de Fútbol Serie B <ano>" (1971-2018), "Serie B de Ecuador <ano>" (2019-2025) e "Segunda Categoría
de Ecuador <ano>" (os anos em que a Segunda foi o 2º nível: 1967, 1983-1988) -> es_<chave>.txt (Segunda: es_<ano>-seg.txt).
Página que não existe (404) fica de fora.

Uso: python coleta/ecu-2/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "ecu-2" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"
_B = "Campeonato Ecuatoriano de Fútbol Serie B {}"
_S = "Segunda Categoría de Ecuador {}"
PAGINAS = {**{str(a): _B.format(a) for a in range(1971, 2019)},
           **{str(a): f"Serie B de Ecuador {a}" for a in range(2019, 2026)},
           **{f"{a}-seg": _S.format(a) for a in (1967, 1968, 1969, 1970, 1973, 1983, 1984, 1985, 1986, 1987, 1988)}}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = set(sys.argv[1:])
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        b = pegar(URL.format(t=urllib.parse.quote(titulo.replace(" ", "_"))), PASTA / f"es_{chave}.txt", espera=2.0)
        t = (b or b"").decode("utf-8", "ignore")
        print(chave, "404" if b is None else f"{len(t)}{' REDIRECT ' + t[:60] if t.startswith('#RED') else ''}", end="; ", flush=True)
