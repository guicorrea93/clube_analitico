"""Baixa da Wikipédia em inglês, para data/coleta/nmi-1/wikipedia/:
- os artigos da liga e das competições ligadas (PAGINAS: "Marianas Soccer League 1", a federação, "Football in the
  Northern Mariana Islands", o Marianas Club Championship);
- o artigo de cada temporada (temporadas/<título com _>.txt), pelos links dos artigos da liga ("2010 Northern Mariana
  Championship", "2023 Marianas Soccer League 1"...).
- com --clubes, os artigos dos clubes (clubes/<título com _>.txt; CLUBES), para a identidade (clubes_nmi.py). O
  redirecionamento é seguido e anotado no índice clubes/redirecionamentos.json ("Eleven Tiger FC" -> "Matansa FC").
Redirecionamento é seguido.

Uso: python coleta/nmi-1/baixar_wikipedia.py [--clubes]
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "nmi-1" / "wikipedia"
PAGINAS = {"en_marianas_soccer_league_1": "Marianas Soccer League 1",
           "en_marianas_soccer_league_2": "Marianas Soccer League 2",
           "en_nmifa": "Northern Mariana Islands Football Association",
           "en_football_in_the_northern_mariana_islands": "Football in the Northern Mariana Islands",
           "en_marianas_club_championship": "Marianas Club Championship",
           "en_northern_mariana_islands_national_football_team": "Northern Mariana Islands national football team"}
# padrão dos títulos das temporadas nos links dos artigos
PADRAO = r"\[\[(\d{4}(?:[–-]\d{2,4})?(?: (?:Spring|Fall))? (?:Northern Mariana(?:s| Islands)? Championship|Marianas Soccer League(?: 1)?|M-League)[^\]|#]*)(?=[\]|#])"


def baixar(titulo: str, destino: Path, saltos: int = 3) -> int | None:
    url = "https://en.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo.replace(" ", "_")) + "&action=raw"
    b = pegar(url, destino, espera=1.0)
    if b is None:
        return None
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]|#]+)", b.decode("utf-8", "replace"), flags=re.I)
    if m and saltos:
        destino.unlink()
        if destino.parent.name == "temporadas" and not re.match(r"\d{4}", m.group(1)):
            return None   # temporada sem artigo: redireciona para o da liga, não guarda
        return baixar(m.group(1), destino, saltos - 1)
    return len(b)


def temporadas() -> list[str]:
    vistos: list[str] = []
    for nome in PAGINAS:
        arq = PASTA / f"{nome}.txt"
        if not arq.exists():
            continue
        for tit in re.findall(PADRAO, arq.read_text(encoding="utf-8")):
            tit = tit.strip()
            if tit not in vistos:
                vistos.append(tit)
    return vistos


# os clubes que os artigos de temporada e a lista de campeões ligam (muitos não têm artigo: 404 fica no log)
CLUBES = ["Tan Holdings FC", "Latte FC", "Kanoa FC", "MP United FC (Northern Mariana Islands)", "Matansa FC",
          "Eleven Tiger FC", "IFC Wild Bills", "Inter Godfather's", "Fiesta Inter Saipan", "Paire FC", "L&S/Kyung-Seung",
          "Real Mariana", "Korean One", "Onwell Manufacturing", "Alliance (Northern Marianan football club)", "FC Arirang",
          "Bangladeshi SC", "Pacific Telecom (Northern Marianan football club)", "Multinational FC", "Ol' Aces",
          "Independents (Northern Marianan football club)", "Okadaya FC", "Sun Palace FC", "The Old B Bank FC",
          "Teen Ayuyu", "All Blue FC", "Korean Football Association on Saipan", "Shirley's FC", "Hana FC (Saipan)"]


def clubes() -> None:
    import json
    pasta = PASTA / "clubes"
    pasta.mkdir(parents=True, exist_ok=True)
    redir = {}
    for titulo in CLUBES:
        arq = pasta / (re.sub(r"[^\w.&-]+", "_", titulo) + ".txt")
        n = baixar(titulo, arq)
        if n:
            primeira = arq.read_text(encoding="utf-8", errors="replace")[:3000]
            m = re.search(r"'''([^']+)'''", primeira)
            redir[titulo] = m.group(1) if m else ""
        print("clube", titulo, "404" if n is None else f"{n} bytes", flush=True)
    (pasta / "redirecionamentos.json").write_text(json.dumps(redir, ensure_ascii=False, indent=0), encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["--clubes"]:
        clubes()
        sys.exit()
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    (PASTA / "temporadas").mkdir(parents=True, exist_ok=True)
    for titulo in temporadas():
        arq = PASTA / "temporadas" / (re.sub(r"[^\w.&-]+", "_", titulo) + ".txt")
        n = baixar(titulo, arq)
        print("temporada", titulo, "404" if n is None else f"{n} bytes", flush=True)
