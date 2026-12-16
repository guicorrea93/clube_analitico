"""Baixa da Wikipédia em inglês, para data/coleta/uzb-1/wikipedia/:
- o artigo da liga ("Uzbekistan Super League", en_super_league.txt: história, campeões e os links das temporadas);
- o artigo de cada temporada (temporadas/<ano>.txt, com a tabela final e, nas mais novas, a matriz de resultados):
  "1992 Uzbek League" ... "2017 Uzbek League" e "2018 Uzbekistan Super League" em diante (os nomes dos links do artigo
  da liga);
- os artigos dos clubes citados nas temporadas (clubes/): a prova das regras de clubes_uzb.py. Redirecionamento é
  seguido (dois títulos que levam ao mesmo artigo dão dois arquivos iguais).

Uso: python coleta/uzb-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "uzb-1" / "wikipedia"
PAGINAS = {"en_super_league": "Uzbekistan_Super_League"}
FORA_DOS_CLUBES = re.compile(r"AFC|Asian|Cup|Champions|national|season|League\b|Liga\b|Stadium|Derby|derby")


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


def candidatos(ano: int) -> list[str]:
    """Títulos possíveis do artigo da temporada, na ordem de tentativa."""
    nomes = ["Uzbek League", "Uzbekistan Super League"] if ano <= 2017 else ["Uzbekistan Super League", "Uzbek League"]
    return [f"{ano} {n}" for n in nomes]


def clubes() -> list[str]:
    """Os artigos de clube citados nos artigos de temporada (sem as competições)."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        t = f.read_text(encoding="utf-8")
        for alvo in re.findall(r"\[\[((?:FC|PFC|FK|PFK|FA|SKA|MHSK|CSKA|Dinamo|Lokomotiv)\b[^|\]#]*|[^|\]#]+?\b(?:FC|F\.C\.|FK|PFK))"
                               r"(?:\|[^\]]*)?\]\]", t):
            if not FORA_DOS_CLUBES.search(alvo):
                alvos.add(alvo.strip())
    return sorted(alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    for ano in range(1992, 2027):
        destino = PASTA / "temporadas" / f"{ano}.txt"
        achou = None
        for titulo in candidatos(ano):
            if baixar(titulo, destino):
                achou = titulo
                break
        print(ano, achou or "404", flush=True)
    for titulo in clubes():
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
