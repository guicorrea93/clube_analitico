"""Baixa da Wikipédia em inglês, para data/coleta/jor-1/wikipedia/:
- o artigo da liga ("Jordanian Pro League", en_jpl.txt: a história, os campeões e os links das temporadas);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "1980.txt", "1991-92.txt", "2020.txt"), pelo nome
  do link ("1980 Jordan League", "1991–92 Jordan League", "2020 Jordanian Pro League"); de 1944 a 1966 só o campeão, de
  1970 a 1979 a lista dos clubes, de 1980 em diante a tabela (módulo "sports table" ou tabela comum, nos anos 90) e, em
  parte, a matriz de resultados;
- os artigos dos clubes citados nas temporadas (clubes/): a prova das regras de clubes_jor.py (os links das linhas da
  tabela "Teams" e dos "name_XXX=" das tabelas). Redirecionamento é seguido.

Uso: python coleta/jor-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "jor-1" / "wikipedia"
PAGINAS = {"en_jpl": "Jordanian_Pro_League"}
FORA_DOS_CLUBES = re.compile(r"AFC|Asian|Cup|Champions|national|National|season|League\b|Stadium|Derby|derby|"
                             r"Association|Governorate|^(Amman|Irbid|Zarqa|Ramtha|Salt|Aqaba|Mafraq|Madaba|Karak|"
                             r"Jerash|Ajloun|Ma'an|Tafilah|Balqa|Jordan)$|"
                             # os links da tabela "Teams" que não são clubes (patrocinadores, cidades, campos de refugiados)
                             r"^(Adidas|Ain Al-Basha|Aqaba Special Economic Zone Authority|As-Salt|Al-Salt|Badiah Gharbiyah|"
                             r"Balqa \(region\)|Burger King|Dinarak|Erreà|Fuheis|Givova|Irbid camp|Jako|Joma|Kelme.*|"
                             r"Malayan Banking Berhad|Nike, Inc\.|Russeifa|Sahab, Jordan|Sahab district|The Galleria Mall|Umniah|"
                             r"Zain Group|it:Zeus Sport|Al-Karak|Al Karak|Al-Wehdat refugee camp|Ar Ramtha|Ar-Ramtha)$")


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
    """{"1991-92": título do artigo} pelos links do artigo da liga."""
    t = (PASTA / "en_jpl.txt").read_text(encoding="utf-8")
    saida = {}
    for tit in sorted(set(re.findall(r"\[\[(\d{4}(?:[–-]\d{2,4})? Jordan[^\]|#]*)", t))):
        saida[re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")] = tit
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nos artigos de temporada: o primeiro link das linhas da tabela "Teams" e os
    "name_XXX=[[...]]" das tabelas."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        t = f.read_text(encoding="utf-8")
        alvos |= set(re.findall(r"(?m)^\|\s*\[\[([^|\]#]+)", t))
        alvos |= set(re.findall(r"name_[^=|\s]+\s*=\s*\[\[([^|\]#]+)", t))
        alvos |= set(re.findall(r"(?m)^\|\s*(?:align=\"?left\"?\s*\|)?\s*\[\[([^|\]#]+)", t))
    return sorted(a.strip() for a in alvos if not FORA_DOS_CLUBES.search(a.strip()))


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "clubes").mkdir(exist_ok=True)
    for titulo in clubes():
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
