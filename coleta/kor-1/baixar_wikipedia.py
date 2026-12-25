"""Baixa da Wikipédia em inglês a lista de campeões sul-coreanos ("List of South Korean football champions": campeão e
vice de cada ano) e a lista dos artilheiros da K League ("K League Top Scorer Award"), para
data/coleta/kor-1/wikipedia/: segunda fonte do campeão, do vice e do artilheiro.

Com --ko (pendências de fonte, 24/12/2026): as páginas "NNNN년 K리그의 경기 결과" da Wikipédia em coreano, de 1983 a
2012 (todos os jogos da liga, com os autores dos gols ligados aos artigos), e "1985년 K리그" (a artilharia com o
desempate), para data/cache/wikipedia-ko-kor-1/ (fora do git). Servem para os autores que faltam no boletim do portal
(explicacoes.GOL_FALTANDO), para conferir os placares de 1997 (explicacoes.TABELA_RSSSF) e para o nome dos estrangeiros
(nomes_wiki_ko.py, que também baixa os langlinks da API).

Uso: python coleta/kor-1/baixar_wikipedia.py [--ko]
"""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "kor-1" / "wikipedia"
CACHE_KO = RAIZ / "data" / "cache" / "wikipedia-ko-kor-1"
PAGINAS = {"en_campeoes": "List_of_South_Korean_football_champions", "en_artilheiros": "K_League_Top_Scorer_Award"}
PAGINAS_KO = [f"{a}년_K리그의_경기_결과" for a in range(1983, 2013)] + ["1985년_K리그"]

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--ko" in sys.argv:
        for titulo in PAGINAS_KO:
            url = "https://ko.wikipedia.org/w/index.php?title=" + urllib.parse.quote(titulo) + "&action=raw"
            b = pegar(url, CACHE_KO / (urllib.parse.quote(titulo, safe="") + ".txt"), espera=1.5)
            print(titulo, "404" if b is None else f"{len(b)} bytes", flush=True)
    else:
        for nome, titulo in PAGINAS.items():
            b = pegar(f"https://en.wikipedia.org/w/index.php?title={titulo}&action=raw", PASTA / f"{nome}.txt", espera=1.0)
            print(nome, "404" if b is None else f"{len(b)} bytes", flush=True)
