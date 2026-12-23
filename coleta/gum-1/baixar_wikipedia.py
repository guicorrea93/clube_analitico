"""Baixa da Wikipédia em inglês, para data/coleta/gum-1/wikipedia/:
- o artigo da liga ("Guam Soccer League", en_guam_soccer_league.txt: a história, os campeões e os links das
  temporadas) e o do futebol em Guam;
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt), pelo nome do link ("2019–20 Guam Soccer League",
  "2024 Guam Soccer League"...). Redirecionamento é seguido; o artigo que não existe fica de fora.
- com --clubes, os artigos dos clubes (CLUBES), para a identidade (clubes_gum.py), em wikipedia/clubes/.

Uso: python coleta/gum-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "gum-1" / "wikipedia"
PAGINAS = {
    "en_guam_soccer_league": "Guam Soccer League",
    "en_football_in_guam": "Football in Guam",
    "en_guam_football_association": "Guam Football Association",
    "en_gfa_cup": "GFA Cup",
    "en_predefinicao_temporadas": "Template:Guam Soccer League",  # a caixa de navegação com os links das temporadas
}
# artigos de temporada que o artigo da liga não liga (preenchido depois de ver o artigo, se faltar algum)
TEMPORADAS_EXTRA: dict[str, str] = {}
# os artigos dos clubes (os links das temporadas e do artigo da liga), para a identidade (clubes_gum.py), em
# wikipedia/clubes/<nome>.txt; com --clubes na linha de comando
CLUBES = [
    "Quality Distributors", "Guam Shipyard", "Rovers FC (Guam)", "Bank of Guam Strykers FC", "Haya United FC",
    "Sidekicks FC", "University of Guam (football club)", "Southern Cobras", "Paintco Strykers", "Wings FC",
    "Orange Crushers", "Lots of Art Heat", "Islanders FC (Guam)", "UOG Tritons", "Fuji-Ichiban Espada FC", "Dodge Rams",
    "Cars Plus FC", "Team No Ka Oi", "NO KA OI Guam SC", "Doosan FC", "Carpet Masters", "Wild Bill's II",
    "Tumon Soccer Club", "Tumon Taivon", "Tigers FC (Guam)", "Strykers FC", "Southern Heat Omega", "Table 35 Espada FC",
    "IT&E Crushers", "Han Ma Um", "Toyota 4Runners", "Samurai Restaurant", "TakeCare Tigers", "Tumon Typhoons",
    "Guam U-18", "Guam national under-19 football team", "Guam national under-17 football team",
    "Guam national under-16 football team", "Guam national under-15 football team", "Isla de Ladrones FC",
]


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
    """{"2019-20": título do artigo} pelos links do artigo da liga (só a 1ª divisão)."""
    t = (PASTA / "en_guam_soccer_league.txt").read_text(encoding="utf-8")
    t += (PASTA / "en_predefinicao_temporadas.txt").read_text(encoding="utf-8")
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:Guam Soccer League|Guam Men's Soccer League|Budweiser Soccer League|G-League|Guam Men's Premier League))(?=[\]|#])"
    for tit in sorted(set(re.findall(padrao, t))):
        saida[re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")] = tit
    return saida


def clubes() -> None:
    (PASTA / "clubes").mkdir(exist_ok=True)
    for titulo in CLUBES:
        nome = re.sub(r"[^\w]+", "_", titulo).strip("_").lower()
        n = baixar(titulo, PASTA / "clubes" / f"{nome}.txt")
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    if "--clubes" in sys.argv:
        clubes()
        raise SystemExit
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(exist_ok=True)
    liga = (PASTA / "en_guam_soccer_league.txt").read_bytes()
    for tp, titulo in temporadas().items():
        destino = PASTA / "temporadas" / f"{tp}.txt"
        n = baixar(titulo, destino)
        # a maior parte dos anos de 1990 a 2005 redireciona para o artigo da liga: essa cópia não serve e sai
        if n is not None and destino.read_bytes() == liga:
            destino.unlink()
            n = "redireciona para o artigo da liga"
        print(tp, titulo, "404" if n is None else (n if isinstance(n, str) else f"{n} bytes"), flush=True)
