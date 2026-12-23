"""Campeão de cada edição da 1ª divisão da Índia pela lista da RSSSF (data/coleta/ind-1/rsssf/indiachamp.html, "India -
List of National Champions", atualizada em 10/07/2026), com as decisões do Guilherme de 23/12/2026.

A lista tem duas partes:
- "NFL" e "I-League": 26 títulos, de 1996/97 (JCT Mills) a 2021/22 (Gokulam Kerala). A RSSSF põe a 2006/07 sob o
  título "I-League" e chama de "2015", "2016" e "2017" as temporadas 2014/15, 2015/16 e 2016/17 (ROTULO). Para a
  Wikipédia, a I-League começa em 2007/08 e a 2006/07 é a última NFL: o pacote segue a Wikipédia no nome da liga, o que
  não muda o campeão.
- "ISL": 12 títulos de 2014 a 2025/26, sempre o vencedor do playoff ("shared top level status between 2014 and 2022").

Regra do campeão da ISL (decisão do Guilherme de 23/12/2026):
- de 2014 a 2022/23, o vencedor do playoff (a final), com o 1º da fase de liga (o "League Winners Shield", desde
  2019/20) na observação. 2022/23 = ATK Mohun Bagan (o Mumbai City, do Shield, na observação; a Wikipédia dá o título
  ao Mumbai City);
- 2023/24 e 2024/25, o vencedor do Shield, pela regra da AIFF ("2022/23 é a última temporada em que o vencedor da copa
  é o campeão"): 2023/24 = Mohun Bagan (a RSSSF dá o Mumbai City, que venceu o playoff: DIVERGE); 2024/25 = Mohun Bagan
  nas duas fontes;
- 2025/26, o 1º da tabela (sem playoff): East Bengal.
As edições de 2014, 2015 e 2016 da ISL são não oficiais (NAO_OFICIAL): contam na RSSSF, não na federação nem na lista
da Wikipédia ("List of Indian football champions": a ISL entra em 2017/18, quando a AFC a reconheceu).
I-League 2019/20: parada pela covid; o Mohun Bagan foi declarado campeão pela AIFF (a RSSSF e a Wikipédia também).

Uso como biblioteca: lista() -> [{"temporada", "campeao", "regra", "divergencia", "oficial"}]; para conferir:
python coleta/ind-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_ind import clube  # noqa: E402
from edicoes import EDICOES  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402

# rótulo da lista da RSSSF -> temporada do pacote (as que não são iguais)
ROTULO = {("liga", "2015"): "2014/15", ("liga", "2016"): "2015/16", ("liga", "2017"): "2016/17"}
for _a in range(2017, 2022):
    _r = f"{_a}/{str(_a + 1)[2:]}"
    ROTULO[("liga", _r)] = f"{_r} I-League"
    ROTULO[("isl", _r)] = f"{_r} ISL"
# o campeão que não é o da lista da RSSSF (decisão do Guilherme de 23/12/2026)
CAMPEAO = {"2023/24": ("Mohun Bagan", "o vencedor do League Winners Shield (1º da fase de liga), pela regra da AIFF "
                                      "para 2023/24 e 2024/25; a RSSSF dá o Mumbai City, que venceu o playoff")}
NAO_OFICIAL = {tp: ("a ISL de " + tp + " (liga de exibição de ano civil, por franquias, sem acesso e descenso) não tinha o "
                    "reconhecimento da AFC nem da federação como 1ª divisão; a RSSSF conta o título e a lista de campeões "
                    "da Wikipédia não (a ISL entra nela em 2017/18): edição não oficial, sem contar título, como o jpn-1 "
                    "2026") for tp in ("2014", "2015", "2016")}


def regra(tp: str) -> str:
    """Como o campeão da edição foi decidido."""
    e = next(x for x in EDICOES if x["tp"] == tp)
    if e["liga"] != "ISL":
        return "o 1º da tabela" + (" final da segunda fase" if len(e["fases"]) > 1 else "")
    a = int(tp[:4])
    if a <= 2022:
        return "o vencedor do playoff (a final)"
    if a <= 2024:
        return "o vencedor do League Winners Shield (o 1º da fase de liga), pela regra da AIFF"
    return "o 1º da tabela (sem playoff)"


def _texto() -> str:
    t = (PASTA / "indiachamp.html").read_bytes().decode("cp1252", "replace")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


def lista_rsssf() -> dict[str, str]:
    """{temporada do pacote: campeão da lista da RSSSF}."""
    t = _texto()
    saida, parte = {}, None
    for linha in t.split("\n"):
        if linha.strip() == "NFL":
            parte = "liga"
        elif linha.strip() == "ISL":
            parte = "isl"
        elif linha.startswith("Number of"):
            parte = None if parte == "isl" else parte
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", linha)
        if not m or not parte:
            continue
        tp = ROTULO.get((parte, m.group(1)), m.group(1))
        c = clube(m.group(2), tp)
        if c is None:
            raise SystemExit(f"clube sem regra na lista de campeões: {m.group(2)!r} ({tp})")
        saida[tp] = c
    return saida


def lista() -> list[dict]:
    rs = lista_rsssf()
    saida = []
    for e in EDICOES:
        tp = e["tp"]
        camp, div = rs.get(tp), ""
        if tp in CAMPEAO:
            camp, div = CAMPEAO[tp][0], CAMPEAO[tp][1]
        if camp is None:
            raise SystemExit(f"sem campeão na lista da RSSSF: {tp}")
        saida.append({"temporada": tp, "campeao": camp, "regra": regra(tp), "divergencia": div,
                      "rsssf": rs.get(tp), "oficial": "não" if tp in NAO_OFICIAL else ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["regra"], "|", x["divergencia"][:40], x["oficial"])
    print(len(xs), Counter(x["campeao"] for x in xs if x["oficial"] != "não").most_common())
