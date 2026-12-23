"""Baixa da Wikipédia em inglês, para data/coleta/phi-1/wikipedia/:
- os artigos gerais (PAGINAS): a liga ("Philippines Football League", en_philippines_football_league.txt), a antiga
  liga de Manila ("United Football League (Philippines)", en_united_football_league.txt), a lista de campeões
  ("List of Filipino football champions") e a liga que substituiu a PFL em 2019 ("Philippine Premier League");
- o artigo de cada temporada da PFL (temporadas/<temporada com hífen>.txt: "2017.txt", "2024-25.txt"), pelos links do
  artigo da liga ("2017 Philippines Football League", "2024–25 Philippines Football League");
- o artigo de cada temporada da UFL (temporadas_ufl/<ano>.txt), pelos links do artigo da UFL ("2010 United Football
  League (Philippines)"; a Wikipédia dá o ano do fim: 2010 = 2009/10 da RSSSF).
- o modelo com a tabela de 2017, 2018, 2022/23, 2024 e 2024/25 ("Template:2018 Philippines Football League table"), que
  o artigo da temporada inclui ("{{2018 Philippines Football League table}}"): temporadas/<temporada>_tabela.txt.
Com --clubes, também os artigos dos clubes citados nas tabelas das temporadas ("name_XXX="), em clubes/. O
redirecionamento é seguido (o "2022 Philippines Football League" é o "2022-23"; o "F.C. Meralco Manila" é o "Loyola
F.C.").

Uso: python coleta/phi-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "phi-1" / "wikipedia"
PAGINAS = {
    "en_philippines_football_league": "Philippines Football League",
    "en_united_football_league": "United Football League (Philippines)",
    "en_list_of_filipino_football_champions": "List of Filipino football champions",
    "en_philippine_premier_league": "Philippine Premier League",
    "en_pfl_finals_series": "Philippines Football League Finals Series",
}
# artigos de temporada que os artigos gerais não ligam (preenchido depois de ver os artigos, se faltar algum)
TEMPORADAS_EXTRA: dict[str, str] = {}


def baixar(titulo: str, destino: Path, saltos: int = 3, lingua: str = "en") -> int | None:
    url = f"https://{lingua}.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.5)
    if b is None:
        return None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1, lingua)
    return len(b)


def temporadas_pfl() -> dict[str, str]:
    """{"2024-25": título do artigo} pelos links do artigo da liga."""
    t = (PASTA / "en_philippines_football_league.txt").read_text(encoding="utf-8")
    saida = dict(TEMPORADAS_EXTRA)
    for tit in sorted(set(re.findall(r"\[\[(\d{4}(?:[–-]\d{2,4})? Philippines Football League)(?=[\]|#])", t))):
        saida[re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")] = tit
    return saida


def temporadas_ufl() -> dict[str, str]:
    """{"2010": título do artigo} pelos links do artigo da UFL (só a liga; as copas ficam de fora)."""
    t = (PASTA / "en_united_football_league.txt").read_text(encoding="utf-8")
    saida = {}
    for tit in sorted(set(re.findall(r"\[\[(\d{4} United Football League \(Philippines\))(?=[\]|#])", t))):
        saida[tit[:4]] = tit
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nas tabelas dos artigos de temporada ("name_XXX=[[...]]")."""
    alvos = set()
    for pasta in ("temporadas", "temporadas_ufl"):
        for f in (PASTA / pasta).glob("*.txt"):
            alvos |= set(re.findall(r"name_[^=|\s]+\s*=\s*\[\[([^|\]#]+)", f.read_text(encoding="utf-8")))
    return sorted(a.strip() for a in alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    for pasta, lista in (("temporadas", temporadas_pfl()), ("temporadas_ufl", temporadas_ufl())):
        (PASTA / pasta).mkdir(exist_ok=True)
        for tp, titulo in lista.items():
            n = baixar(titulo, PASTA / pasta / f"{tp}.txt")
            print(pasta, tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    # a tabela de 2017, 2018, 2022/23, 2024 e 2024/25 vem num modelo à parte ("{{2018 Philippines Football League
    # table}}"): temporadas/<temporada>_tabela.txt
    for f in sorted((PASTA / "temporadas").glob("*.txt")):
        if f.stem.endswith("_tabela"):
            continue
        for tit in sorted(set(re.findall(r"\{\{(\d{4}(?:[–-]\d{2})? Philippines Football League table)\}\}",
                                         f.read_text(encoding="utf-8")))):
            n = baixar("Template:" + tit, PASTA / "temporadas" / f"{f.stem}_tabela.txt")
            print("modelo", f.stem, tit, "404" if n is None else f"{n} bytes", flush=True)
    if "--clubes" in sys.argv[1:]:
        (PASTA / "clubes").mkdir(exist_ok=True)
        for titulo in clubes():
            n = baixar(titulo, arquivo(titulo))
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
