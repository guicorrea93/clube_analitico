"""Campeão, vice, 3º e 4º de cada temporada da liga de Taipé Chinesa pela lista da RSSSF
(data/coleta/tpe-1/rsssf/taiwanchamp.html, "Top-4 Finishes", atualizada em 9/11/2026; "Number of Wins (41)").

Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: as 41 edições da lista, de 1983 a 2025/26): National Football
League (1983 a 2005), Fubon Enterprise Football League (2006 a 2008), Intercity Football League / City A-League /
National Urban League (2009 a 2015/16) e Taiwan Football Premier League (2016/17, que fica com o nome "2017", em diante).
Fica de fora o 1967/68 (Wah Kiu Yat Po, só citado numa nota: a RSSSF só tem dados desde a liga de 1982/83) e o 2026/27,
em andamento. Não há 2003: a 2002/03 cobre o ano. O artigo da Enterprise Football League e o da TFPL na Wikipédia batem
com a lista. 1994: o campeão é o Taipower, como a lista (decisão do Guilherme de 23/12/2026); a tabela da RSSSF tem o Ta
Tung em 1º, que "it would seem ... were later disqualified".

As colunas da lista têm largura fixa (a temporada em 8 caracteres, cada clube em 24).

Uso como biblioteca: lista() -> [{"temporada", "campeao", "vice", "terceiro", "quarto", "co_campeao": None,
"sem_campeao": "", "nomes": [os quatro nomes da lista]}]; para conferir: python coleta/tpe-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_tpe import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "tpe-1"


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_tpe.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "taiwanchamp.html").read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")
    t = t[t.find("Season  Champions"):t.find("Number of Wins")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s", linha)
        if not m or len(linha.strip()) < 10:
            continue
        tp = m.group(1)
        if tp == "2016/17":
            tp = "2017"
        cols = [linha[a:b].strip() for a, b in ((8, 32), (32, 56), (56, 80), (80, 200))]
        assert all(cols), (tp, cols)
        c = [_c(x, tp) for x in cols]
        saida.append({"temporada": tp, "campeao": c[0], "vice": c[1], "terceiro": c[2], "quarto": c[3],
                      "co_campeao": None, "sem_campeao": "", "nomes": cols})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], "|", x["terceiro"], "|", x["quarto"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
