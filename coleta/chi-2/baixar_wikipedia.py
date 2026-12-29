"""Baixa da Wikipédia em espanhol o texto-fonte das páginas das temporadas da 2ª divisão chilena (1952 a 2026; os títulos são
os links do historial do artigo "Liga de Ascenso de Chile", que também é baixado, como es_principal.txt) para
data/coleta/chi-2/wikipedia/es_<chave>.txt. Título que redireciona: o download segue o redirecionamento e grava a página
de destino.

São a base dos jogos onde a RSSSF não tem e a segunda fonte do campeão e do vice (a ficha de cada página).

Uso: python coleta/chi-2/baixar_wikipedia.py [chave ...]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "chi-2" / "wikipedia"
URL = "https://es.wikipedia.org/w/index.php?title={t}&action=raw"

_PB = "Primera B de Chile"
PAGINAS = {
    "principal": "Liga de Ascenso de Chile",
    **{str(a): f"Segunda División de Chile {a}" for a in range(1952, 1996)},
    "1996": f"{_PB} 1996",
    "1997-A": "Torneo Apertura 1997 de Primera B (Chile)", "1997-C": "Torneo Clausura 1997 de Primera B (Chile)",
    **{str(a): f"{_PB} {a}" for a in range(1998, 2013)},
    "2013-T": "Torneo Transición (Primera B de Chile) 2013",
    **{f"{a}-{(a + 1) % 100:02d}": f"{_PB} {a}-{(a + 1) % 100:02d}" for a in range(2013, 2017)},
    "2017-T": "Torneo Transición de la Primera B de Chile 2017",
    **{str(a): f"{_PB} {a}" for a in range(2018, 2025)},
    "2025": "Liga de Ascenso de Chile 2025", "2026": "Liga de Ascenso de Chile 2026",
    # CHI2-025 (parte 3b, 25/12/2026): o anexo com as datas da fase regular de 2014-15 (a página da temporada só remete a ele)
    "2014-15-resultados": "Anexo:Primera B de Chile 2014-2015 - Resultados de la Fase Regular",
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
    for chave, titulo in PAGINAS.items():
        if alvo and chave not in alvo:
            continue
        t = baixar(chave, titulo)
        print(chave, "404" if t is None else f"{len(t)} bytes", flush=True)
