"""Baixa da Wikipédia em inglês, para data/coleta/bru-1/wikipedia/:
- os artigos da liga e das competições ligadas (PAGINAS: "Brunei Super League", "Brunei Premier League",
  "Football in Brunei", a federação e a copa);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "2014.txt", "2012-13.txt"), pelos links dos
  artigos da liga ("2014 Brunei Super League", "2012–13 Brunei Super League", "2009–10 Brunei Premier League").
- com --clubes, os artigos dos clubes citados nas tabelas das temporadas e nas listas dos artigos da liga, mais os de
  CLUBES_EXTRA (clubes/<título>.txt), para a identidade dos clubes (clubes_bru.py).
Redirecionamento é seguido.

Uso: python coleta/bru-1/baixar_wikipedia.py [--clubes]   (com --so-clubes, só os artigos dos clubes)
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "bru-1" / "wikipedia"
PAGINAS = {"en_brunei_super_league": "Brunei Super League",
           "en_brunei_premier_league": "Brunei Premier League",
           "en_b_league_brunei": "B-League (Brunei)",
           "en_football_in_brunei": "Football in Brunei",
           "en_nfabd": "National Football Association of Brunei Darussalam",
           "en_brunei_fa_cup": "Brunei FA Cup",
           "en_list_of_football_clubs_in_brunei": "List of football clubs in Brunei"}
TEMPORADAS_EXTRA: dict[str, str] = {}
# artigos de clube que as tabelas das temporadas não ligam (os campeões do playoff dos distritos, 1984 a 1993, e
# clubes com outro nome no artigo)
CLUBES_EXTRA = ["Muara Stars FC", "Daerah Brunei", "Angkatan Bersenjata", "Kuala Belait FC", "Kota Ranger FC",
                "Brunei Shell Recreation Club", "BSRC FT", "Ikatan Lorong Kampung Sikuna FC", "MS PPDB",
                "Duli Pengiran Muda Mahkota FC", "Najip I-Team", "Hawa FT", "Liang Lumut Recreation Club",
                "Brunei national under-23 football team", "Brunei Prisons Department FT"]


def baixar(titulo: str, destino: Path, saltos: int = 3, lingua: str = "en") -> int | None:
    url = f"https://{lingua}.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        if destino.parent.name == "temporadas" and not re.match(r"\d{4}", m.group(1)):
            return None   # a temporada sem artigo redireciona para o artigo da liga: não guarda
        return baixar(m.group(1), destino, saltos - 1, lingua)
    return len(b)


def temporadas() -> dict[str, str]:
    """{"2012-13": título do artigo} pelos links dos artigos da liga."""
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:Brunei (?:Super|Premier) League|B-League|Brunei B-League))(?=[\]|#])"
    for nome in PAGINAS:
        arq = PASTA / f"{nome}.txt"
        if not arq.exists():
            continue
        for tit in sorted(set(re.findall(padrao, arq.read_text(encoding="utf-8")))):
            chave = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
            if "Premier" in tit:
                chave += "_premier"   # a Premier League foi 1ª divisão até 2011 e 2ª depois: fica separada
            saida.setdefault(chave, tit)
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nas tabelas dos artigos de temporada ("name_XXX=[[...]]") e os de CLUBES_EXTRA."""
    alvos = set(CLUBES_EXTRA)
    for f in (PASTA / "temporadas").glob("*.txt"):
        alvos |= set(re.findall(r"name_[^=|\s]+\s*=\s*\[\[([^|\]#]+)", f.read_text(encoding="utf-8")))
    return sorted(a.strip() for a in alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


def baixar_clubes() -> None:
    (PASTA / "clubes").mkdir(exist_ok=True)
    for titulo in clubes():
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--so-clubes" in sys.argv[1:]:
        baixar_clubes()
        sys.exit()
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    for tp, titulo in sorted(temporadas().items()):
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    if "--clubes" in sys.argv[1:]:
        baixar_clubes()
