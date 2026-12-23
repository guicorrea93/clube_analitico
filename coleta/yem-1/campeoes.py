"""Campeão de cada temporada da liga do Iêmen pela lista da RSSSF (data/coleta/yem-1/rsssf/yemenchamp.html: "1990/91
Al-Tilal (Aden)   1-0 3-1 Al-Minaa (Aden)"), de 1990/91 a 2023/24, e o vice e o 3º pela lista de campeões do artigo da
liga na Wikipédia em inglês (wikipedia/en_yemeni_league.txt: "Champions", "Runner-up", "Third place").

Escopo de 23/12/2026 (opção A, aprovada pelo Guilherme): só a liga unificada, as 26 edições da lista da RSSSF ("Number of
Wins (25; since 1990)"): os 25 campeões e 2014/15, abandonada pela guerra civil, sem campeão. Ficam de fora os anos
"not played" / "not held" (1992/93, 1995/96, 2015 a 2019, 2020/21, 2022/23, 2024/25), a 2025/26 (suspensa desde
04/10/2026; entra quando acabar ou for encerrada) e os campeões do Iêmen do Norte e do Sul (de 1970/71 a 1989/90, na
observação da competição).

Rótulos: os da RSSSF (decisão do Guilherme). A Wikipédia chama a "2002" de 2001–02, a "2005" de 2004–05, a "2006" de
2005–06, a "2007" de 2006–07, a "2019/20" de 2020 e a "2021" de 2021–22 (ROTULO_WIKI; o rótulo dela fica na observação).

Uso como biblioteca: lista() -> [{"temporada", "campeao", "co_campeao", "vice", "terceiro", "sem_campeao",
"rotulo_wiki"}]; para conferir: python coleta/yem-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_yem import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "yem-1"
INICIO, FIM = "1990/91", "2023/24"
SEM_CAMPEAO = {
    "2014/15": "a liga parou em janeiro de 2015 pela guerra civil e foi abandonada (RSSSF: \"abandoned due to civil war\"; "
               "a Wikipédia: \"Cancelled\")",
}
# a temporada da RSSSF -> o rótulo da Wikipédia, quando é outro
ROTULO_WIKI = {"1999/00": "1999–2000", "2002": "2001–02", "2005": "2004–05", "2006": "2005–06", "2007": "2006–07",
               "2019/20": "2020", "2021": "2021–22"}


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_yem.REGRAS)")
    return c


def _wiki() -> dict[str, dict]:
    """Rótulo da Wikipédia -> {"campeao", "vice", "terceiro"} (o texto mostrado de cada link)."""
    t = (DADOS / "wikipedia" / "en_yemeni_league.txt").read_text(encoding="utf-8")
    saida = {}
    for linha in (x.replace("\n", " ") for x in t.split("\n|-")):
        m = re.search(r"\|align=center\|\s*\[\[[^|\]]*\|([^\]]*)\]\]((?:\s*\|[^|\n]*?(?:\[\[[^\]]*\]\][^|\n]*)?)*)", linha)
        if not m:
            continue
        rot = m.group(1).strip()
        celulas = re.findall(r"\|\s*(?:\{\{[^}]*\}\}\s*)?\[\[([^\]]*)\]\]", linha[m.end(1):])
        nomes = [c.split("|")[-1].strip() for c in celulas]
        gols = re.search(r"\|\s*align=center\|\s*(\d+)\s*$", linha.strip())
        saida[rot] = {"campeao": nomes[0] if nomes else "", "vice": nomes[1] if len(nomes) > 1 else "",
                      "terceiro": nomes[2] if len(nomes) > 2 else "",
                      # o artilheiro: o artigo ligado (o nome inteiro: "[[Mboyo Iyomi|Amboio]]"), o clube e os gols
                      "artilheiro": celulas[3].split("|")[0].strip() if len(celulas) > 4 and gols else "",
                      "artilheiro_clube": nomes[4] if len(nomes) > 4 and gols else "",
                      "artilheiro_gols": int(gols.group(1)) if gols and len(celulas) > 4 else None}
    return saida


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "yemenchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1"))).replace("\r", "")
    t = t[t.find("\n1990/91"):t.find("Number of Wins")]
    wk = _wiki()
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.*)$", linha)
        if not m:
            continue
        tp, resto = m.group(1), m.group(2).strip()
        if not (INICIO <= tp[:4] + tp[4:] <= FIM) or re.search(r"not (played|held)", resto) or not resto and tp not in SEM_CAMPEAO:
            continue
        if tp > FIM and tp != "2002":
            continue
        w = wk.get(ROTULO_WIKI.get(tp, tp.replace("/", "–")), {})
        x = {"temporada": tp, "campeao": None, "co_campeao": None, "vice": None, "terceiro": None, "sem_campeao": "",
             "rotulo_wiki": ROTULO_WIKI.get(tp, ""), "wiki_campeao": None}
        if tp in SEM_CAMPEAO:
            x["sem_campeao"] = SEM_CAMPEAO[tp]
        else:
            x["campeao"] = _c(re.split(r"\s{2,}", resto)[0], tp)
            x["vice"] = _c(w["vice"], tp) if w.get("vice") else None
            x["terceiro"] = _c(w["terceiro"], tp) if w.get("terceiro") else None
            x["wiki_campeao"] = _c(w["campeao"], tp) if w.get("campeao") else None
            if w.get("artilheiro"):
                x["artilheiro_wiki"] = (w["artilheiro"], _c(w["artilheiro_clube"], tp), w["artilheiro_gols"])
        saida.append(x)
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], "|", x["terceiro"], "|",
              "" if x["wiki_campeao"] == x["campeao"] else f"WIKI: {x['wiki_campeao']}", x["sem_campeao"][:30])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
