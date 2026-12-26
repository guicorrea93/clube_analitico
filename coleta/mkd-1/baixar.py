"""Baixa as fontes do campeonato macedônio (mkd-1), 1992/93 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/mkd-1/):
  ogol   ogol (zerozero, "liga-macedonia"): calendário de cada edição, desde 2005/06 (as de antes vêm vazias). O mesmo
         slug traz as edições da liga da república iugoslava (1946/47, 1951/52 a 1987/88): só as do escopo são
         baixadas. Páginas em data/cache/ogol-mkd-1/. Inclui 2026/27 (para saber quem caiu em 2025/26).
  rsssf  RSSSF: campeões (tablesf/fyromchamp.html), artilheiros (tablesf/fyromtops.html) e a página de cada temporada
         (tablesf/fyrom93.html ... fyrom09.html, fyrom2010.html ... fyrom2019.html, tablesn/nmkd2020.html ... nmkd2026.html).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1992–93 Macedonian First Football League" ...; 1999/00 é
         "1999–2000 ..."), com os modelos de tabela, e o artigo da liga.
  transfermarkt  calendário da 2025/26 (gesamtspielplan, MAZ1): a 2ª fonte da hora dos 4 jogos de 15/03/2026
                 (25/12/2026).
A ESPN ("mkd.1", "mac.1" e "fyr.1" respondem HTTP 400) e o football-data não têm a liga macedônia.
Uso: python coleta/mkd-1/baixar.py ogol rsssf wiki transfermarkt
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

from edicoes import CACHE, DADOS, OGOL_DESDE, TEMPORADAS, ogol_competicao, ogol_rotulo, rsssf_url, wiki_titulo  # noqa: E402


def rsssf() -> None:
    for nome in ("fyromchamp", "fyromtops"):
        d = pegar(f"https://www.rsssf.org/tablesf/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.0)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)
    for url in dict.fromkeys(rsssf_url(t) for t in TEMPORADAS):
        d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.0)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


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
    for titulo in ("Macedonian First Football League",):
        lista = pasta / f"{titulo}.wiki"
        if not lista.exists():
            lista.write_text(wikitexto("en", titulo, espera=2.0), encoding="utf-8")
    for t in TEMPORADAS:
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
    """faixa "2005-2010": só as temporadas que começam nesses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-mkd-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    # (o ogol às vezes devolve a página de outra competição para /competicao/liga-macedonia, e edicoes() não confere o
    # link canônico: confere pela edição 2019/20, id 136308, e tenta de novo)
    import time
    for tentativa in range(6):
        eds = {"liga-macedonia": dict((n, i) for i, n in edicoes("liga-macedonia", cache))}
        if eds["liga-macedonia"].get("2019/20") == "136308":
            break
        (cache / "competicao_liga-macedonia.html").unlink(missing_ok=True)
        time.sleep(30 * (tentativa + 1))
    else:
        raise SystemExit("ogol: a página da liga-macedonia veio trocada 6 vezes")
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    # (só desde 1992/93: as edições antigas do mesmo slug são a liga da república iugoslava, fora do escopo)
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if int(ini) <= int(t[:4]) <= int(fim) and t >= OGOL_DESDE),
                    reverse=True):
        arq = pasta / f"mkd1_{t.replace('/', '-')}.json"
        r = ogol_rotulo(t)
        ed_comp = eds[ogol_competicao(t)]
        if arq.exists() or r not in ed_comp:
            if r not in ed_comp:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(ed_comp[r], int(r[:4]), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


def transfermarkt() -> None:
    """transfermarkt (MAZ1): o calendário da 2025/26 (gesamtspielplan), a 2ª fonte de data e hora para a hora dos 4 jogos de 15/03/2026 que o ogol dá às 10:00
    (25/12/2026). A página fica em data/coleta/mkd-1/transfermarkt/; o importador lê a data e a hora (Europe/Berlin)."""
    url = f"https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/MAZ1?saison_id=2025"
    d = pegar(url, DADOS / "transfermarkt" / "gesamtspielplan_2025.html", espera=3.0)
    print(f"transfermarkt 2025/26: {len(d or b'')} bytes", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
