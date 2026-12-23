"""Baixa da Wikipédia em inglês, para data/coleta/afg-1/wikipedia/:
- o artigo da Afghan Premier League (en_afghan_premier_league.txt: 2012 a 2020, os campeões e os links das temporadas),
  o da Afghanistan Champions League (en_afghanistan_champions_league.txt: 2021 em diante), o da antiga liga de Cabul
  (en_kabul_premier_league.txt) e o do futebol no país (en_football_in_afghanistan.txt);
- o artigo de cada temporada (temporadas/<temporada>.txt: "2012.txt", "2024-25.txt"), pelos links dos artigos
  ("2012 Afghan Premier League", "2022 Afghanistan Champions League"...). Quando o mesmo ano tem mais de um artigo,
  o nome do arquivo leva o sufixo da liga ("2013-kabul.txt"). Redirecionamento é seguido;
- os artigos dos clubes (clubes/<título>.txt), para a identidade (clubes_afg.py): os links de clube dos artigos das
  temporadas e da liga (os que terminam em "F.C.", "FC", "SC" ou "Club"), mais os da lista CLUBES.

Uso: python coleta/afg-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "afg-1" / "wikipedia"
PAGINAS = {"en_afghan_premier_league": "Afghan Premier League",
           "en_afghanistan_champions_league": "Afghanistan Champions League",
           "en_kabul_premier_league": "Kabul Premier League",
           "en_football_in_afghanistan": "Football in Afghanistan"}
# artigos de temporada que os artigos da liga não ligam (preenchido depois de ver os artigos, se faltar algum)
TEMPORADAS_EXTRA: dict[str, str] = {}
# clubes sem link nos artigos (ou com o link escrito de outro jeito)
CLUBES = ["Kabul Bank F.C.", "Ordu FC", "Big Bear F.C.", "Pamir Kabul FC", "Maiwand Kabul FC", "Ariana Kabul FC",
          "Toofaan Harirod F.C.", "Toufan Herat FC", "Sarrafan FC", "Esmat Laghmani FC", "Jawanan Perouzi FC",
          "Ettefaq Khanzada FC", "Omar Zawak FC", "Arman FC", "Seramiasht FC", "Shoa Kabul FC", "Solh Kabul F.C."]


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
    """{"2012": título do artigo} pelos links dos artigos da liga (a de Cabul com sufixo)."""
    t = "".join((PASTA / f"{n}.txt").read_text(encoding="utf-8") for n in PAGINAS if (PASTA / f"{n}.txt").exists())
    saida = dict(TEMPORADAS_EXTRA)
    padrao = (r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:Afghan Premier League|Afghanistan Champions League|"
              r"Kabul Premier League))(?=[\]|#])")
    for tit in sorted(set(re.findall(padrao, t))):
        tp = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
        if "Kabul" in tit:
            tp += "-kabul"
        saida[tp] = tit
    return saida


def clubes() -> list[str]:
    """Os títulos dos artigos dos clubes: os links de clube dos artigos (temporadas e liga) e a lista CLUBES."""
    vistos = list(CLUBES)
    arqs = sorted((PASTA / "temporadas").glob("*.txt")) + [PASTA / f"{n}.txt" for n in PAGINAS]
    for arq in arqs:
        if not arq.exists():
            continue
        for tit in re.findall(r"\[\[([^\]|#]+)", arq.read_text(encoding="utf-8")):
            tit = tit.strip()
            if tit not in vistos and re.search(r"(?:\bF\.C\.|\bFC|\bSC|\bClub)$", tit) \
                    and not re.search(r"(?i)football club \(|national|women", tit):
                vistos.append(tit)
    return vistos


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    for tp, titulo in temporadas().items():
        destino = PASTA / "temporadas" / f"{tp}.txt"
        n = baixar(titulo, destino)
        # artigo de temporada que redireciona para o da liga, ou igual a outro já guardado: não guarda
        if n is not None and any(destino.read_bytes() == (PASTA / f"{p}.txt").read_bytes()
                                 for p in PAGINAS if (PASTA / f"{p}.txt").exists()):
            destino.unlink()
            n = "redireciona para o artigo da liga"
        elif n is not None and any(f != destino and f.read_bytes() == destino.read_bytes()
                                   for f in (PASTA / "temporadas").glob("*.txt")):
            destino.unlink()
            n = "igual a outro artigo já guardado"
        print(tp, titulo, "404" if n is None else (f"{n} bytes" if isinstance(n, int) else n), flush=True)
    (PASTA / "clubes").mkdir(parents=True, exist_ok=True)
    for titulo in clubes():
        arq = PASTA / "clubes" / (re.sub(r"[^\w.&-]+", "_", titulo) + ".txt")
        n = baixar(titulo, arq)
        print("clube", titulo, "404" if n is None else f"{n} bytes", flush=True)
