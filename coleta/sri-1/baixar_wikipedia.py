"""Baixa da Wikipédia em inglês, para data/coleta/sri-1/wikipedia/:
- os artigos da liga e das competições ligadas (PAGINAS: "Sri Lanka Super League", "Sri Lanka Champions League",
  "Football in Sri Lanka", "Football Federation of Sri Lanka", "Sri Lanka FA Cup");
- o artigo de cada temporada (temporadas/<temporada com hífen>_<liga>.txt: "2016-17_premier.txt", "2026_super.txt"), pelos links dos
  artigos da liga ("2017–18 Sri Lanka Champions League", "2021 Sri Lanka Super League", "2013 Sri Lanka Football
  Premier League").
- os artigos dos clubes (clubes/<nome>.txt, CLUBES), para a identidade (clubes_sri.py).
Redirecionamento é seguido.

Uso: python coleta/sri-1/baixar_wikipedia.py [--clubes]   (com --clubes, só os artigos dos clubes)
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "sri-1" / "wikipedia"
PAGINAS = {"en_sri_lanka_super_league": "Sri Lanka Super League",
           "en_sri_lanka_champions_league": "Sri Lanka Champions League",
           "en_football_in_sri_lanka": "Football in Sri Lanka",
           "en_football_federation_of_sri_lanka": "Football Federation of Sri Lanka",
           "en_sri_lanka_fa_cup": "Sri Lanka FA Cup",
           "en_list_of_football_clubs_in_sri_lanka": "List of football clubs in Sri Lanka"}
TEMPORADAS_EXTRA: dict[str, str] = {}
# os artigos dos clubes (o título provável; os que não existem dão 404)
CLUBES = ["Saunders SC", "Ratnam SC", "Renown SC", "Colombo FC", "Blue Star SC", "Defenders FC", "Negombo Youth SC",
          "Air Force SC", "Blue Eagles SC", "Don Bosco SC", "Navy Sea Hawks FC", "Sea Hawks FC",
          "Sri Lanka Police Sports Club (football)", "Sri Lanka Army Sports Club (football)", "Java Lane SC",
          "Kalutara Park SC", "New Young's SC", "Pelicans SC", "Super Sun SC", "Up Country Lions SC", "Solid SC",
          "Jupiters SC", "Nandimithra SC", "Civil Security SC", "Matara City SC", "Crystal Palace SC (Sri Lanka)",
          "Red Star FC (Sri Lanka)", "Red Star SC", "Old Bens SC", "Old Benedictans SC", "Pettah United SC", "York SC",
          "Matara SC", "Moragasmulla SC", "Thihariya Youth SC", "High Landers SC", "Victory SC", "Hyline SC", "Cooray SC",
          "Old Bens Sports Club"]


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
    """{"2016-17": título do artigo} pelos links dos artigos da liga."""
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? Sri Lanka (?:Football )?(?:Champions|Super|Premier) League)(?=[\]|#])"
    for nome in ("en_sri_lanka_super_league", "en_sri_lanka_champions_league", "en_football_in_sri_lanka"):
        arq = PASTA / f"{nome}.txt"
        if not arq.exists():
            continue
        for tit in sorted(set(re.findall(padrao, arq.read_text(encoding="utf-8")))):
            tp = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
            liga = "super" if "Super" in tit else ("premier" if "Premier" in tit else "champions")
            saida[f"{tp}_{liga}"] = tit
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    (PASTA / "clubes").mkdir(parents=True, exist_ok=True)
    for titulo in CLUBES:
        n = baixar(titulo, PASTA / "clubes" / (re.sub(r"[^A-Za-z0-9]+", "_", titulo).strip("_").lower() + ".txt"))
        print("clube", titulo, "404" if n is None else f"{n} bytes", flush=True)
    if "--clubes" in sys.argv:
        raise SystemExit
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
