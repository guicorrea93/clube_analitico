"""Baixa da Wikipédia em inglês, para data/coleta/mng-1/wikipedia/:
- o artigo da liga ("Mongolian Premier League", en_mongolian_premier_league.txt: a história, os campeões e os links das
  temporadas);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "2015.txt", "2021-22.txt"), pelo nome do link
  ("2015 Mongolian Premier League", "2021–22 Mongolian Premier League"; também "National Premier League" e, de 1955 a
  1995, "1970 Mongolian National Championship");
- os artigos dos clubes (clubes/<título>.txt), os ligados nas tabelas das temporadas e os da lista de campeões, para a
  identidade (clubes_mng.py). Redirecionamento é seguido; o artigo que não existe fica de fora.

Uso: python coleta/mng-1/baixar_wikipedia.py [--clubes]   (--clubes: só os artigos dos clubes)
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "mng-1" / "wikipedia"
PAGINAS = {"en_mongolian_premier_league": "Mongolian Premier League", "en_football_in_mongolia": "Football in Mongolia"}
# artigos de temporada que o artigo da liga não liga (preenchido depois de ver o artigo, se faltar algum)
TEMPORADAS_EXTRA: dict[str, str] = {
    "2023-24": "2023–24 Mongolian Premier League",  # o link do artigo usa "_" no lugar do espaço
    "2026": "2026 MFF Developmental League interim season",  # a temporada de transição de 2026
}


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


# os artigos dos clubes (os títulos dos links das temporadas e do artigo da liga)
CLUBES = [
    "Aldar (football club)", "Amtat FC", "Anduud City FC", "Arvis FC", "Athletic 220 FC", "Baganuur (football club)",
    "Bavarians FC", "Bayangol FC", "BCH Lions", "Brera Ilch FC", "Bulgan SP Falcons", "Central Stallions FC",
    "Cowboys (mongolian football club)", "Darkhan (football club)", "Delger (football club)", "Deren FC", "Erchim FC",
    "Erdenet \"Ninj\"", "FC Ulaanbaatar", "FC UBU", "Gepro FC", "Goyo FC", "HET (football club)", "Hunters FC",
    "Hurmastyn Ezed", "Idsskh", "ITR Bank", "ITI Bank-Bars", "Khaan Khuns Titem", "Khaan Khuns-Erchim FC", "Khangarid FC",
    "Kharaatsai", "Khasiin Khulguud FC", "Khoromkhon FC", "Khotol", "Khovd FC", "Khovd Western FC", "Khovdyn Khuleguud FC",
    "Khuch", "Khudulmur", "Mazaalai", "Mon-Uran FC", "New Mongol Bayangol FC", "October District (football club)",
    "Ordiin-Od", "Selenge \"CBB\"", "Selenge Press FC", "Sonor (football club)", "Soyol", "Soyombiin Baarsuud",
    "SP Falcons", "Strength (football club)", "Sumida-Gepro FC", "Sükhbaatar (football club)", "Tengeriin Bugnuud",
    "Tuv Azarganuud FC", "Tuv Buganuud", "UB United", "Udriin Od", "Ulaanbaatar City FC", "Ulaanbaatar University",
    "Ulaanbaataryn Mazaalaynuud FC", "Ulaanbaataryn Unaganuud FC", "Ulaangom City FC", "Zamchin",
    "Zamyn-Üüd (football club)", "Ajilchin", "Nairamdal", "Biznesijn Cengeruud", "Tasyn Suudal", "Dinozavr",
]


def temporadas() -> dict[str, str]:
    """{"2021-22": título do artigo} pelos links do artigo da liga (só a 1ª divisão)."""
    t = (PASTA / "en_mongolian_premier_league.txt").read_text(encoding="utf-8")
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? Mongolia(?:n)? (?:National )?(?:Premier League|Championship))(?=[\]|#])"
    for tit in sorted(set(re.findall(padrao, t))):
        saida[re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")] = tit
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    (PASTA / "clubes").mkdir(exist_ok=True)
    for titulo in CLUBES:
        n = baixar(titulo, PASTA / "clubes" / (re.sub(r'[\/:*?"<>|]', "_", titulo) + ".txt"))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
    if "--clubes" in sys.argv:
        sys.exit()
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
