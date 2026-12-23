"""Baixa as fontes do campeonato kosovar (kvx-1), 1991/92 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/kvx-1/):
  ogol   ogol (zerozero, "liga-kosovo"): calendário de cada edição, desde 2016/17 (as de antes vêm vazias). Páginas em
         data/cache/ogol-kvx-1/. Inclui 2026/27 (para saber quem caiu em 2025/26).
  rsssf  RSSSF: campeões (tablesk/kosovochamp.html) e a página de cada temporada (tablesk/kosovo97.html, kosovo00.html ...
         kosovo09.html, kosovo2010.html ... kosovo2026.html). De 1991/92 a 1995/96 não há página.
  wiki   Wikipédia em inglês: artigo de cada temporada ("2007–08 Football Superleague of Kosovo" ... "2025–26 ..."; não
         há artigo antes de 2007/08), com os modelos de tabela, e o artigo da liga ("Football Superleague of Kosovo").
A ESPN (kos.1, kvx.1, xkx.1: HTTP 400) e o football-data não têm a liga kosovar.

Uso: python coleta/kvx-1/baixar.py ogol rsssf wiki
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import (CACHE, DADOS, OGOL_DESDE, TEMPORADAS, WIKI, ogol_competicao, ogol_rotulo, rsssf_nome,  # noqa: E402
                     rsssf_url, wiki_titulo)


def rsssf() -> None:
    d = pegar("https://www.rsssf.org/tablesk/kosovochamp.html", DADOS / "rsssf" / "kosovochamp.html", espera=2.0)
    print(f"rsssf kosovochamp: {len(d or b'')} bytes", flush=True)
    for t in TEMPORADAS:
        if ano_inicio_(t) < 1996:   # (sem página de 1991/92 a 1995/96)
            continue
        d = pegar(rsssf_url(t), DADOS / "rsssf" / f"{rsssf_nome(t)}.html", espera=2.0)
        print(f"rsssf {rsssf_nome(t)}: {len(d or b'')} bytes", flush=True)


def ano_inicio_(t: str) -> int:
    return int(t[:4])


def _modelos(pasta: Path, titulo: str) -> None:
    from wikipedia import wikitexto
    txt = (pasta / f"{titulo}.wiki").read_text(encoding="utf-8")
    padrao = r"\{\{(\d{4}(?:[–-]\d{2,4})? [A-Za-z' .-]+? (?:table|results))\}\}"
    for i, mod in enumerate(dict.fromkeys(re.findall(padrao, txt)), 1):
        arq = pasta / f"{titulo} (tabela {i}).wiki"
        if arq.exists():
            continue
        x = wikitexto("en", f"Template:{mod}", espera=2.0)
        if x:
            arq.write_text(x, encoding="utf-8")
            print(f"wiki Template:{mod}: {len(x)}", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    for titulo in ("Football Superleague of Kosovo",):
        lista = pasta / f"{titulo}.wiki"
        if not lista.exists():
            lista.write_text(wikitexto("en", titulo, espera=2.0), encoding="utf-8")
    for t in WIKI:
        titulo = wiki_titulo(t)
        arq = pasta / f"{titulo}.wiki"
        if not arq.exists():
            txt = wikitexto("en", titulo, espera=2.0)
            if txt is None:
                print(f"wiki: não achei '{titulo}'", flush=True)
                continue
            arq.write_text(txt, encoding="utf-8")
            print(f"wiki {titulo}: {len(txt)}", flush=True)
        _modelos(pasta, titulo)


def ogol(faixa: str | None = None) -> None:
    """faixa "2016-2020": só as temporadas que começam nesses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-kvx-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    # (o ogol às vezes devolve a página de outra competição para /competicao/liga-kosovo, e edicoes() não confere o link
    # canônico: confere pela edição 2025/26, id 203050, e tenta de novo)
    import time
    for tentativa in range(6):
        eds = {"liga-kosovo": dict((n, i) for i, n in edicoes("liga-kosovo", cache))}
        if eds["liga-kosovo"].get("2025/26") == "203050":
            break
        (cache / "competicao_liga-kosovo.html").unlink(missing_ok=True)
        time.sleep(30 * (tentativa + 1))
    else:
        raise SystemExit("ogol: a página da liga-kosovo veio trocada 6 vezes")
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if int(ini) <= int(t[:4]) <= int(fim) and t >= OGOL_DESDE),
                    reverse=True):
        arq = pasta / f"kvx1_{t.replace('/', '-')}.json"
        r = ogol_rotulo(t)
        ed_comp = eds[ogol_competicao(t)]
        if arq.exists() or r not in ed_comp:
            if r not in ed_comp:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(ed_comp[r], int(r[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
