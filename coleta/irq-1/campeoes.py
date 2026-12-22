"""Campeão de cada temporada da liga iraquiana pela lista da RSSSF (data/coleta/irq-1/rsssf/iraqchamp.html, partes
"League of Iraqi Clubs" e "Premier League": "1974/75   Al-Tayaran"), de 1974/75 em diante (escopo de 22/12/2026, opção
A: a liga nacional, criada em 18/08/1974; a liga de Bagdá, de 1948 a 1973, e a liga dos institutos de 1973/74 ficam de
fora). A lista não tem o vice (vem da tabela; importar.py).

Sem campeão (a lista: "abandoned"): 1984/85, 2002/03 e 2003/04 (a guerra de 2003), 2013/14, 2019/20 e "2020" (a covid;
a temporada curta recomeçada em janeiro de 2020 também foi abandonada).

Uso como biblioteca: lista() -> [{"temporada": "1974/75" | "2020", "campeao", "co_campeao", "vice": nome de exibição ou
None, "sem_campeao": motivo ou ""}]; para conferir: python coleta/irq-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_irq import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "irq-1"
MOTIVO = {
    "1984/85": "campeonato abandonado (RSSSF: \"abandoned\"; \"no official champions were declared\")",
    "2002/03": "campeonato abandonado pela guerra de 2003 (RSSSF: \"abandoned\")",
    "2003/04": "campeonato abandonado (RSSSF: \"abandoned\")",
    "2013/14": "campeonato abandonado (RSSSF: \"abandoned\")",
    "2019/20": "campeonato abandonado depois de cinco semanas (RSSSF: \"league abandoned after five weeks\")",
    "2020": "campeonato curto de 2020, suspenso pela covid e abandonado em 3 de junho (RSSSF: \"season suspended due "
            "to Covid-19 pandemic and abandoned on Jun 3\")",
}


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_irq.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "iraqchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[t.find("League of Iraqi Clubs"):t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.+?)\s*$", linha)
        if not m:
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
    for x in lista():
        print(x["temporada"], "|", x["campeao"], "|", x["sem_campeao"][:40])
