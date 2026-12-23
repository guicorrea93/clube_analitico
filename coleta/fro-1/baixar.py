"""Baixa as fontes do campeonato das Ilhas Faroé (fro-1), 1942 a 2026.

Fontes (cada uma numa pasta de data/coleta/fro-1/):
  ogol   ogol (zerozero, "liga-ilhas-faroe"): calendário de cada edição desde 2005 (as de antes vêm vazias ou com poucos
         jogos). Páginas em data/cache/ogol-fro-1/. O ogol troca a página da competição por outra (AF Lisboa Juniores,
         Bremen...): a lista de edições só vale com o canonical da própria competição.
  rsssf  RSSSF (tablesf): campeões (farchamp.html), tabelas finais de 1942 a 1999 e os jogos de 1942 a 1946
         (farhist.html), artilheiros (fartops.html) e a página de cada temporada desde 1947 (far47.html ... far09.html,
         far2010.html ...).
  wiki   Wikipédia em inglês: artigo de cada temporada ("1942 Meistaradeildin" até 1975, "1976 1. deild" até 2004,
         "2005 Faroe Islands Premier League" desde 2005) e o artigo da liga ("Faroe Islands Premier League").
A ESPN ("fro.1" responde 400) e o football-data não têm a liga; o faroesoccer.com (a base da federação) bloqueia o acesso.

Uso: python coleta/fro-1/baixar.py ogol rsssf wiki
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import (CACHE, DADOS, OGOL_COM_JOGOS, OGOL_COMPETICAO, TEMPORADAS, ogol_rotulo, rsssf_url,  # noqa: E402
                     wiki_titulo)


def rsssf() -> None:
    for n in ("farchamp", "farhist", "fartops"):
        d = pegar(f"https://www.rsssf.org/tablesf/{n}.html", DADOS / "rsssf" / f"{n}.html", espera=2.5)
        print(f"rsssf {n}: {len(d or b'')} bytes", flush=True)
    for t in TEMPORADAS:
        url = rsssf_url(t)
        if not url:
            continue
        d = pegar(url, DADOS / "rsssf" / url.rsplit("/", 1)[1], espera=2.5)
        print(f"rsssf {url.rsplit('/', 1)[1]}: {len(d or b'')} bytes", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)

    def pedir(titulo: str) -> str | None:
        for tentativa in range(6):   # (o 429 que passa do wikitexto: espera 60 a 120 s e tenta de novo)
            try:
                return wikitexto("en", titulo, espera=3.0)
            except Exception as e:   # noqa: BLE001
                print(f"wiki {titulo}: {e}; espero", flush=True)
                time.sleep(60 + 20 * tentativa)
        return None
    lista = pasta / "Faroe Islands Premier League.wiki"
    if not lista.exists():
        lista.write_text(pedir("Faroe Islands Premier League"), encoding="utf-8")
    for t in TEMPORADAS:
        titulo = wiki_titulo(t)
        arq = pasta / f"{titulo}.wiki"
        if arq.exists():
            continue
        txt = pedir(titulo)
        if txt is None:
            print(f"wiki: não achei '{titulo}'", flush=True)
            continue
        arq.write_text(txt, encoding="utf-8")
        print(f"wiki {titulo}: {len(txt)}", flush=True)


def edicoes_ogol(cache: Path) -> list[tuple[str, str]]:
    """O seletor de edições da página da competição, só com o canonical dela (o ogol devolve outras competições)."""
    from ogol import edicoes
    arq = cache / f"competicao_{OGOL_COMPETICAO}.html"
    for tentativa in range(8):
        if arq.exists():
            t = arq.read_text(encoding="utf-8", errors="ignore")
            m = re.search(r'<link rel="canonical" href="([^"]+)"', t)
            if m and m.group(1).endswith(f"/competicao/{OGOL_COMPETICAO}"):
                return edicoes(OGOL_COMPETICAO, cache)
            arq.unlink()
            time.sleep(20 * (tentativa + 1))
        pegar(f"https://www.ogol.com.br/competicao/{OGOL_COMPETICAO}", arq, espera=3.0)
    raise SystemExit("ogol: a página da competição veio trocada 8 vezes")


def ogol(faixa: str | None = None) -> None:
    """faixa "2005-2010": só as temporadas desses anos."""
    from ogol import calendario
    cache = CACHE / "ogol-fro-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = dict((n, i) for i, n in edicoes_ogol(cache))
    (pasta / "edicoes.json").write_text(json.dumps(eds, indent=0, ensure_ascii=False), encoding="utf-8")
    ini, _, fim = (faixa or "0-9999").partition("-")
    for t in sorted((t for t in TEMPORADAS + ["2027"] if t in OGOL_COM_JOGOS and int(ini) <= int(t) <= int(fim)),
                    reverse=True):
        arq = pasta / f"fro1_{t}.json"
        r = ogol_rotulo(t)
        if arq.exists() or r not in eds:
            if r not in eds:
                print(f"ogol: sem a edição {r}", flush=True)
            continue
        js = calendario(eds[r], int(r), cache)
        arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print(f"ogol {t}: {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        nome, _, arg = nome.partition("=")
        globals()[nome](*([arg] if arg else []))
