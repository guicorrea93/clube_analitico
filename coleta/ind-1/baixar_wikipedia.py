"""Baixa da Wikipédia em inglês, para data/coleta/ind-1/wikipedia/:
- os artigos das ligas (PAGINAS: NFL, I-League, Indian Super League, a lista de campeões nacionais e o "Football in
  India");
- o artigo de cada temporada (temporadas/<liga>_<temporada com hífen>.txt: "nfl_1996-97.txt", "ileague_2007-08.txt",
  "isl_2014.txt", "isl_2017-18.txt"), pelo nome do artigo ("1996–97 National Football League (India)", "2007–08
  I-League", "2014 Indian Super League season", "2017–18 Indian Super League season"). Os nomes saem dos links do
  artigo de cada liga e, se faltar algum, da lista TEMPORADAS montada aqui.
- os artigos dos clubes (clubes/<nome>.txt, CLUBES), para a identidade (regra D-29 a: troca de nome, mudança de cidade,
  fusão, compra de franquia).
Redirecionamento é seguido.

Uso: python coleta/ind-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "ind-1" / "wikipedia"
PAGINAS = {
    "en_national_football_league_india": "National Football League (India)",
    "en_i_league": "I-League",
    "en_indian_super_league": "Indian Super League",
    "en_list_of_indian_football_champions": "List of Indian football champions",
    "en_football_in_india": "Football in India",
    "en_indian_football_league_system": "Indian football league system",
}


# artigos dos clubes (nome do arquivo -> título): os das trocas de nome, mudanças de cidade e fusões, e os outros clubes
CLUBES = {
    "mohun_bagan": "Mohun Bagan Super Giant", "mohun_bagan_ac": "Mohun Bagan AC", "atk": "ATK (football club)",
    "east_bengal": "East Bengal FC", "odisha": "Odisha FC", "delhi_dynamos": "Delhi Dynamos FC",
    "hyderabad": "Hyderabad FC", "sporting_delhi": "Sporting Club Delhi", "pune_city": "FC Pune City",
    "punjab": "Punjab FC", "indian_arrows": "Indian Arrows", "prayag": "Prayag United S.C.", "chirag_kerala": "Viva Kerala FC",
    "jct": "JCT FC", "mahindra": "Mahindra United FC", "fransa": "Fransa-Pax FC", "mohammedan": "Mohammedan SC (Kolkata)",
    "dempo": "Dempo SC", "churchill": "Churchill Brothers FC Goa", "salgaocar": "Salgaocar FC",
    "sporting_goa": "Sporting Clube de Goa", "vasco": "Vasco SC", "air_india": "Air India FC", "mumbai_fc": "Mumbai FC",
    "pune_fc": "Pune FC", "bengaluru": "Bengaluru FC", "lajong": "Shillong Lajong FC", "wahingdoh": "Royal Wahingdoh FC",
    "bharat": "Bharat FC", "united_sikkim": "United Sikkim FC", "ongc": "ONGC FC", "hal": "Hindustan Aeronautics Limited S.C.",
    "indian_bank": "Indian Bank Recreation Club", "iti": "ITI FC", "kerala_police": "Kerala Police FC", "kochin": "FC Kochin",
    "tollygunge": "Tollygunge Agragami FC", "sbt": "State Bank of Travancore FC", "bsf": "Border Security Force FT",
    "punjab_police": "Punjab Police FC", "aizawl": "Aizawl FC", "shivajians": "DSK Shivajians FC",
    "chennai_city": "Chennai City FC", "gokulam": "Gokulam Kerala FC", "real_kashmir": "Real Kashmir FC",
    "neroca": "NEROCA FC", "trau": "TRAU FC", "sudeva": "Sudeva Delhi FC", "sreenidi": "Sreenidi Deccan FC",
    "rajasthan": "Rajasthan United FC", "kenkre": "Kenkre FC", "chennaiyin": "Chennaiyin FC", "fc_goa": "FC Goa",
    "kerala_blasters": "Kerala Blasters FC", "mumbai_city": "Mumbai City FC", "northeast": "NorthEast United FC",
    "jamshedpur": "Jamshedpur FC", "inter_kashi": "Inter Kashi FC", "mumbai_tigers": "Mumbai Tigers FC",
    "rangdajied": "Rangdajied United FC", "eagles": "Eagles FC (Kerala)",
}


def _temp(a: int) -> str:
    return f"{a}–{str(a + 1)[2:]}"


def temporadas() -> dict[str, str]:
    """{"nfl_1996-97": título do artigo}: NFL 1996/97 a 2006/07, I-League 2007/08 a 2021/22, ISL 2014 a 2025/26."""
    saida = {}
    for a in range(1996, 2007):
        saida[f"nfl_{_temp(a).replace('–', '-')}"] = f"{_temp(a)} National Football League (India)"
    for a in range(2007, 2022):
        saida[f"ileague_{_temp(a).replace('–', '-')}"] = f"{_temp(a)} I-League"
    for a in (2014, 2015, 2016):
        saida[f"isl_{a}"] = f"{a} Indian Super League season"
    for a in range(2017, 2026):
        saida[f"isl_{_temp(a).replace('–', '-')}"] = f"{_temp(a)} Indian Super League season"
    # nomes fora do padrão (vistos nos links do artigo da liga e da lista de campeões)
    saida["nfl_1999-00"] = "1999–2000 National Football League (India)"
    saida["isl_2024-25"] = "2024–25 Indian Super League"
    return saida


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


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "clubes").mkdir(parents=True, exist_ok=True)
    for nome, titulo in CLUBES.items():
        n = baixar(titulo, PASTA / "clubes" / f"{nome}.txt")
        print(nome, titulo, "404" if n is None else f"{n} bytes", flush=True)
