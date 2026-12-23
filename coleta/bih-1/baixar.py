"""Baixa as fontes do campeonato bósnio (bih-1), 1994/95 a 2025/26.

Fontes (cada uma numa pasta de data/coleta/bih-1/):
  ogol   ogol (zerozero, "liga-bosnia"): calendário de cada edição, desde 2002/03 (2000/01 e 2001/02 vêm vazias; antes,
         não há edição). Páginas em data/cache/ogol-bih-1/. Inclui 2026/27 (para saber quem caiu em 2025/26).
  rsssf  RSSSF: campeões (tablesb/bihchamp.html) e a página de cada temporada (tablesb/bih95.html ... bih09.html,
         bih2010.html ... bih2026.html).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1994–95 First League of Bosnia and Herzegovina" até
         "1999–2000 ...", depois "2000–01 Premier League of Bosnia and Herzegovina"), com os modelos de tabela, e o
         artigo da liga ("Premier League of Bosnia and Herzegovina").
A ESPN ("bih.1" responde HTTP 400) e o football-data não têm a liga bósnia.

Uso: python coleta/bih-1/baixar.py ogol rsssf wiki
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
    for nome in ("bihchamp",):   # (bihtops.html só traz a liga croata: os artilheiros vêm da Wikipédia)
        d = pegar(f"https://www.rsssf.org/tablesb/{nome}.html", DADOS / "rsssf" / f"{nome}.html", espera=2.0)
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
    for titulo in ("Premier League of Bosnia and Herzegovina", "List of Bosnia and Herzegovina football champions"):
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
    """faixa "2002-2010": só as temporadas que começam nesses anos."""
    from ogol import calendario, edicoes
    cache = CACHE / "ogol-bih-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    # (o ogol às vezes devolve a página de outra competição para /competicao/liga-bosnia, e edicoes() não confere o link
    # canônico: confere pela edição 2025/26, id 201525, e tenta de novo)
    import time
    for tentativa in range(6):
        eds = {"liga-bosnia": dict((n, i) for i, n in edicoes("liga-bosnia", cache))}
        if eds["liga-bosnia"].get("2025/26") == "201525":
            break
        (cache / "competicao_liga-bosnia.html").unlink(missing_ok=True)
        time.sleep(30 * (tentativa + 1))
    else:
        raise SystemExit("ogol: a página da liga-bosnia veio trocada 6 vezes")
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2026/27"] if int(ini) <= int(t[:4]) <= int(fim) and t >= OGOL_DESDE),
                    reverse=True):
        arq = pasta / f"bih1_{t.replace('/', '-')}.json"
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
