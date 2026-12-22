"""Campeão e vice de cada temporada da liga vietnamita pela lista da RSSSF (data/coleta/vie-1/rsssf/vietchamp.html, a
tabela "Season  Champions  Runners-Up" da liga unificada: "1980    Tổng cục Đường sắt (Hà Nội)   2-1 Công an (Hà
Nội)"; o placar entre os dois, quando o título foi decidido num jogo), de 1980 a 2025/26 (escopo de 22/12/2026, opção
A; 2026/27, em andamento, fica de fora). As ligas do Norte e do Sul (1955-1975) e as regionais de 1976 a 1979 não são
edições; 1988 e 1999 ("no competition") também não.

Sem campeão: 2021 (a lista: "abandoned"). Sem o vice na lista: 1992 e 1997 (vem da tabela; importar.py).

Uso como biblioteca: lista() -> [{"temporada": "1980" | "1999/00", "campeao", "co_campeao", "vice": nome de exibição
ou None, "placar": "2-1" ou "", "sem_campeao": motivo ou ""}]; para conferir: python coleta/vie-1/campeoes.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_vie import clube  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402

MOTIVO = {"2021": "campeonato abandonado (RSSSF: \"abandoned\"; a pandemia de covid-19)"}


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_vie.REGRAS)")
    return c


def _texto() -> str:
    import html
    b = (PASTA / "vietchamp.html").read_bytes()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        t = b.decode("utf-16")
    else:
        try:
            t = b.decode("utf-8")
        except UnicodeDecodeError:   # latin-1, com os acentos em entidades HTML
            t = b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


def lista() -> list[dict]:
    t = _texto()
    # a tabela da liga unificada (a da era colonial, antes, é "Season  Champions Tonkin ... Cochinchine")
    t = t[re.search(r"Season\s+Champions\s+Runners-Up", t).start():t.find("Number of Wins")]
    saida = []
    for linha in t.split("\n")[1:]:
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.*)$", linha)
        if not m or re.search(r"(?i)no competition", m.group(2)):
            continue
        tp = m.group(1)
        if re.search(r"(?i)abandoned", m.group(2)):
            saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None, "placar": "",
                          "sem_campeao": MOTIVO[tp]})
            continue
        # as colunas: o campeão até a 44ª, o placar da 44ª à 48ª, o vice depois
        camp, placar, vice = linha[8:44].strip(), linha[44:48].strip(), linha[48:].strip()
        saida.append({"temporada": tp, "campeao": _c(camp, tp), "co_campeao": None, "vice": _c(vice, tp),
                      "placar": placar, "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["placar"], "|", x["vice"], "|", x["sem_campeao"][:40])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
