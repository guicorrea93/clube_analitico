"""Baixa as páginas do Campeonato Roraimense da RSSSF Brasil para data/coleta/bra-rr-1/rsssfbrasil/.

rrcamp.htm (campeões) e rr{ano}.htm, uma por ano com página (1953, 1954, 1961, 1970, 1974, 1977, 1978, 1981,
1985, 1986 e 1997-2026); 1995 e 1996 estão na rr199597.htm. Página já baixada não é baixada de novo. Quando o
site não responde, vem a cópia do Internet Archive; as páginas que vieram de lá ficam em
rsssfbrasil/origem.json. Página que volta vazia não é gravada.

Uso: python coleta/bra-rr-1/baixar_rsssf.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum"))
sys.path.insert(0, str(AQUI))
from baixar import pegar  # noqa: E402
from edicoes import PASTA_DADOS, TEMPORADAS, pagina_rsssf  # noqa: E402

PASTA = PASTA_DADOS / "rsssfbrasil"
BASE = "https://rsssfbrasil.com/tablesr/"
ARQUIVO = "https://web.archive.org/web/2026id_/"   # cópia mais nova do Internet Archive, sem a barra dele


FORA_DO_AR = [False]   # depois da 1ª falha do site, direto para a cópia do Internet Archive


def baixar(arq: str, origem: dict) -> bytes | None:
    if (PASTA / arq).exists():
        return (PASTA / arq).read_bytes()
    if not FORA_DO_AR[0]:
        try:
            dados = pegar(BASE + arq, PASTA / arq, espera=2.0, tentativas=2)
            if dados is not None:
                return dados
        except Exception:   # site fora do ar
            FORA_DO_AR[0] = True
    try:
        dados = pegar(ARQUIVO + BASE + arq, PASTA / arq, espera=3.0, tentativas=3)
    except Exception:
        return None
    if dados is not None:
        origem[arq] = "web.archive.org"
    return dados


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    f_origem = PASTA / "origem.json"
    origem = json.loads(f_origem.read_text(encoding="utf-8")) if f_origem.exists() else {}
    # só as temporadas com página (as de SEM_JOGOS e 1983-1984 não têm; 2023 e 2025 são testadas: a lista liga a de 2023
    # e a página de 2024 liga a de 2025)
    from edicoes import SEM_JOGOS
    for arq in ["rrcamp.htm", *sorted({pagina_rsssf(t) for t in TEMPORADAS if t not in SEM_JOGOS and t not in ("1983", "1984")})]:
        dados = baixar(arq, origem)
        if dados is not None and not dados.strip():   # página vazia (no Paraibano, pb1929.htm com 0 bytes): não fica
            (PASTA / arq).unlink(missing_ok=True)
            origem.pop(arq, None)
            dados = None
        print(arq, "sem página" if dados is None else f"{len(dados)} bytes{' (Internet Archive)' if arq in origem else ''}",
              flush=True)
        f_origem.write_text(json.dumps(origem, indent=1, sort_keys=True), encoding="utf-8")
