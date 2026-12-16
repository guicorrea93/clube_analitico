"""Campeão, vice e 3º de cada temporada da liga malaia pela lista da RSSSF (data/coleta/mas-1/rsssf/malaychamp.html,
"Season  Champions  Runners-Up  Third", colunas separadas por dois espaços ou mais), de 1982 em diante (escopo de
16/12/2026: 1982 é o ano do troféu da liga; 1979 a 1981, a fase de classificação da Malaysia Cup, ficam de fora).
2025/26 sem vice nem 3º na lista (vêm da tabela; importar.py).

Uso como biblioteca: lista() -> [{"temporada": "1982" | "2005/06", "campeao", "vice", "terceiro": nome de exibição ou
None}]; para conferir: python coleta/mas-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_mas import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "mas-1"


def _c(txt: str, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_mas.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "malaychamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[t.find("Malaysian League"):t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.+?)\s*$", linha)
        if not m:
            continue
        tp = m.group(1)
        partes = re.split(r"\s{2,}", m.group(2)) + [None, None]
        saida.append({"temporada": tp, "campeao": _c(partes[0], tp), "vice": _c(partes[1], tp), "terceiro": _c(partes[2], tp)})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in lista():
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], "|", x["terceiro"])
