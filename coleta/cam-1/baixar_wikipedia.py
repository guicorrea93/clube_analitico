"""Baixa da Wikipédia em inglês, para data/coleta/cam-1/wikipedia/:
- o artigo da liga ("Cambodian Premier League", en_cpl.txt: a história, os campeões de 1982 em diante e os links das
  temporadas);
- o artigo de cada temporada (temporadas/<temporada com hífen>.txt: "1982.txt", "2023-24.txt"), pelo nome do link
  ("1982 Cambodian League", "2019 C-League", "2023–24 Cambodian Premier League"); só a 1ª divisão (fora "Cambodian
  League 2" e "Cambodian Second League") e só as temporadas terminadas (fora 2026–27 e 2027–28). Redirecionamento é
  seguido; link sem artigo fica como 404 no log;
- os artigos dos clubes citados nas temporadas e no artigo da liga (clubes/<título>.txt): a prova das regras de
  clubes_cam.py (os links dos "name_XXX=[[...]]" das tabelas, os da lista de campeões e os de EXTRAS).

Uso: python coleta/cam-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "cam-1" / "wikipedia"
PAGINAS = {"en_cpl": "Cambodian_Premier_League"}
EM_ANDAMENTO = {"2026-27", "2027-28"}
# artigos de clube que não estão nas tabelas das temporadas (os nomes antigos e os da lista de campeões)
EXTRAS = ["Hello United", "Samart United", "Phnom Penh Empire", "Royal Cambodian Armed Forces FC", "Tiffy Army FC",
          "Ministry of Interior FA", "Kampong Cham FC", "National Police Commissary FC", "Boeung Ket FC",
          "Build Bright United FC", "Svay Rieng FC", "Preah Khan Reach Svay Rieng FC", "Angkor Tiger FC",
          "Cambodian Tiger FC", "Electricite du Cambodge FC", "Nagaworld FC", "Khemara Keila FC", "Visakha FC"]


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
    """{"2023-24": título do artigo} pelos links do artigo da liga (só a 1ª divisão)."""
    t = (PASTA / "en_cpl.txt").read_text(encoding="utf-8")
    saida: dict[str, str] = {}
    padrao = r"\[\[(\d{4}(?:[–-]\d{2,4})? (?:Cambodian League|C-League|Cambodian Premier League))(?=[\]|#])"
    for tit in sorted(set(re.findall(padrao, t))):
        tp = re.match(r"(\d{4}(?:[–-]\d{2,4})?)", tit).group(1).replace("–", "-")
        if tp in EM_ANDAMENTO:
            continue
        # 2019 tem dois links ("2019 C-League" e "2019 Cambodian League"): fica o "Cambodian League" (o da tabela)
        if tp in saida and "C-League" in tit:
            continue
        saida[tp] = tit
    return saida


def clubes() -> list[str]:
    """Os artigos de clube citados nas tabelas dos artigos de temporada ("name_XXX=[[...]]"), no artigo da liga e em
    EXTRAS."""
    alvos = set(EXTRAS)
    for f in (PASTA / "temporadas").glob("*.txt"):
        alvos |= set(re.findall(r"name_[^=|\s]+\s*=\s*\[\[([^|\]#]+)", f.read_text(encoding="utf-8")))
    alvos |= set(re.findall(r"\[\[([^|\]#]+(?:FC|F\.C\.|Club|United|Ministry)[^|\]#]*)", (PASTA / "en_cpl.txt").read_text(encoding="utf-8")))
    return sorted({a.strip() for a in alvos} - {""} - {a.strip() for a in alvos if re.match(r"\d{4}|AFC|ASEAN|.*Province", a.strip())})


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
