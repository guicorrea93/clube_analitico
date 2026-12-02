"""Campeão e vice de cada temporada da liga iraniana pela Wikipédia em inglês ("List of Iranian football champions", em
data/coleta/irn-1/wikipedia/en_campeoes.txt), conferidos com a lista da RSSSF (iranchamp.html).

A tabela da Wikipédia tem uma linha por temporada, com as células numa linha só ("| [[1970–71 Local League|1970–71]] ||
Taj (1) || Pas Tehran || ...") ou uma por linha (2017/18 em diante); "Not completed" marca 1978/79 e 2025/26. A RSSSF
chama de "1993" a temporada que a Wikipédia chama de 1993–94.

Uso como biblioteca: lista() -> [{"temporada": "1970/71", "fim": 1971, "campeao": nome de exibição ou None, "vice": ...,
"terceiro": texto da Wikipédia, "situacao": "" | "não concluída"}]; rsssf() -> {fim: (campeão, vice)}.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_irn import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "irn-1"


def _limpa(cel: str) -> str:
    cel = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", cel, flags=re.S)
    cel = re.sub(r'^\s*(bgcolor|style)="?[^|"]*"?\s*\|', "", cel)
    cel = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", cel)
    cel = re.sub(r"'''?|\{\{[^}]*\}\}|\(\d+\)", "", cel)
    return cel.strip()


def _c(txt: str, fim: int) -> str:
    c = clube(txt, fim)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({fim})")
    return c


def lista() -> list[dict]:
    t = (DADOS / "wikipedia" / "en_campeoes.txt").read_text(encoding="utf-8")
    t = t[t.find("===Local League"):t.find("===Notes===")]
    saida = []
    for bloco in re.split(r"\n\|-[^\n]*", t):
        m = re.search(r"\[\[[^|\]]*\|(\d{4})[–-](\d{2}|\d{4})\]\]", bloco)   # "1999–2000"
        if not m:
            continue
        ini = int(m.group(1))
        tp = f"{ini}/{(ini + 1) % 100:02d}"
        if "Not completed" in bloco:
            saida.append({"temporada": tp, "fim": ini + 1, "campeao": None, "vice": None, "terceiro": "",
                          "situacao": "não concluída"})
            continue
        resto = bloco[m.end():]
        cel = [_limpa(c) for c in re.split(r"\|\||\n\|", resto) if _limpa(c)]
        saida.append({"temporada": tp, "fim": ini + 1, "campeao": _c(cel[0], ini + 1), "vice": _c(cel[1], ini + 1),
                      "terceiro": cel[2], "situacao": ""})
    return saida


def rsssf() -> dict[int, tuple[str | None, str | None]]:
    b = (DADOS / "rsssf" / "iranchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[t.find("Regional League"):t.find("Notes:")]
    saida = {}
    for m in re.finditer(r"^(\d{4})(?:/(\d{2}))?\s+(.+?)\s*$", t, flags=re.M):
        ini = int(m.group(1))
        fim = ini + 1   # "1993" é a 1993/94
        txt = re.sub(r"\[.*", "", m.group(3)).strip()
        if re.search(r"(?i)not held|not completed|abandoned", txt):
            saida[fim] = (None, None)
            continue
        partes = [p for p in re.split(r"\s{2,}(?:\d+-\d+\s+)?", txt) if p]
        if len(partes) == 2:
            saida[fim] = (_c(partes[0], fim), _c(partes[1], fim))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    r = rsssf()
    for x in lista():
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], "|", x["situacao"],
              "" if r.get(x["fim"], "?") == (x["campeao"], x["vice"]) else f"<< RSSSF: {r.get(x['fim'], '?')}")
