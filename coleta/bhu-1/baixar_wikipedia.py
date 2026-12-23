"""Baixa da Wikipédia em inglês, para data/coleta/bhu-1/wikipedia/:
- o artigo da liga ("Bhutan Premier League", en_bhutan_premier_league.txt: a história, os campeões e os links das
  temporadas) e o da antiga liga de Thimphu ("Thimphu League", en_thimphu_league.txt: a A-Division);
- o artigo de cada temporada (temporadas/<temporada>.txt: "2019.txt", "2012-13.txt"), pelos links dos dois artigos
  ("2019 Bhutan Premier League", "2013 Bhutan National League", "2012 Bhutan A-Division"...). Quando o mesmo ano tem
  mais de um artigo (a liga nacional e a de Thimphu), o nome do arquivo leva o sufixo da liga ("2013-thimphu.txt");
- com --clubes, os artigos dos clubes citados nas tabelas das temporadas (clubes/). Redirecionamento é seguido.

Uso: python coleta/bhu-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "bhu-1" / "wikipedia"
PAGINAS = {"en_bhutan_premier_league": "Bhutan Premier League", "en_thimphu_league": "Thimphu League",
           "en_football_in_bhutan": "Football in Bhutan"}
# artigos de temporada que os artigos da liga não ligam (preenchido depois de ver os artigos, se faltar algum)
TEMPORADAS_EXTRA: dict[str, str] = {}


def baixar(titulo: str, destino: Path, saltos: int = 3, lingua: str = "en") -> int | None:
    url = f"https://{lingua}.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1, lingua)
    return len(b)


def temporadas() -> dict[str, str]:
    """{"2019": título do artigo} pelos links dos artigos da liga (a liga nacional; a de Thimphu com sufixo)."""
    t = "".join((PASTA / f"{n}.txt").read_text(encoding="utf-8") for n in PAGINAS if (PASTA / f"{n}.txt").exists())
    saida = dict(TEMPORADAS_EXTRA)
    padrao = (r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:Bhutan(?:ese)? (?:Premier League|National League|A-Division|"
              r"A Division)|Thimphu League|A-Division \(Bhutan\)))(?=[\]|#])")
    for tit in sorted(set(re.findall(padrao, t))):
        tp = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
        if re.search(r"A-Division|A Division|Thimphu", tit):
            tp += "-thimphu"
        saida[tp] = tit
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nas tabelas dos artigos de temporada ("name_XXX=[[...]]")."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        alvos |= set(re.findall(r"name_[^=|\s]+\s*=\s*\[\[([^|\]#]+)", f.read_text(encoding="utf-8")))
    return sorted(a.strip() for a in alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    for tp, titulo in temporadas().items():
        destino = PASTA / "temporadas" / f"{tp}.txt"
        n = baixar(titulo, destino)
        # artigo de temporada que ainda não existe redireciona para o da liga (2026, em 23/12): não guarda
        if n is not None and destino.read_bytes() == (PASTA / "en_bhutan_premier_league.txt").read_bytes():
            destino.unlink()
            n = "redireciona para o artigo da liga"
        # "2012 A-Division (Bhutan)" a 2014 redirecionam para o artigo da liga nacional do ano: guarda uma vez só
        elif n is not None and any(f != destino and f.read_bytes() == destino.read_bytes()
                                   for f in (PASTA / "temporadas").glob("*.txt")):
            destino.unlink()
            n = "igual a outro artigo já guardado"
        print(tp, titulo, "404" if n is None else (f"{n} bytes" if isinstance(n, int) else n), flush=True)
    if "--clubes" in sys.argv[1:]:
        (PASTA / "clubes").mkdir(exist_ok=True)
        for titulo in clubes():
            n = baixar(titulo, arquivo(titulo))
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
