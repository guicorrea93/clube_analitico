"""Baixa da Wikipédia em inglês, para data/coleta/oma-1/wikipedia/:
- o artigo da liga ("Oman Professional League", en_omanproleague.txt: a história, os campeões e os links das
  temporadas);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "1976-77.txt", "1999-2000.txt", "2023-24.txt"),
  pelo nome do link ("1976–77 Omani League", "2009–10 Oman Mobile League", "2011–12 Oman Elite League",
  "2013–14 Oman Professional League"); o artigo de 2026/27 (em andamento) fica de fora.
- os artigos dos clubes, pela opção --clubes (clubes/<título>.txt, os links dos "name_XXX=" das tabelas; baixados em
  23/12/2026, para a identidade dos clubes em clubes_oma.py). Redirecionamento é seguido. Não há artigo de 2023/24 nem
  de 2025/26 (consulta de 23/12/2026).

Uso: python coleta/oma-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "oma-1" / "wikipedia"
PAGINAS = {"en_omanproleague": "Oman Professional League"}
FORA = {"2026-27"}   # temporada em andamento
# nomes da liga nos títulos dos artigos de temporada, na ordem de preferência quando há dois links para o mesmo ano
NOMES = ("Oman Professional League", "Oman Elite League", "Oman Mobile League", "Omani League")


def baixar(titulo: str, destino: Path, saltos: int = 3) -> int | None:
    url = "https://en.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1)
    return len(b)


def temporadas() -> dict[str, str]:
    """{"1999-2000": título do artigo} pelos links do artigo da liga (só a 1ª divisão). O artigo liga o mesmo ano com
    hífen e com traço, e com dois nomes da liga ("2009–10 Oman Mobile League" e "2009–10 Omani League"): fica o com
    traço e o nome da liga mais novo (NOMES)."""
    t = (PASTA / "en_omanproleague.txt").read_text(encoding="utf-8")
    achados = set(re.findall(r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:" + "|".join(NOMES) + r"))(?=[\]|#])", t))
    saida: dict[str, str] = {}
    for tit in sorted(achados, key=lambda x: ("–" not in x, next(i for i, n in enumerate(NOMES) if x.endswith(n)))):
        tp = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
        if tp not in FORA:
            saida.setdefault(tp, tit)
    return dict(sorted(saida.items()))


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
    (PASTA / "temporadas").mkdir(exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    if "--clubes" in sys.argv[1:]:
        (PASTA / "clubes").mkdir(exist_ok=True)
        for titulo in clubes():
            n = baixar(titulo, arquivo(titulo))
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
