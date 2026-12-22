"""Baixa as páginas do Campeonato Piauiense da RSSSF Brasil para data/coleta/bra-pi-1/rsssfbrasil/.

picamp.htm (campeões), pitops.htm (artilheiros) e pi{ano}.htm, uma por ano da Federação, 1941-2026 (as ligas de cidade de
1916-1940 não têm página; as que existem: 1955 e 1959, sem link na lista, 1960-1965, 1970, 1971, 1973-1978, 1980, 1981,
1983, 1984, 1986-1991 e 1995-2024; a current.htm liga a de 2026). Página já baixada não é baixada de novo. Página que o
site não tem (404) não existe: não vai ao Internet Archive. Só quando o site não responde vem a cópia do Internet Archive;
as páginas que vieram de lá ficam em rsssfbrasil/origem.json. Página que volta vazia não é gravada.

Em 22/12/2026 o site não respondeu durante a construção: as páginas de ano são as cópias do Internet Archive que a pesquisa
do escopo baixou (descompactadas, quando vieram em gzip), a pitops.htm veio do Internet Archive na construção e a
picamp.htm é a do site, baixada pela pesquisa antes da queda (origem.json). A de 2025 e a de 2026 não têm cópia no Internet
Archive: esses anos vêm do ogol. Reconferir todas com o site quando ele voltar.

Uso: python coleta/bra-pi-1/baixar_rsssf.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum"))
sys.path.insert(0, str(AQUI))
from baixar import pegar  # noqa: E402
from edicoes import PASTA_DADOS, TEMPORADAS, liga_de, pagina_rsssf  # noqa: E402

PASTA = PASTA_DADOS / "rsssfbrasil"
BASE = "https://rsssfbrasil.com/tablesfq/"
ARQUIVO = "https://web.archive.org/web/2026id_/"   # cópia mais nova do Internet Archive, sem a barra dele


FORA_DO_AR = [False]   # depois da 1ª falha do site, direto para a cópia do Internet Archive


def baixar(arq: str, origem: dict) -> bytes | None:
    if (PASTA / arq).exists():
        return (PASTA / arq).read_bytes()
    if not FORA_DO_AR[0]:
        try:
            dados = pegar(BASE + arq, PASTA / arq, espera=2.0, tentativas=2)
            # o site respondeu: sem a página (404), ela não existe; o Internet Archive só quando o site falha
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
    for arq in ["picamp.htm", "pitops.htm", *sorted({pagina_rsssf(t) for t in TEMPORADAS if not liga_de(t)})]:
        dados = baixar(arq, origem)
        if dados is not None and not dados.strip():   # página vazia (no Paraibano, pb1929.htm com 0 bytes): não fica
            (PASTA / arq).unlink(missing_ok=True)
            origem.pop(arq, None)
            dados = None
        print(arq, "sem página" if dados is None else f"{len(dados)} bytes{' (Internet Archive)' if arq in origem else ''}",
              flush=True)
        f_origem.write_text(json.dumps(origem, indent=1, sort_keys=True), encoding="utf-8")
