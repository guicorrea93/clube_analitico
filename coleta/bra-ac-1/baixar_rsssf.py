"""Baixa as páginas do Campeonato Acreano da RSSSF Brasil para data/coleta/bra-ac-1/rsssfbrasil/.

accamp.htm (campeões), actops.htm (artilheiros) e ac{ano}.htm, uma por ano (as páginas que existem no site em
22/12/2026: 1921, 1930, 1946-1949, 1951, 1957, 1973, 1976, 1978, 1980, 1984, 1988-2024 e 2026; 1948, 1949, 1951 e 1988 sem
link na lista). Página já baixada não é baixada de novo. Página que o site não tem (404) não existe: não vai ao Internet
Archive. Só quando o site não responde vem a cópia do Internet Archive; as páginas que vieram de lá ficam em
rsssfbrasil/origem.json. Página que volta vazia não é gravada.

Em 22/12/2026 o site respondia e caía de novo: accamp.htm, actops.htm e as páginas de 1921, 1930, 1946-1949, 1951, 1957
e 2026 vieram dele; as de 1973, 1976, 1978, 1980, 1984 e 1988-2024 (42) são as cópias do Internet Archive (origem.json; a
de 1992 é a captura de 07/12/2023, porque a mais nova é a tela "Bot Verification"). Trocar pelas do site quando ele voltar
(mover as de origem.json para fora e rodar de novo).

Uso: python coleta/bra-ac-1/baixar_rsssf.py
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
    for arq in ["accamp.htm", "actops.htm", *sorted({pagina_rsssf(t) for t in TEMPORADAS})]:
        dados = baixar(arq, origem)
        if dados is not None and not dados.strip():   # página vazia (no Paraibano, pb1929.htm com 0 bytes): não fica
            (PASTA / arq).unlink(missing_ok=True)
            origem.pop(arq, None)
            dados = None
        print(arq, "sem página" if dados is None else f"{len(dados)} bytes{' (Internet Archive)' if arq in origem else ''}",
              flush=True)
        f_origem.write_text(json.dumps(origem, indent=1, sort_keys=True), encoding="utf-8")
