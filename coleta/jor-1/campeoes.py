"""Campeão de cada temporada da liga jordaniana pela lista da RSSSF (data/coleta/jor-1/rsssf/jordchamp.html: "1944
Al-Faysali", "1991/92 Al-Wahdat"), de 1944 a 2025/26 (escopo de 22/12/2026, opção A; 2026/27, em andamento, fica de
fora). A lista não tem o vice (vem da tabela; importar.py). Os anos "not held" (1948, 1953, 1957, 1958, 1967 a 1969 e
2019/20) não são edições.

Sem campeão: 1998 (a lista: "apparently abandoned").

Uso como biblioteca: lista() -> [{"temporada": "1944" | "1991/92", "campeao", "co_campeao", "vice": nome de exibição
ou None, "sem_campeao": motivo ou ""}]; para conferir: python coleta/jor-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_jor import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "jor-1"
MOTIVO = {"1998": "campeonato abandonado (RSSSF: \"apparently abandoned\")"}


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_jor.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "jordchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[:t.find("Number of Wins")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.+?)\s*$", linha)
        if not m or re.search(r"(?i)not held", m.group(2)):
            continue
        tp = m.group(1)
        if re.search(r"(?i)abandoned", m.group(2)):
            saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None, "sem_campeao": MOTIVO[tp]})
            continue
        saida.append({"temporada": tp, "campeao": _c(m.group(2).strip(), tp), "co_campeao": None, "vice": None,
                      "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["sem_campeao"][:40])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
