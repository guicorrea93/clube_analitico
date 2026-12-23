"""Campeão de cada temporada da Philippines Football League pela lista da RSSSF (data/coleta/phi-1/rsssf/philchamp.html),
de 2017 a 2025/26 (escopo aprovado pelo Guilherme em 23/12/2026, opção A: só a PFL, as 8 edições da contagem "Number of
Wins PFL (8; since 2017)").

A lista vem em blocos: a lista "nacional" antiga (1911 a 2014/15: torneios de clubes de Manila, seleções provinciais e
o PFF National Men's Club Championship), o bloco "Philippines Football League" e, depois, as ligas de Manila (a Manila
Football League e a UFL, de 2009/10 a 2016). Só o bloco da PFL entra; nele, "2021 not held" (a covid) e "2026/27"
(sem campeão, em andamento) ficam de fora. Em 2017 a linha traz também a final ("Ceres-Negros FC (Bacolod City)  4-1
Global Cebu FC (Cebu)"): o vice é o perdedor da final; nas outras, o vice vem da tabela (importar.py).

Uso como biblioteca: lista() -> [{"temporada": "2017" | "2022/23", "campeao", "co_campeao", "vice", "placar",
"sem_campeao", "campeao_motivo", "nome_campeao", "nome_vice"}]; para conferir: python coleta/phi-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_phi import clube  # noqa: E402
from explicacoes import CAMPEAO  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_phi.REGRAS)")
    return c


def _texto() -> str:
    t = (PASTA / "philchamp.html").read_bytes().decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


def lista() -> list[dict]:
    t = _texto()
    i = t.find("\nPhilippines Football League\n")
    t = t[i:t.find("Number of Wins PFL", i)]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", linha)
        if not m or re.search(r"(?i)not held", m.group(2)):
            continue
        tp, resto = m.group(1), m.group(2)
        final = re.match(r"^(.*?)\s+(\d+)-(\d+)\s+(.*)$", resto)
        nome_c, nome_v, placar = (final.group(1), final.group(4), f"{final.group(2)}-{final.group(3)}") if final \
            else (resto, None, "")
        saida.append({"temporada": tp, "campeao": _c(nome_c, tp), "vice": _c(nome_v, tp), "co_campeao": None,
                      "placar": placar, "sem_campeao": "", "campeao_motivo": "",
                      "nome_campeao": re.sub(r"\s+", " ", nome_c).strip(),
                      "nome_vice": re.sub(r"\s+", " ", nome_v).strip() if nome_v else None})
    for x in saida:
        if x["temporada"] in CAMPEAO:
            x["campeao"], x["campeao_motivo"] = CAMPEAO[x["temporada"]]
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], x["placar"], "|", x["nome_campeao"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
