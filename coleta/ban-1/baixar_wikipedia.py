"""Baixa da Wikipédia em inglês, para data/coleta/ban-1/wikipedia/:
- o artigo da liga ("Bangladesh Football League", o nome desde 2025; antes "Bangladesh Premier League" e "B.League"),
  en_bangladesh_football_league.txt: a história, os campeões e os links das temporadas;
- os artigos das ligas antigas (PAGINAS: a liga de Dhaka nas suas fases e o campeonato nacional de 2000 a 2006);
- o artigo de cada temporada da liga nacional (temporadas/<temporada com hífen>.txt: "2007.txt", "2023-24.txt"), pelo
  nome do link ("2007 B.League", "2009–10 Bangladesh League", "2023–24 Bangladesh Premier League");
- o artigo de cada temporada da liga de Dhaka que a lista de campeões liga (dhaka/<temporada>.txt: "1962.txt",
  "1997-98.txt"; "1962 Dhaka First Division Football League", "1993 Dhaka Premier Division Football League").
Os clubes ficam para depois (a pesquisa de escopo não precisa deles). Redirecionamento é seguido.

Uso: python coleta/ban-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "ban-1" / "wikipedia"
PAGINAS = {
    "en_bangladesh_football_league": "Bangladesh Football League",
    "en_dhaka_premier_division_league": "Dhaka Premier Division Football League",
    "en_dhaka_first_division_league": "Dhaka First Division Football League",
    "en_dhaka_league": "Dhaka Football League",
    "en_national_football_championship": "National Football Championship (Bangladesh)",
    "en_football_in_bangladesh": "Football in Bangladesh",
    "en_list_of_bangladeshi_football_champions": "List of Bangladeshi football champions",
}
# artigos de temporada que o artigo da liga não liga (preenchido depois de ver o artigo, se faltar algum)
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
    """{"2023-24": título do artigo} pelos links do artigo da liga (só a liga nacional, de 2007 em diante)."""
    t = (PASTA / "en_bangladesh_football_league.txt").read_text(encoding="utf-8")
    saida = dict(TEMPORADAS_EXTRA)
    # os nomes mudam: "B.League" (2007, 2008/09), "Bangladesh League" (2009/10, 2010/11), "Bangladesh Premier League
    # (football)" (2011/12 a 2024/25), "Bangladesh Football League" (2025/26 em diante); a Championship League (2ª) fica
    # de fora
    padrao = (r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:B\. ?League|Bangladesh (?:Premier League \(football\)|Football League|"
              r"League)))(?=[\]|#])")
    for tit in sorted(set(re.findall(padrao, t))):
        saida[re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")] = tit
    # "2010", "2021" e "2022" são redirecionamentos para 2010-11, 2020-21 e 2021-22 (o mesmo artigo)
    for repetido in ("2010", "2021", "2022"):
        saida.pop(repetido, None)
    return saida


def temporadas_dhaka() -> dict[str, str]:
    """{"1962": título} pelos links da lista de campeões (só as duas 1ªs divisões de Dhaka, 1948-2006)."""
    t = (PASTA / "en_list_of_bangladeshi_football_champions.txt").read_text(encoding="utf-8")
    saida = {}
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? Dhaka (?:First|Premier) Division (?:Football +)?League)(?=[\]|#])"
    for tit in sorted(set(re.findall(padrao, t))):
        saida.setdefault(re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-"), re.sub(r" +", " ", tit))
    return saida


def clubes() -> set[str]:
    """Os artigos dos clubes: os links dos "name_XXX=" das tabelas dos artigos das temporadas (as duas pastas) e os
    links da lista de campeões (as colunas de campeão, vice e 3º)."""
    saida = set()
    arqs = list((PASTA / "temporadas").glob("*.txt")) + list((PASTA / "dhaka").glob("*.txt"))
    for arq in arqs:
        t = arq.read_text(encoding="utf-8")
        saida |= {a.strip() for a in re.findall(r"\|\s*name_[^=|]+=\s*(?:\{\{[^}|]*\|)?\[\[([^\]|#]+)", t)}
    t = (PASTA / "en_list_of_bangladeshi_football_champions.txt").read_text(encoding="utf-8")
    saida |= {a.strip() for a in re.findall(r"\[\[([^\]|#]+)", t)
              if not re.search(r"(?i)league|championship|football|season|file:|category:|^\d|pakistan$|bangladesh$|india$|"
                               r"dhaka$|^list of|cup", a)}
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["--clubes"]:   # os artigos dos clubes (wikipedia/clubes/), para a identidade
        (PASTA / "clubes").mkdir(parents=True, exist_ok=True)
        for titulo in sorted(clubes()):
            nome = re.sub(r"[^\w.-]+", "_", titulo).strip("_")
            n = baixar(titulo, PASTA / "clubes" / f"{nome}.txt")
            print("clube", titulo, "404" if n is None else f"{n} bytes", flush=True)
        raise SystemExit
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "dhaka").mkdir(parents=True, exist_ok=True)
    for tp, titulo in temporadas_dhaka().items():
        n = baixar(titulo, PASTA / "dhaka" / f"{tp}.txt")
        print("dhaka", tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
