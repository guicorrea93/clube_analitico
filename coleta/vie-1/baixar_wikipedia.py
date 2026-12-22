"""Baixa da Wikipédia em inglês, para data/coleta/vie-1/wikipedia/:
- o artigo da liga ("V.League 1", en_vleague1.txt: a história, os campeões e os links das temporadas);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "1980.txt", "1999-2000.txt", "2023-24.txt"), pelo
  nome do link ("1980 V-League", "1999–2000 V-League", "2014 V.League 1"); de 1980 a 1996 as tabelas dos grupos, de 1997
  em diante a tabela (módulo "sports table") e, de 2011 em diante, a matriz de resultados;
- os artigos dos clubes citados nas temporadas (clubes/): a prova das regras de clubes_vie.py (os links dos
  "name_XXX=" das tabelas). Redirecionamento é seguido.

Uso: python coleta/vie-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "vie-1" / "wikipedia"
PAGINAS = {"en_vleague1": "V.League_1"}
# os artigos das temporadas que o artigo da liga não liga (o link dele vai para o redirecionamento com outro nome)
TEMPORADAS_EXTRA = {"1999-2000": "1999–2000 V-League", "2000-01": "2000–01 V-League", "2001-02": "2001–02 V-League",
                    "2023-24": "2023–24 V.League 1", "2024-25": "2024–25 V.League 1"}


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


def temporadas() -> dict[str, str]:
    """{"1999-2000": título do artigo} pelos links do artigo da liga (só a 1ª divisão: "V-League", "V.League 1")."""
    t = (PASTA / "en_vleague1.txt").read_text(encoding="utf-8")
    saida = dict(TEMPORADAS_EXTRA)
    for tit in sorted(set(re.findall(r"\[\[(\d{4}(?:[–-]\d{2,4})? V(?:-League|\.League 1))(?=[\]|#])", t))):
        saida[re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")] = tit
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nas tabelas dos artigos de temporada ("name_XXX=[[...]]")."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        alvos |= set(re.findall(r"name_[^=|\s]+\s*=\s*\[\[([^|\]#]+)", f.read_text(encoding="utf-8")))
    return sorted(a.strip() for a in alvos)


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "clubes").mkdir(exist_ok=True)
    for titulo in clubes():
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
