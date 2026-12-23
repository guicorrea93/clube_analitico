"""Campeão de cada temporada da Primeira Divisão de Timor-Leste pela lista da RSSSF
(data/coleta/tls-1/rsssf/oosttimchamp.html, atualizada em 23/07/2026), de 2016 a 2026 (escopo aprovado pelo
Guilherme em 23/12/2026, opção A: só a liga nacional atual, as 8 edições da contagem "Number of Wins (8, since 2015)").

A lista vem em blocos: o Campeonato Provincial da colônia portuguesa (1973 e 1974), o "National Championship" (2001 e
2004, campeão "not known") e a "Superliga" (2006, "not known"), que ficam de fora; os blocos "Liga Futebol Amadora -
Primeira Divisaun" (2015/16 a 2024) e "Liga Futebol de Timor Leste - Primeira Divisaun" (2025 e 2026), que entram,
sem os anos "not held" (2020, 2022 e 2024: a Copa FFTL, uma copa, no lugar em 2020 e 2024); e o Campeonato Militar
de 1973 (fora). A temporada "2015/16" da RSSSF é a "2016" do pacote (decisão do Guilherme: a Faze Apuramentu, de
dezembro de 2015 a janeiro de 2016, fica de fora, e a Primeira Divisaun foi de fevereiro a julho de 2016). O vice
vem da tabela (importar.py).

Uso como biblioteca: lista() -> [{"temporada": "2016", "campeao", "co_campeao", "vice", "placar", "sem_campeao",
"campeao_motivo", "nome_campeao", "nome_vice"}]; para conferir: python coleta/tls-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_tls import clube  # noqa: E402
from explicacoes import CAMPEAO  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402

# a temporada da lista -> a do pacote
TEMPORADA = {"2015/16": "2016"}


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_tls.REGRAS)")
    return c


def _texto() -> str:
    t = (PASTA / "oosttimchamp.html").read_bytes().decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


def lista() -> list[dict]:
    t = _texto()
    i = t.find("\nLiga Futebol Amadora - Primeira Divisaun\n")
    t = t[i:t.find("Number of Wins", i)]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", linha)
        if not m or re.search(r"(?i)not held|not known", m.group(2)):
            continue
        tp = TEMPORADA.get(m.group(1), m.group(1))
        nome = re.sub(r"\s+", " ", m.group(2)).strip()
        saida.append({"temporada": tp, "campeao": _c(nome, tp), "vice": None, "co_campeao": None, "placar": "",
                      "sem_campeao": "", "campeao_motivo": "", "nome_campeao": nome, "nome_vice": None})
    for x in saida:
        if x["temporada"] in CAMPEAO:
            x["campeao"], x["campeao_motivo"] = CAMPEAO[x["temporada"]]
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["nome_campeao"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
