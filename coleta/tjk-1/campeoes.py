"""Campeão de cada temporada da liga do Tajiquistão pela lista da RSSSF (data/coleta/tjk-1/rsssf/tajichamp.html, de
Karel Stokkermans, atualizada em 24/11/2026), a parte "since independence": 35 títulos, de 1992 a 2026 ("1992    Pomir
Dushanbe"). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, desde a independência); a parte
"before independence" (o campeonato da RSS Tajique, 1937 e de 1948 a 1991, uma liga regional sem os clubes que jogavam
as divisões soviéticas) fica de fora. Um campeão por ano, nenhum ano sem campeão.

1995: o campeão é o Pamir Dushanbe, como a lista da RSSSF, a Wikipédia (a temporada e a lista) e a tabela (1º, 67
pontos); a página da temporada (taji95.html) põe "(champion)" no Sitora Dushanbe, que foi 3º (decisão do Guilherme de
23/12/2026: fica o Pamir, com a divergência na observação; importar.TEXTO_TEMPORADA).

A lista não tem o vice (vem da tabela; importar.py).

Uso como biblioteca: lista() -> [{"temporada": "1992", "campeao", "co_campeao", "vice": None, "placar": "",
"sem_campeao": ""}]; para conferir: python coleta/tjk-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_tjk import clube  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_tjk.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (PASTA / "tajichamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1"))).replace("\r", "")
    t = t[t.find("since independence"):t.find("Number of Championships")]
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
