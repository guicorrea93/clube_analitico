"""Baixa da Wikipédia em inglês, para data/coleta/sgp-1/wikipedia/:
- os artigos da liga: "Singapore Premier League" (en_spl.txt: a história, os campeões desde 1996, os clubes convidados e
  os links das temporadas), "FAS Premier League" (en_fas_premier.txt, 1988 a 1995) e "Singapore National Football
  League" (en_snfl.txt, 1975 a 1987 e a liga amadora depois dela);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "1996.txt", "2024-25.txt"), pelo nome do link
  ("1996 S.League", "2018 Singapore Premier League", "2024–25 Singapore Premier League"); 2026–27, em andamento, fica de
  fora. Redirecionamento é seguido.

- os artigos dos clubes citados nas tabelas das temporadas ("name_XXX=[[...]]") e nos artigos da liga, mais os de
  EXTRAS (clubes/): a prova das regras de clubes_sgp.py.

Uso: python coleta/sgp-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "sgp-1" / "wikipedia"
PAGINAS = {"en_spl": "Singapore_Premier_League", "en_fas_premier": "FAS_Premier_League",
           "en_snfl": "Singapore_National_Football_League"}
FORA = {"2026-27"}
# clubes dos anos de 1975 a 1995 (e as linhagens) que as tabelas das temporadas não ligam
EXTRAS = ["Police SA", "Home United FC", "Lion City Sailors FC", "Tanjong Pagar United FC", "Tiong Bahru CSC",
          "Farrer Park United", "Toa Payoh United", "Singapore Armed Forces Sports Association", "Warriors FC",
          "Geylang International FC", "Tampines Rovers FC", "Sembawang Rangers FC", "Gibraltar Crescent",
          "Balestier Khalsa FC", "Balestier Central", "Clementi Khalsa FC", "Jurong FC", "Woodlands Wellington FC",
          "Perth Kangaroos IFC", "Darwin Cubs FC", "Singapore Lions", "Tyrwhitt Soccerites", "Hougang United FC",
          "Marine Castle United FC", "Gombak United FC", "Singapore FA", "Changi United", "Kaki Bukit SC"]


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
    """{"2024-25": título do artigo} pelos links do artigo da liga (só a 1ª divisão: "S.League", "Singapore Premier
    League")."""
    t = (PASTA / "en_spl.txt").read_text(encoding="utf-8")
    saida = {}
    for tit in sorted(set(re.findall(r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:S\.League|Singapore Premier League))(?=[\]|#])", t))):
        tp = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
        if tp not in FORA:
            saida[tp] = tit
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nas tabelas dos artigos de temporada e nos da liga, mais os EXTRAS."""
    alvos = set(EXTRAS)
    for f in (PASTA / "temporadas").glob("*.txt"):
        alvos |= set(re.findall(r"name_[^=|\s]+\s*=\s*(?:\{\{[^}|]*\|)?\[\[([^|\]#]+)", f.read_text(encoding="utf-8")))
    for nome in PAGINAS:
        t = (PASTA / f"{nome}.txt").read_text(encoding="utf-8")
        alvos |= {a for a in re.findall(r"\[\[([^|\]#]+)", t) if re.search(r"(?i)\b(F\.?C\.?|SA|CSC|United|Rovers|Rangers|"
                                                                          r"Khalsa|Lions|Warriors|Sailors|Albirex|DPMM|"
                                                                          r"Etoile|Étoile|Reds|Afrique|Sinchi|Harimau)\b", a)}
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
    (PASTA / "clubes").mkdir(exist_ok=True)
    for titulo in clubes():
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
