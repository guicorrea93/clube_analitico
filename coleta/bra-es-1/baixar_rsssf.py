"""Baixa as páginas do Campeonato Capixaba da RSSSF Brasil para data/coleta/bra-es-1/rsssfbrasil/.

escamp.htm (campeões), estops.htm (artilheiros) e es{ano}.htm, uma por ano (as 74 páginas que existem no site em
22/12/2026: 1932, 1936, 1940, 1942-1945, 1947, 1948, 1950, 1953, 1954, 1957-1960, 1966, 1969, 1970 e 1972-2026; 2025 e
2026 sem link na lista; 1930 e 1971 estão ligadas na lista, mas o site responde 404). Página já baixada não é baixada de
novo. Página que o site não tem (404) não existe: não vai ao Internet Archive. Só quando o site não responde vem a cópia
do Internet Archive; as páginas que vieram de lá ficam em rsssfbrasil/origem.json. Página que volta vazia não é gravada.

Em 22/12/2026 a pesquisa do escopo baixou as 74 páginas e a lista do site (todas vieram dele; origem.json vazio); em
23/12/2026 a construção copiou essas páginas e baixou estops.htm do site.

Uso: python coleta/bra-es-1/baixar_rsssf.py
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
BASE = "https://rsssfbrasil.com/tablesae/"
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
    for arq in ["escamp.htm", "estops.htm", *sorted({pagina_rsssf(t) for t in TEMPORADAS})]:
        dados = baixar(arq, origem)
        if dados is not None and not dados.strip():   # página vazia (no Paraibano, pb1929.htm com 0 bytes): não fica
            (PASTA / arq).unlink(missing_ok=True)
            origem.pop(arq, None)
            dados = None
        print(arq, "sem página" if dados is None else f"{len(dados)} bytes{' (Internet Archive)' if arq in origem else ''}",
              flush=True)
        f_origem.write_text(json.dumps(origem, indent=1, sort_keys=True), encoding="utf-8")
