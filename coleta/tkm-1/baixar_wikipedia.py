"""Baixa da Wikipédia em inglês, para data/coleta/tkm-1/wikipedia/:
- o artigo da liga ("Ýokary Liga", en_yokary_liga.txt: a história, os campeões e os links das temporadas);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "1992.txt", "1997-98.txt", "2024.txt"), pelo nome do
  link ("2019 Ýokary Liga"). Redirecionamento é seguido.
- os artigos dos clubes citados nas tabelas das temporadas (clubes/<título>.txt): a prova das regras de clubes_tkm.py
  (os links dos "name_XXX=" das tabelas).

Uso: python coleta/tkm-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "tkm-1" / "wikipedia"
PAGINAS = {"en_yokary_liga": "Ýokary Liga"}
# os nomes que a Wikipédia usa para a liga nos títulos das temporadas
LIGA = r"(?:Ýokary Liga|Yokary Liga|Turkmenistan Higher League|Turkmen Higher League|Turkmenistan League)"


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
    """{"1997-98": título do artigo} pelos links do artigo da liga (só a 1ª divisão)."""
    t = (PASTA / "en_yokary_liga.txt").read_text(encoding="utf-8")
    saida = {}
    for tit in sorted(set(re.findall(r"\[\[(\d{4}(?:[–-]\d{2,4})? " + LIGA + r")(?=[\]|#])", t))):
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
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "clubes").mkdir(exist_ok=True)
    for titulo in clubes():
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
