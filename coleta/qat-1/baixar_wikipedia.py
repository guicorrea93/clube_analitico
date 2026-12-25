"""Baixa da Wikipédia em inglês, para data/coleta/qat-1/wikipedia/:
- o artigo da liga ("Qatar Stars League", en_qsl.txt: campeões por clube, história) e os de algumas temporadas
  (en_2003_04.txt...: a terceira fonte onde a RSSSF e o ogol discordam);
- os artigos dos clubes, em clubes/: a prova das regras de clubes_qat.py (trocas de nome, fusões). Redirecionamento é
  seguido.
Para data/cache/wiki-qat-1/ (fora do git; pendência de fonte de 25/12/2026): os artigos de todas as temporadas de
1972/73 a 2011/12 (en_<fim>.txt; a caixa "top_goalscorer" confere os artilheiros publicados) e o da temporada 2011/12
do Al-Sadd (as datas dos jogos adiados de 2011/12). Nenhum tem os jogos das temporadas antigas (nem os da Wikipédia ar).

Uso: python coleta/qat-1/baixar_wikipedia.py
"""
from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "qat-1" / "wikipedia"
PAGINAS = {"en_qsl": "Qatar_Stars_League"}
# temporadas em que a RSSSF e o ogol discordam ou a tabela da RSSSF não fecha com os jogos (terceira fonte)
for _ini in (2003, 2009, 2010, 2011, 2016, 2025):
    PAGINAS[f"en_{_ini}_{(_ini + 1) % 100:02d}"] = f"{_ini}–{(_ini + 1) % 100:02d}_Qatar_Stars_League"
CLUBES = ["Al-Sadd SC", "Al-Rayyan SC", "Al-Arabi SC (Qatar)", "Al Ahli SC (Doha)", "Al-Gharafa SC", "Al-Wakrah SC",
          "Al-Khor SC", "Qatar SC", "Al-Duhail SC", "El Jaish SC", "Al-Sailiya SC", "Al-Kharaitiyat SC", "Umm Salal SC",
          "Al-Shamal SC", "Al-Shahania SC", "Al-Markhiya SC", "Muaither SC", "Al-Mesaimeer SC"]


def arquivo(titulo: str) -> Path:
    return PASTA / "clubes" / (re.sub(r"[^\w.-]+", "_", titulo).strip("_") + ".txt")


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


CACHE = AQUI.parent.parent / "data" / "cache" / "wiki-qat-1"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for fim in range(1973, 2013):
        n = baixar(f"{fim - 1}–{fim % 100:02d} Qatar Stars League", CACHE / f"en_{fim}.txt")
        print(f"temporada {fim}", "404" if n is None else f"{n} bytes", flush=True)
    baixar("2011–12 Al Sadd SC season", CACHE / "en_2011_12_Al_Sadd_SC_season.txt")
    for nome, titulo in PAGINAS.items():
        n = baixar(titulo, PASTA / f"{nome}.txt")
        print(nome, "404" if n is None else f"{n} bytes", flush=True)
    for titulo in CLUBES:
        n = baixar(titulo, arquivo(titulo))
        print(titulo, "404" if n is None else f"{n} bytes", flush=True)
