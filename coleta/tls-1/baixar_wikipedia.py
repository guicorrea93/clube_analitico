"""Baixa da Wikipédia em inglês, para data/coleta/tls-1/wikipedia/:
- os artigos da liga: "Liga Futebol Timor-Leste" (en_liga_futebol_timor_leste.txt: a história e os campeões),
  "Liga Futebol Timor-Leste Primeira Divisão" (en_primeira_divisao.txt; "Liga Futebol Amadora" redireciona para ele),
  "Super Liga Timorense" (en_super_liga.txt, 2004 a 2010), "Taça Digicel" (en_taca_digicel.txt) e o do futebol no país;
- o artigo de cada temporada (temporadas/<temporada>.txt), pelos links dos artigos da liga ("2016 Liga Futebol
  Amadora", "2025 Liga Futebol Timor-Leste"...). Quando o mesmo ano tem mais de um artigo (1ª e 2ª divisão), o nome do
  arquivo leva o sufixo ("2019-segunda.txt"). Redirecionamento é seguido;
- as tabelas que os artigos de 2017 e 2018 incluem de outro artigo ("{{:2017 LFA Primeira}}"), e os artigos "2019 LFA
  Primeira" e "2023 LFA Primeira" (TEMPORADAS_EXTRA; o "2023 Liga Futebol Amadora" dá 404): temporadas/<ano>_tabela.txt;
- com --outras, os artigos de temporada da Wikipédia de e fr (OUTRAS_LINGUAS, outras_linguas/<arquivo>.txt; 30/12/2026),
  a segunda fonte dos artilheiros (D-75), a conferência de 2023 (sem artigo en) e o mando de 2017;
- com --clubes, os artigos dos clubes citados nas tabelas e na lista de campeões (clubes/<título>.txt), para a
  identidade (clubes_tls.py).

Uso: python coleta/tls-1/baixar_wikipedia.py [--clubes] [--outras]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "tls-1" / "wikipedia"
PAGINAS = {"en_liga_futebol_timor_leste": "Liga Futebol Timor-Leste",
           "en_primeira_divisao": "Liga Futebol Amadora",
           "en_super_liga": "Super Liga Timorense",
           "en_taca_digicel": "Taça Digicel",
           "en_football_in_timor_leste": "Football in Timor-Leste"}
# artigos de temporada que os artigos da liga não ligam
TEMPORADAS_EXTRA: dict[str, str] = {"2023": "2023 Liga Futebol Timor-Leste"}
# as tabelas da 1ª divisão em artigo à parte: temporada -> título (temporadas/<temporada>_tabela.txt)
TABELAS = {"2017": "2017 LFA Primeira", "2018": "2018 LFA Primeira", "2019": "2019 LFA Primeira",
           "2023": "2023 LFA Primeira"}

# artigos de temporada em outras línguas: arquivo -> (língua, título)
OUTRAS_LINGUAS = {**{f"de_primeira_{a}": ("de", f"Liga Futebol Amadora Primeira Divisão {a}")
                     for a in ("2016", "2017", "2018", "2019", "2021", "2023", "2025")},
                  **{f"fr_championnat_{a}": ("fr", f"Championnat du Timor oriental de football {a}")
                     for a in ("2015-2016", "2017", "2018", "2019", "2021", "2025", "2026")}}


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
    """{"2019": título do artigo} pelos links dos artigos da liga (a 2ª divisão com sufixo)."""
    t = "".join((PASTA / f"{n}.txt").read_text(encoding="utf-8") for n in PAGINAS if (PASTA / f"{n}.txt").exists())
    saida = dict(TEMPORADAS_EXTRA)
    padrao = (r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:Liga Futebol (?:Amadora|Timor-Leste)[^\]|#]*|Super Liga Timorense|"
              r"Taça Digicel))(?=[\]|#])")
    for tit in sorted(set(re.findall(padrao, t))):
        tp = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
        if re.search(r"Segunda|Terceira", tit):
            tp += "-segunda" if "Segunda" in tit else "-terceira"
        elif "Digicel" in tit:
            tp += "-digicel"
        elif "Super Liga" in tit:
            tp += "-superliga"
        if tp in saida and saida[tp] != tit:
            tp += "-b"
        saida[tp] = tit
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nas tabelas das temporadas ("name_XXX=[[...]]") e na lista de campeões do artigo da
    Primeira Divisão (as colunas de campeão, vice e 3º)."""
    alvos = set()
    for f in (PASTA / "temporadas").glob("*.txt"):
        alvos |= set(re.findall(r"name_[^=|\s]+\s*=\s*\[\[([^|\]#]+)", f.read_text(encoding="utf-8")))
    t = (PASTA / "en_primeira_divisao.txt").read_text(encoding="utf-8")
    hist = t[t.find("Championship history"):t.find("==Awards")]
    alvos |= {a for a in re.findall(r"\[\[([^|\]#]+)", hist) if not re.match(r"\d{4} ", a)}
    return sorted(a.strip() for a in alvos)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    ligas = [PASTA / f"{n}.txt" for n in PAGINAS if (PASTA / f"{n}.txt").exists()]
    for tp, titulo in temporadas().items():
        destino = PASTA / "temporadas" / f"{tp}.txt"
        n = baixar(titulo, destino)
        # artigo de temporada que ainda não existe e redireciona para o da liga: não guarda
        if n is not None and any(destino.read_bytes() == f.read_bytes() for f in ligas):
            destino.unlink()
            n = "redireciona para o artigo da liga"
        elif n is not None and any(f != destino and f.read_bytes() == destino.read_bytes()
                                   for f in (PASTA / "temporadas").glob("*.txt")):
            destino.unlink()
            n = "igual a outro artigo já guardado"
        print(tp, titulo, "404" if n is None else (f"{n} bytes" if isinstance(n, int) else n), flush=True)
    for tp, titulo in TABELAS.items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}_tabela.txt")
        print("tabela", tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    if "--outras" in sys.argv[1:]:
        (PASTA / "outras_linguas").mkdir(exist_ok=True)
        for nome, (lingua, titulo) in OUTRAS_LINGUAS.items():
            n = baixar(titulo, PASTA / "outras_linguas" / f"{nome}.txt", lingua=lingua)
            print(nome, "404" if n is None else f"{n} bytes", flush=True)
    if "--clubes" in sys.argv[1:]:
        (PASTA / "clubes").mkdir(exist_ok=True)
        for titulo in clubes():
            n = baixar(titulo, PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt"))
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
