"""Campeão de cada temporada da liga do Turcomenistão pela lista da RSSSF (data/coleta/tkm-1/rsssf/turkmchamp.html, de
Karel Stokkermans, atualizada em 1/10/2026), a parte "since independence": 34 títulos, de 1992 a 2026 ("1992    Kopetdag
Ashgabat"). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, desde a independência); a parte
"before independence" (o campeonato da RSS Turcomena, 1937/38 a 1991, uma liga regional sem os clubes que jogavam as
divisões soviéticas) fica de fora. Não houve temporada 1997 nem 1999 separada: a liga passou para outono/primavera em
1997/98 e 1998/99 e voltou ao ano civil em 2000.

A lista não tem o vice (vem da tabela; importar.py). Nenhum ano ficou sem campeão; 1996 não terminou e o Nisa foi
aclamado campeão ("Championship not completely finished. Nisa were acclaimed champions", turkm96.html).

Uso como biblioteca: lista() -> [{"temporada": "1992" | "1997/98", "campeao", "co_campeao", "vice": None, "placar": "",
"sem_campeao": ""}]; para conferir: python coleta/tkm-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_tkm import clube  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_tkm.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (PASTA / "turkmchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1"))).replace("\r", "")
    t = t[t.find("since independence"):t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n")[1:]:
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", linha)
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
