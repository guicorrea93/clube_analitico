"""Baixa a ficha de cada jogo do ogol (https://www.ogol.com.br/jogo/...) da liga iraniana, para os autores dos gols
(pendência de fonte 3, 25/12/2026). Só os jogos com gol (o 0-0 não tem autor). Cache comprimido em
data/cache/ogol-ficha-irn-1/<id>.html.gz (fora do git).

Cobertura (amostra de 25/12/2026): o ogol tem os autores de 2012/13 em diante e em parte de 2009/10; de 2006/07 a
2008/09 e em 2010/11 e 2011/12 a ficha vem sem os gols.

Uso: python coleta/irn-1/baixar_fichas_ogol.py [fim ...]   (fim = ano em que a temporada termina)
"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
OGOL = RAIZ / "data" / "coleta" / "irn-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-ficha-irn-1"
ANOS = [2010] + list(range(2013, 2027))


def arquivo(id_ogol: str) -> Path:
    return CACHE / f"{id_ogol}.html.gz"


def ficha(id_ogol: str) -> str | None:
    """O HTML da ficha guardada (None se não foi baixada)."""
    a = arquivo(id_ogol)
    return gzip.decompress(a.read_bytes()).decode("utf-8", "replace") if a.exists() else None


def baixar(fim: int) -> tuple[int, int]:
    novos = tem = 0
    for o in json.loads((OGOL / f"{fim}.json").read_text(encoding="utf-8")):
        if not o.get("url") or not ((o.get("gols_mandante") or 0) + (o.get("gols_visitante") or 0)):
            continue
        a = arquivo(o["id"])
        if a.exists():
            tem += 1
            continue
        b = pegar(o["url"], None, espera=1.5)
        if b is None:
            continue
        CACHE.mkdir(parents=True, exist_ok=True)
        a.write_bytes(gzip.compress(b))
        novos += 1
    return novos, tem


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for fim in [int(a) for a in sys.argv[1:]] or ANOS:
        print(fim, "novos %d, já tinha %d" % baixar(fim), flush=True)
