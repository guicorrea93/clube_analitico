"""Baixa da Wikipédia em inglês, para data/coleta/mdv-1/wikipedia/:
- os artigos da liga e das competições ligadas (PAGINAS: "Dhivehi Premier League", "Dhivehi League", "President's Cup
  (Maldives)", "Football in the Maldives");
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "2015.txt", "2019-20.txt"), pelos links dos
  artigos da liga ("2015 Dhivehi Premier League", "2010 Dhivehi League"); de 2000 a 2006 não há artigo (os títulos
  redirecionam para o da liga);
- os artigos dos clubes (clubes/<título>.txt), para a identidade (clubes_mdv.py): os links dos clubes nas tabelas das
  temporadas e no artigo da liga, mais os da lista CLUBES (os clubes antigos sem link).
Redirecionamento é seguido.

Uso: python coleta/mdv-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "mdv-1" / "wikipedia"
PAGINAS = {"en_dhivehi_premier_league": "Dhivehi Premier League",
           "en_dhivehi_league": "Dhivehi League",
           "en_presidents_cup_maldives": "President's Cup (Maldives)",
           "en_football_in_the_maldives": "Football in the Maldives",
           "en_list_of_football_clubs_in_maldives": "List of football clubs in Maldives"}
TEMPORADAS_EXTRA: dict[str, str] = {}
# clubes sem link nas tabelas das temporadas (ou com o link para a ilha)
CLUBES = ["Club Lagoons", "Island FC", "VB Sports Club", "Hurriyya SC", "Victory Sports Club", "New Radiant S.C.",
          "Club Valencia", "Club Eagles", "Maziya S&RC", "Vyansa", "Club All Youth Linkage", "Thoddoo FC",
          "Kalhaidhoo ZJ", "B.G. Sports Club", "T.C. Sports Club", "Mahibadhoo SC", "United Victory",
          "Club Green Streets", "Da Grande Sports Club", "Super United Sports", "Buru Sports Club", "Odi Sports Club",
          "Foakaidhoo FC", "Nilandhoo Sports Club", "STELCO Club", "Guraidhoo ZJ", "Thinadhoo ZC", "Club Teenage"]


# os artigos de rodada com as caixas de jogo (pendências de fonte, 30/12/2026): em 2012 as caixas das rodadas 1 a 14 estão
# em dois artigos à parte ("Round 1" e "Round 2"), não no artigo da temporada
RODADAS: dict[str, list[str]] = {"2012": ["2012 Dhivehi League Round 1", "2012 Dhivehi League Round 2"]}


def baixar(titulo: str, destino: Path, saltos: int = 3, lingua: str = "en") -> int | None:
    url = f"https://{lingua}.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        if destino.parent.name == "temporadas" and not re.match(r"\d{4}", m.group(1)):
            return None   # a temporada sem artigo (2000 a 2006) redireciona para o artigo da liga: não guarda
        return baixar(m.group(1), destino, saltos - 1, lingua)
    return len(b)


def temporadas() -> dict[str, str]:
    """{"2019-20": título do artigo} pelos links dos artigos da liga (Dhivehi League e Dhivehi Premier League)."""
    saida = dict(TEMPORADAS_EXTRA)
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? Dhivehi (?:Premier )?League)(?=[\]|#])"
    for nome in ("en_dhivehi_premier_league", "en_dhivehi_league"):
        arq = PASTA / f"{nome}.txt"
        if not arq.exists():
            continue
        for tit in sorted(set(re.findall(padrao, arq.read_text(encoding="utf-8")))):
            saida[re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")] = tit
    return saida


def clubes() -> list[str]:
    """Os títulos dos artigos dos clubes: os links "name_XXX = [[...]]" das tabelas das temporadas e a lista CLUBES."""
    vistos = list(CLUBES)
    for arq in sorted((PASTA / "temporadas").glob("*.txt")):
        for tit in re.findall(r"name_\w+\s*=\s*\[\[([^\]|#]+)", arq.read_text(encoding="utf-8")):
            tit = tit.strip()
            # os links para a ilha ("Thinadhoo (Gaafu Dhaalu Atoll)", "Kudahuvadhoo") ficam de fora
            if tit not in vistos and re.search(r"(?i)club|sports|\bs\.?c\.?$|\bfc\b|united|victory|radiant|vyansa|zj$", tit):
                vistos.append(tit)
    return vistos


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "rodadas").mkdir(parents=True, exist_ok=True)   # os artigos de rodada (caixas de jogo de 2012)
    for tp, titulos in RODADAS.items():
        for k, titulo in enumerate(titulos, 1):
            n = baixar(titulo, PASTA / "rodadas" / f"{tp}-{k}.txt")
            print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "clubes").mkdir(parents=True, exist_ok=True)
    for titulo in clubes():
        arq = PASTA / "clubes" / (re.sub(r"[^\w.&-]+", "_", titulo) + ".txt")
        n = baixar(titulo, arq)
        print("clube", titulo, "404" if n is None else f"{n} bytes", flush=True)
