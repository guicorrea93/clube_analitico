"""Baixa da Wikipédia em inglês, para data/coleta/bhr-1/wikipedia/:
- o artigo da liga ("Bahraini Premier League", en_bahraini_premier_league.txt: a história, os campeões e os links das
  temporadas);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "2008-09.txt", "2023-24.txt"), pelo nome do link
  ("2008–09 Bahraini Premier League", "2023–24 Bahraini Premier League");
- com --clubes, os artigos dos clubes citados nas tabelas das temporadas (clubes/; os links dos "name_XXX="), mais os
  dos campeões antigos sem link nas tabelas (CLUBES_EXTRA: o Al-Arabi de 1974/75, o Al-Nasr de 1958/59) e, da Wikipédia
  em árabe, os artigos de clube de CLUBES_AR (clubes_ar/; o do Al-Najma tem a linhagem Al-Arabi > Al-Wehda > Al-Hilal >
  Al-Najma); o artigo da liga em árabe (PAGINAS_AR: "ar_الدوري_البحريني_الممتاز.txt", com a lista dos artilheiros).
  Redirecionamento é seguido.

Uso: python coleta/bhr-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "bhr-1" / "wikipedia"
PAGINAS = {"en_bahraini_premier_league": "Bahraini Premier League"}
# da Wikipédia em árabe: o artigo da liga, com a lista dos artilheiros ("الهدافين"; D-312, BHR1-005)
PAGINAS_AR = {"ar_الدوري_البحريني_الممتاز": "الدوري البحريني الممتاز"}
# artigos de temporada que o artigo da liga não liga (preenchido depois de ver o artigo, se faltar algum)
TEMPORADAS_EXTRA: dict[str, str] = {}
CLUBES_EXTRA = ["Al-Arabi (Bahraini football club)", "Al-Nasr SC (Bahrain)", "Jidhafs", "Football in Bahrain"]
CLUBES_AR = ["نادي النصر (البحرين)", "نادي العربي (البحرين)", "نادي الوحدة (البحرين)", "نادي الهلال (البحرين)",
             "نادي القادسية (البحرين)", "نادي الخليج (البحرين)", "نادي النجمة (البحرين)", "نادي الاتفاق (البحرين)",
             "نادي التضامن (البحرين)", "نادي الشباب (البحرين)", "نادي الاتحاد (البحرين)", "نادي الساحل (البحرين)"]


def baixar(titulo: str, destino: Path, saltos: int = 3, lingua: str = "en") -> int | None:
    url = f"https://{lingua}.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#(?:REDIRECT|تحويل)\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        return baixar(m.group(1), destino, saltos - 1, lingua)
    return len(b)


def temporadas() -> dict[str, str]:
    """{"2008-09": título do artigo} pelos links do artigo da liga (só a 1ª divisão)."""
    t = (PASTA / "en_bahraini_premier_league.txt").read_text(encoding="utf-8")
    saida = dict(TEMPORADAS_EXTRA)
    # os nomes mudam: "Premier League", "Classification (Soccer) League" (2002 e 2008/09), "First Division League" (2009/10
    # a 2017/18, o nome de então da 1ª divisão)
    padrao = (r"\[\[(\d{4}(?:[–-]\d{2,4})? Bahrain(?:i)? (?:Premier League|Classification (?:Soccer )?League|"
              r"First Division League))(?=[\]|#])")
    for tit in sorted(set(re.findall(padrao, t))):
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
    for nome, titulo in PAGINAS_AR.items():
        n = baixar(titulo, PASTA / f"{nome}.txt", lingua="ar")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(exist_ok=True)
    for tp, titulo in temporadas().items():
        n = baixar(titulo, PASTA / "temporadas" / f"{tp}.txt")
        print(tp, titulo, "404" if n is None else f"{n} bytes", flush=True)
    if "--clubes" in sys.argv[1:]:
        (PASTA / "clubes").mkdir(exist_ok=True)
        for titulo in clubes() + CLUBES_EXTRA:
            n = baixar(titulo, arquivo(titulo))
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
        for titulo in CLUBES_AR:
            destino = PASTA / "clubes_ar" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")
            n = baixar(titulo, destino, lingua="ar")
            print(titulo, "404" if n is None else f"{n} bytes", flush=True)
