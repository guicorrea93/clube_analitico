"""Baixa o calendário de cada edição do campeonato do Níger no ogol ("Campeonato do Níger",
ogol.com.br/competicao/campeonato-do-niger/3285) para data/coleta/nig-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2015/16 (ogol.com.br/edicao/campeonato-do-niger-2015-16/99066), guardada em
data/coleta/nig-1/ogol/competicao_nig.html. O menu vai de "1965/66" a "2023" e rotula as temporadas pelo ano do fim
("2017" é a 2016/17; "2023" a 2022/23); o ogol só tem os jogos de 2016/17 a 2022/23, menos a 2019/20 ("Não Disputada")
(visto em 22/12/2026). As páginas de calendário ficam em data/cache/ogol-nig-1/calendario_<ano>_<id>_p<n>.html (o agente
1 tira os caches do git).

O ogol devolve muitas vezes a página de outra competição pelo endereço "/edicao/-/<id>": as páginas são pedidas pelo
endereço com o nome da edição (SLUGS), conferidas (título "Calendário" e link do calendário da mesma edição) e, quando
vem a página errada, apagadas e pedidas de novo depois de uma pausa. O comum (ogol.calendario) lê as páginas guardadas.

Uso: python coleta/nig-1/baixar_ogol.py [ano ...]
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402
from ogol import BASE, calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "nig-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-nig-1"
# as edições com jogos (rótulo do ogol = o ano do fim da temporada) e o nome de cada uma no endereço
SLUGS = {"2017": "ligue-1-2017", "2018": "ligue-1-2018", "2019": "superligue-2019", "2021": "superligue-2021",
         "2022": "superligue-2022", "2023": "superligue-2022-23"}


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, nome no menu, ano do fim)] das edições com jogos (SLUGS)."""
    arq = PASTA / "competicao_nig.html"
    for tentativa in range(5):
        t = (pegar("https://www.ogol.com.br/edicao/campeonato-do-niger-2015-16/99066", arq) or b"").decode(
            "utf-8", "ignore")
        if re.search(r'<option value="99066"', t):
            break
        arq.unlink(missing_ok=True)   # página de outra competição: pede de novo
        time.sleep(15 * (tentativa + 1))
    sel = next(s for s in re.findall(r"<select\b.*?</select>", t, flags=re.S) if 'value="99066"' in s)
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        if nome in SLUGS:
            saida.append((int(i), nome, int(nome)))
    return saida


def _certa(t: bytes | None, ed: int) -> bool:
    return bool(t) and b"<title>Calend" in t and bool(re.search(rb'href="/edicao/[^"/]*/' + str(ed).encode() +
                                                                rb'/calendario', t))


def guardar_paginas(ed: int, slug: str, prefixo: str) -> None:
    """Pede as páginas do calendário pelo endereço com o nome da edição e guarda as certas no cache (até a página que não
    traz jogo novo, que o comum também lê)."""
    vistos: set[str] = set()
    for pagina in range(1, 60):
        arq = CACHE / f"{prefixo}_{ed}_p{pagina}.html"
        for tentativa in range(6):
            t = pegar(f"{BASE}/edicao/{slug}/{ed}/calendario?page={pagina}", arq, espera=2.5)
            if _certa(t, ed):
                break
            arq.unlink(missing_ok=True)
            time.sleep(15 * (tentativa + 1))
        else:
            print(f"AVISO: ogol não devolveu o calendário da edição {ed}, página {pagina}", flush=True)
            return
        ids = set(re.findall(rb'href="/jogo/\d{4}-\d{2}-\d{2}-[^"]+/(\d+)"', t))
        if not ids - vistos:
            return
        vistos |= ids


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": a - 1} for i, n, a in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    anos = {int(a) for a in sys.argv[1:]}
    for i, nome, ano in lista:
        if anos and ano not in anos:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        guardar_paginas(i, SLUGS[nome], f"calendario_{ano}")
        js = calendario(i, CACHE, f"calendario_{ano}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{ano} {nome} ({i}): {len(js)} jogos", flush=True)
