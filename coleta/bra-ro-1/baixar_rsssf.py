"""Baixa as páginas do Campeonato Rondoniense da RSSSF Brasil para data/coleta/bra-ro-1/rsssfbrasil/.

rocamp.htm (campeões), rotops.htm (artilheiros) e ro{ano}.htm, uma por ano (as páginas que existem no site em
22/12/2026: 1946, 1951, 1954, 1955, 1973, 1975, 1976, 1985, 1986, 1991-2024 e 2026). Página já baixada não é baixada de
novo. Página que o site não tem (404) não existe: não vai ao Internet Archive. Só quando o site não responde vem a cópia
do Internet Archive; as páginas que vieram de lá ficam em rsssfbrasil/origem.json. Página que volta vazia não é gravada.

Em 22/12/2026 o site parou de responder no começo da construção e voltou depois: as páginas vieram dele, menos a
ro1998.htm e a ro1999.htm, que no site (e nas cópias de 2025 do Internet Archive) são o "Rondônia - Feminino": ficam as
cópias antigas do masculino (origem.json). As cópias do Internet Archive em gzip ou em UTF-16 foram gravadas
descompactadas e em UTF-8 (o leitor comum lê UTF-8 ou latin-1).

Uso: python coleta/bra-ro-1/baixar_rsssf.py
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
    for arq in ["rocamp.htm", "rotops.htm", *sorted({pagina_rsssf(t) for t in TEMPORADAS})]:
        dados = baixar(arq, origem)
        if dados is not None and not dados.strip():   # página vazia (no Paraibano, pb1929.htm com 0 bytes): não fica
            (PASTA / arq).unlink(missing_ok=True)
            origem.pop(arq, None)
            dados = None
        print(arq, "sem página" if dados is None else f"{len(dados)} bytes{' (Internet Archive)' if arq in origem else ''}",
              flush=True)
        f_origem.write_text(json.dumps(origem, indent=1, sort_keys=True), encoding="utf-8")
