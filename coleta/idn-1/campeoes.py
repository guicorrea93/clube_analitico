"""Campeão e vice de cada temporada da liga indonésia pela lista da RSSSF (data/coleta/idn-1/rsssf/indochamp.html, "List
of (Semi-)Professional Champions"): as tabelas "Ed. Season Champions Runners-Up" da Galatama (1979/80 a 1993/94), da
Liga Indonesia (1994/95 a 2007), da Liga Super Indonesia (2008/09 a 2015), do Torabika Soccer Championship (2016) e da
Liga 1 (2017 a 2025/26), com o placar entre os dois quando o título foi decidido num jogo ("1-0", "2-1 aet", "3-0 3-1").
Escopo de 23/12/2026 (opção A): as 43 edições, de 1979/80 a 2025/26 (2026/27, em andamento, fica de fora).

- A LPI rebelde (2011, 2011/12 e 2013) fica fora: em 2011/12 vale a ISL (Sriwijaya, como a RSSSF); o campeão da LPI
  (Semen Padang) vai na observação (importar.TEXTO_TEMPORADA).
- 2016 (Torabika Soccer Championship): a RSSSF conta o título, a federação (PSSI) e a Wikipédia não: edição não oficial
  (`oficial` = "não"), como a D-53 B do Japão (NAO_OFICIAL).
- Sem campeão: 1997/98 ("season not finished"), 2015 ("season abandoned due to government interference") e 2020
  ("season abandoned due to Covid-19 pandemic").
- Os rótulos de vários anos ficam com "/": "1980-82" da lista vira "1980/82".

Uso como biblioteca: lista() -> [{"temporada", "campeao", "co_campeao", "vice", "placar", "sem_campeao", "oficial"}];
para conferir: python coleta/idn-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_idn import clube  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402

MOTIVO = {
    "1997/98": "campeonato interrompido em 25/05/1998 pelo comandante das Forças Armadas, pela crise no país (RSSSF: "
               "\"season not finished\")",
    "2015": "campeonato abandonado depois de 2 rodadas, quando o governo proibiu a PSSI de organizar competições (a FIFA "
            "suspendeu a Indonésia; RSSSF: \"season abandoned due to government interference\")",
    "2020": "campeonato abandonado depois de 3 rodadas, pela pandemia de covid-19, e anulado em janeiro de 2021 (RSSSF: "
            "\"season abandoned due to Covid-19 pandemic\")",
}
NAO_OFICIAL = {
    "2016": "o Torabika Soccer Championship de 2016, organizado no lugar da liga enquanto a Indonésia estava suspensa pela "
            "FIFA, não conta como campeonato oficial para a federação (PSSI) nem para a Wikipédia (a Persipura tem "
            "\"oficialmente 4\" títulos); a RSSSF conta o título: edição não oficial, com aviso e sem contar título, como "
            "a D-53 B do Japão",
}


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_idn.REGRAS)")
    return c


def _texto() -> str:
    t = (PASTA / "indochamp.html").read_bytes().decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


def lista() -> list[dict]:
    t = _texto()
    t = t[t.find("Galatama (= Liga Sepakbola Utama)"):t.find("Number of Titles")]
    saida, col = [], None
    for linha in t.split("\n"):
        if linha.startswith("Ed. Season"):
            col = linha.index("Runners-Up")
            continue
        m = re.match(r"^\s*\d+\s+(\d{4}(?:[/-]\d{2})?)\s+(.*)$", linha)
        if not m or col is None:
            continue
        tp = m.group(1).replace("-", "/")
        if re.search(r"(?i)season (not finished|abandoned)", m.group(2)):
            saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None, "placar": "",
                          "sem_campeao": MOTIVO[tp], "oficial": ""})
            continue
        esq, vice = linha[12:col].rstrip(), linha[col:].strip()
        vice = re.sub(r"\s*\[[^\]]*\]\s*$", "", vice).strip()   # "[5-3 pen]" (2014)
        pl = re.search(r"\s+(\d+-\d+(?: \d+-\d+)?(?: aet)?)$", esq)
        placar = pl.group(1) if pl else ""
        camp = esq[:pl.start()].strip() if pl else esq.strip()
        saida.append({"temporada": tp, "campeao": _c(camp, tp), "co_campeao": None, "vice": _c(vice, tp),
                      "placar": placar, "sem_campeao": "", "oficial": "não" if tp in NAO_OFICIAL else ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["placar"], "|", x["vice"], "|", x["sem_campeao"][:40], x["oficial"])
    print(len(xs), Counter(x["campeao"] for x in xs if x["oficial"] != "não").most_common())
