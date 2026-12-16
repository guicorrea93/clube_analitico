"""Baixa da Wikipédia em inglês, para data/coleta/mas-1/wikipedia/:
- os artigos da liga ("Malaysia Super League", en_msl.txt, e "Malaysian League", en_malaysian_league.txt: história e
  campeões);
- o artigo de cada temporada (temporadas/<temporada>.txt, com a tabela final e, nas mais novas, a matriz de
  resultados): de 2004 em diante pelos links dos artigos da liga; antes, tentando os nomes de cada época ("1982 Liga
  Malaysia", "1989 Liga Semi-Pro", "1994 Liga Perdana", "1998 Liga Perdana 1"...);
- os artigos dos clubes citados nas temporadas (clubes/): a prova das regras de clubes_mas.py. Redirecionamento é
  seguido (dois títulos que levam ao mesmo artigo dão dois arquivos iguais).

Uso: python coleta/mas-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "mas-1" / "wikipedia"
PAGINAS = {"en_msl": "Malaysia_Super_League", "en_malaysian_league": "Malaysian_League"}
FORA_DOS_CLUBES = re.compile(r"AFC|ASEAN|Asian|rivalry|Cup|Shield|Champions|national|Piala|season|League\b(?! FC)")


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


def candidatos(tp: str) -> list[str]:
    """Títulos possíveis do artigo da temporada, na ordem de tentativa."""
    a = int(tp[:4])
    rot = tp.replace("/", "–")
    if a <= 1988:
        nomes = ["Liga Malaysia", "Malaysian League", "Malaysia League"]
    elif a <= 1993:
        nomes = ["Liga Semi-Pro", "Liga Semi-Pro Divisyen 1", "Malaysian League"]
    elif a <= 1997:
        nomes = ["Liga Perdana", "Malaysian Premier League"]
    elif a <= 2003:
        nomes = ["Liga Perdana 1", "Malaysian Premier League 1"]
    else:
        nomes = ["Malaysia Super League", "Liga Super"]
    return [f"{rot} {n}" for n in nomes]


def clubes() -> list[str]:
    """Os artigos de clube citados nos artigos de temporada (sem as competições)."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        t = f.read_text(encoding="utf-8")
        for alvo in re.findall(r"\[\[([^|\]#]+?(?:F\.C\.|FC|F\.C|F\.A\.|FA|United|City|Football Association|"
                               r"Club|Sports)[^|\]#]*)(?:\|[^\]]*)?\]\]", t):
            if not FORA_DOS_CLUBES.search(alvo):
                alvos.add(alvo.strip())
    return sorted(alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, str(AQUI))
    from campeoes import lista  # noqa: E402
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    for x in lista():
        tp = x["temporada"]
        destino = PASTA / "temporadas" / f"{tp.replace('/', '-')}.txt"
        achou = None
        for titulo in candidatos(tp):
            if baixar(titulo, destino):
                achou = titulo
                break
        print(tp, achou or "404", flush=True)
    for titulo in clubes():
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
