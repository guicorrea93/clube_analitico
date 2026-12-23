"""Campeão de cada temporada da liga do Bahrein pela lista da RSSSF (data/coleta/bhr-1/rsssf/bahchamp.html: "1957
Muharraq", "2026    Muharraq"; o ano é o final da temporada: 1957 é a 1956/57, 2002 a liga de classificação de
fevereiro a maio de 2002, a 2001/02), de 1956/57 a 2025/26 (escopo de 23/12/2026, opção A: as 70 edições de "Number of
Titles (70, since 1957)"; 2026/27, em andamento, fica de fora). A lista não tem o vice (vem da tabela; importar.py).
Ficam fora o 1931 (Muharraq) e o 1951 (BAPCO), de um torneio com a Força Aérea e empresas, que a RSSSF não conta, e os
anos "not known" (1932-50, 1952-56). Nenhum dos 70 anos ficou sem campeão.

Uso como biblioteca: lista() -> [{"temporada": "1956/57", "campeao", "co_campeao", "vice": nome de exibição ou None,
"sem_campeao": ""}]; para conferir: python coleta/bhr-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_bhr import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "bhr-1"


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_bhr.REGRAS)")
    return c


def temporada(ano_final: int) -> str:
    return f"{ano_final - 1}/{ano_final % 100:02d}"


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "bahchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[:t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4})\s+(.+?)\s*$", linha)
        if not m or int(m.group(1)) < 1957 or re.search(r"(?i)not known", m.group(2)):
            continue
        tp = temporada(int(m.group(1)))
        saida.append({"temporada": tp, "campeao": _c(m.group(2).strip(), tp), "co_campeao": None, "vice": None,
                      "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
