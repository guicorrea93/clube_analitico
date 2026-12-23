"""Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Gabão, em inglês ("National Foot 1"; "Gabon Championnat
National D1" redireciona para ele), em francês ("Championnat du Gabon de football") e em português ("Campeonato
Gabonês de Futebol"), e os artigos de temporada em inglês que a lista de campeões liga ("2011-12 Gabon Championnat
National D1" ... "2026 Gabon Championnat National D1"), para data/coleta/gab-1/wikipedia/.

A Wikipédia em inglês rotula tudo em duas metades de 2011–12 a 2019–20 (a RSSSF: 2015, 2018, 2019 e 2020 de um ano
só): ROTULO_WIKI leva cada rótulo à temporada do pacote (visto em 22/12/2026).

Uso: python coleta/gab-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
from wikipedia import wikitexto  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "gab-1" / "wikipedia"
LIGA = {"en": "National Foot 1", "fr": "Championnat du Gabon de football", "pt": "Campeonato Gabonês de Futebol"}
# rótulo da Wikipédia em inglês (lista de campeões e artigos de temporada) -> temporada do pacote. Até 1983 a lista em
# inglês desloca os rótulos ("1978–79" é a 1977/78 da RSSSF, "1979" a 1978/79, "1983" a 1982/83; "1985" e "1986" são a
# 1984/85 e a 1985/86); de 1986–87 a 2013–14 os rótulos batem com os da RSSSF; de 2014–15 a 2019–20 as temporadas de um ano
# só da RSSSF vêm em duas metades
ROTULO_WIKI = {"1978–79": "1977/78", "1979": "1978/79", "1980": "1979/80", "1981": "1980/81", "1982": "1981/82",
               "1983": "1982/83", "1983–84": "1983/84", "1985": "1984/85", "1986": "1985/86", "2014–15": "2015",
               "2017–18": "2018", "2018–19": "2019", "2019–20": "2020"}


def arquivo(temporada: str, lingua: str = "en") -> Path:
    return PASTA / f"{lingua}_{temporada.replace('/', '-')}.txt"


def temporada(rot: str) -> str | None:
    """Rótulo da Wikipédia em inglês -> temporada do pacote: ROTULO_WIKI; "2006–07" -> "2006/07"; os anos civis ficam."""
    from edicoes import EDICOES
    temps = {e.temporada for e in EDICOES}
    rot = rot.replace("-", "–").strip()
    if rot in ROTULO_WIKI:
        t = ROTULO_WIKI[rot]
    elif (m := re.fullmatch(r"(\d{4})–(\d{2,4})", rot)):
        t = f"{m.group(1)}/{m.group(2)[-2:]}"
    else:
        t = rot
    return t if t in temps else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for lingua, titulo in LIGA.items():
        if not arquivo("liga", lingua).exists():
            arquivo("liga", lingua).write_text(wikitexto(lingua, titulo) or "", encoding="utf-8")
    liga = arquivo("liga", "en").read_text(encoding="utf-8")
    # links de temporada da lista de campeões ("*[[2013–14 Gabon Championnat National D1|2013–14]]")
    pedidos = {}
    for alvo, rot in re.findall(r"\[\[(\d{4}(?:[–-]\d{2})? Gabon Championnat National D1)\|([^\]]+)\]\]", liga):
        if (t := temporada(rot)):
            pedidos[alvo] = t
    faltam = []
    for alvo, t in sorted(pedidos.items(), key=lambda x: x[1]):
        if arquivo(t).exists():
            continue
        w = wikitexto("en", alvo)
        if w and "#REDIRECT" not in w[:20].upper():
            arquivo(t).write_text(w, encoding="utf-8")
        else:
            faltam.append(t)
    print(len(pedidos), "temporadas ligadas; sem artigo:", faltam)
