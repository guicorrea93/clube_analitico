"""Baixa da Wikipédia em inglês, para data/coleta/nep-1/wikipedia/:
- o artigo da liga ("Martyr's Memorial A-Division League", en_a_division.txt: a história, os campeões e os links das
  temporadas), o da National League ("ANFA National League", en_national_league.txt), o da Nepal Super League
  (en_super_league.txt) e o do futebol no país (en_football_in_nepal.txt);
- o artigo de cada temporada (temporadas/<temporada>.txt: "2019-20.txt", "2023.txt"), pelos links dos artigos.
  Quando o mesmo ano tem mais de um artigo (a A-Division e a Super League, por exemplo), o nome do arquivo leva o
  sufixo da liga ("2021-nsl.txt", "2012-nl.txt");
- com --clubes, os artigos dos clubes citados nas tabelas das temporadas (clubes/). Redirecionamento é seguido.

Uso: python coleta/nep-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "nep-1" / "wikipedia"
PAGINAS = {"en_a_division": "Martyr's Memorial A-Division League", "en_national_league": "ANFA National League",
           "en_super_league": "Nepal Super League", "en_football_in_nepal": "Football in Nepal",
           "en_list_of_champions": "List of Nepalese football champions"}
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
    """{"2019-20": título do artigo} pelos links dos artigos da liga (a Super League e a National League com sufixo)."""
    t = "".join((PASTA / f"{n}.txt").read_text(encoding="utf-8") for n in PAGINAS if (PASTA / f"{n}.txt").exists())
    saida = dict(TEMPORADAS_EXTRA)
    padrao = (r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:Martyr's Memorial A-Division League|Martyr's Memorial A Division League|"
              r"Martyr's Memorial League|Nepal A-Division League|A-Division League|Nepal Super League|"
              r"ANFA National League|Nepal National League|National League \(Nepal\)))(?=[\]|#])")
    for tit in sorted(set(re.findall(padrao, t))):
        tp = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
        if "Super League" in tit:
            tp += "-nsl"
        elif "National League" in tit:
            tp += "-nl"
        saida[tp] = tit
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nas tabelas dos artigos de temporada ("name_XXX=[[...]]")."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        alvos |= set(re.findall(r"name_[^=|\s]+\s*=\s*\[\[([^|\]#]+)", f.read_text(encoding="utf-8")))
    # e os campeões e os clubes atuais do artigo da liga (as linhas "||[[Mahabir Club]]" e "|'''[[APF FC]]'''")
    liga = (PASTA / "en_a_division.txt").read_text(encoding="utf-8")
    liga = liga[liga.find("== Clubs =="):liga.find("== Top scorers") if "== Top scorers" in liga else None]
    alvos |= {a for a in re.findall(r"\|\|\s*(?:\{\{nobr\|)?\[\[([^|\]#]+)", liga) if not re.match(r"\d{4}", a)}
    alvos |= set(re.findall(r"^\|'''\[\[([^|\]#]+)", liga, flags=re.M))
    alvos |= set(EXTRA_CLUBES)
    return sorted(a.strip() for a in alvos if not re.search(r"(?i)league|bikram|flagicon", a))


# artigos de clube que nenhuma tabela liga (os campeões antigos e os nomes da RSSSF)
EXTRA_CLUBES = ["Mahabir Club", "Ranipokhari Corner Team", "Annapurna Club", "Boys Union Club", "Sunakhari Athletic Club",
                "Bidya Byama", "Friends Union", "Deurali Club", "Sankata Boys Sports Club", "Tribhuvan Army Club",
                "Nepal Police Club", "Kathmandu Club", "Boys Sports Club", "Naxal Youth Club", "United Youth Club",
                "Brigade Boys Club", "Boudha FC", "Mahabir Club Kathmandu", "Saraswati Youth Club", "Yeti Himalayan Sherpa Club",
                "Khumaltar Youth Club", "Chyasal Youth Club", "Nepal APF", "Swayambhu Club", "Koilapani Polestar Club",
                "Mahindra Bansbari Club", "Iceberg Madhyapur Youth Association"]


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    liga = {(PASTA / f"{n}.txt").read_bytes() for n in PAGINAS if (PASTA / f"{n}.txt").exists()}
    for tp, titulo in temporadas().items():
        destino = PASTA / "temporadas" / f"{tp}.txt"
        n = baixar(titulo, destino)
        # artigo de temporada que ainda não existe redireciona para o da liga: não guarda
        if n is not None and destino.read_bytes() in liga:
            destino.unlink()
            n = "redireciona para o artigo da liga"
        # dois títulos que redirecionam para o mesmo artigo: guarda uma vez só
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
