"""Campeão de cada temporada da liga do Líbano pela lista da RSSSF (data/coleta/lib-1/rsssf/lebchamp.html, de Atsushi
Fujioka, atualizada em 02/08/2026: "1934  Al-Nahda", "2026  Al-Ansar"; o ano é o final da temporada: 1934 é a 1933/34,
1963 a 1962/63, 1988 a 1987/88), de 1933/34 a 2025/26 (escopo de 23/12/2026, opção A: as 64 edições de "Number of Wins
(64)" e as duas sem campeão, 2000/01 ("withheld": anulada pelo escândalo de manipulação) e 2019/20 ("abandoned": parada
em janeiro de 2020 e cancelada em maio). Os anos "no competition" (1939/40, 1949/50, 1951/52, 1952/53, 1957/58 a
1959/60, 1961/62, 1963/64, 1965/66, 1967/68, 1970/71, 1971/72, 1973/74, 1975/76 a 1986/87 e 1988/89) não viram
edição; 2026/27, em andamento, fica de fora. O rótulo da temporada é o da Wikipédia e do ogol (1933/34...).

A lista marca com "[*]" os 3 títulos da American University (1934/35, 1936/37, 1937/38) e os 2 do Al-Nijmeh (1972/73,
1974/75) que "parecem não oficiais" ("apparently unofficial"), mas conta os cinco nos 64; a Wikipédia também. Decisão
do Guilherme (23/12/2026): ficam oficiais (oficial = "sim"), com a observação ("nao_oficial_rsssf"). A lista não tem o
vice (vem da tabela; importar.py).

Uso como biblioteca: lista() -> [{"temporada": "1933/34", "campeao", "co_campeao", "vice": nome de exibição ou None,
"sem_campeao": motivo ou "", "nao_oficial_rsssf": bool}]; para conferir: python coleta/lib-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_lib import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "lib-1"
MOTIVO = {
    "2000/01": "temporada anulada pelo escândalo de manipulação de resultados (RSSSF: \"withheld\", \"Season annulled\"; "
               "Wikipédia: \"Abandoned\"): o título foi dado primeiro ao Tadamon, depois ao Nejmeh e ao Ansar, e em outubro "
               "de 2001 a federação cancelou o campeonato (sem campeão, sem rebaixamento)",
    "2019/20": "temporada parada em 21/01/2020 pelos protestos e cancelada em 28/05/2020 pela covid-19, com todos os "
               "resultados anulados (RSSSF: \"abandoned\"; Wikipédia: \"Abandoned\")",
}


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_lib.REGRAS)")
    return c


def temporada(ano_final: int) -> str:
    return f"{ano_final - 1}/{ano_final % 100:02d}"


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "lebchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("utf-8", "replace")))
    t = t[:t.find("Number of Wins")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4})\s+(.+?)\s*$", linha)
        if not m or re.search(r"(?i)no competition", m.group(2)):
            continue
        tp = temporada(int(m.group(1)))
        nome = m.group(2)
        if tp in MOTIVO:
            assert re.search(r"(?i)withheld|abandoned", nome), (tp, nome)
            saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None,
                          "sem_campeao": MOTIVO[tp], "nao_oficial_rsssf": False})
            continue
        marca = "[*]" in nome
        nome = nome.replace("[*]", "").strip()
        saida.append({"temporada": tp, "campeao": _c(nome, tp), "co_campeao": None, "vice": None, "sem_campeao": "",
                      "nao_oficial_rsssf": marca})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["sem_campeao"][:40], "|", "[*]" if x["nao_oficial_rsssf"] else "")
    print(len(xs), Counter(x["campeao"] for x in xs if x["campeao"]).most_common())
