"""Campeão de cada temporada da liga do Quirguistão pela lista da RSSSF (data/coleta/kgz-1/rsssf/kyrgchamp.html, de
Erlan Manaschev e Pavel Luzanov, atualizada em 5/11/2026), a parte "as independent championship": 35 títulos, de 1992 a
2026 ("1992    Alga Bishkek"), um por ano civil. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026,
desde a independência); a parte de antes (o campeonato da RSS Quirguiz, 1934 a 1991, um torneio regional sem os clubes
que jogavam as divisões soviéticas) fica de fora.

A lista não tem o vice (vem da tabela; importar.py). Nenhum ano ficou sem campeão. A contagem da RSSSF ("Number of
Championships (35; since 1992)"): Dordoy 13 (com o Dordoy-Dinamo Naryn), Alay 4, Alga 4 (com o SKA-PVO), Abdish-Ata 3,
CAG-Dinamo 3 (com o Dinamo e o CAG-Dinamo-MVD), Bars 2, Kant-Oil 2 e 1 para o Alga-RIIF, o Jashtyk Ak Altyn, o
Metallurg Kadamjay e o Neftchi. O título de 1993 do Alga-RIIF (o time principal do Alga) conta para o Alga Bishkek
(decisão do Guilherme de 24/12/2026; clubes_kgz.py).

Uso como biblioteca: lista() -> [{"temporada": "1992", "campeao", "co_campeao", "vice": None, "placar": "",
"sem_campeao": ""}]; para conferir: python coleta/kgz-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_kgz import clube  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_kgz.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (PASTA / "kyrgchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1"))).replace("\r", "")
    t = t[t.find("as independent championship"):t.find("Number of Championships (35")]
    saida = []
    for linha in t.split("\n")[1:]:
        m = re.match(r"^(\d{4})\s+(\S.*?)\s*$", linha)
        if not m:
            continue
        tp = m.group(1)
        saida.append({"temporada": tp, "campeao": _c(m.group(2), tp), "co_campeao": None, "vice": None, "placar": "",
                      "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
