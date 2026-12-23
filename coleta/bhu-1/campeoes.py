"""Campeão e vice de cada edição da liga do Butão.

Escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 32 edições): a A-Division de Thimphu de 1986 e de 1996 a 2011 (a
1ª divisão de fato, que dava o campeão nacional) e a liga nacional de 2012/13 a 2026 (National League até 2018, Premier
League de 2019 em diante).
- Campeão: a lista da RSSSF (data/coleta/bhu-1/rsssf/bhutanchamp.html): o bloco de cima (1986, 1996 a 2000), o "A
  Division (Thimphu)" de 2001 a 2011 e o "National League" de 2012/13 a 2026. Ficam fora: "1986-95 not known" (de 1987 a
  1995 não há edição, decisão (2)), a A-Division de 2012 a 2019 (2ª divisão e eliminatória da liga nacional, decisão
  (4)).
- 1996 e 2000: Druk Pol, como a lista (decisão (1)); as finais das páginas da RSSSF são de outros torneios (ver
  importar.TEXTO_TEMPORADA).
- Vice: as listas "List of winners" dos artigos "Thimphu League" (1986 a 2011) e "Bhutan Premier League" (2012/13 a
  2026) da Wikipédia em inglês; "unknown" fica sem vice. Quando a edição tem tabela, o vice é o 2º dela (importar.py).

Uso: lista() -> [{"temporada", "campeao", "vice", "co_campeao", "sem_campeao"}]; python coleta/bhu-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_bhu import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "bhu-1"


def _c(txt: str, tp: str) -> str:
    c = clube(re.sub(r"\s*\([^)]*\)\s*$", "", txt.strip()), tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_bhu.REGRAS)")
    return c


def vices() -> dict[str, str]:
    """{temporada: vice} das duas listas da Wikipédia."""
    saida = {}
    for arq in ("en_thimphu_league.txt", "en_bhutan_premier_league.txt"):
        t = (DADOS / "wikipedia" / arq).read_text(encoding="utf-8")
        t = t[t.find("List of winners") if "List of winners" in t else 0:]
        for ano, venc, vice in re.findall(r"!\s*scope=\"?row\"?\s*\|\s*(?:\[\[[^|\]]*\|)?([\d–-]+)\]?\]?\s*\n\|(.*)\n\|(.*)", t):
            tp = ano.replace("–", "/").replace("-", "/")
            if re.fullmatch(r"\d{4}/\d{4}", tp):
                continue   # "1987–1995"
            if "unknown" in vice.lower():
                continue
            nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", vice).strip()
            saida[tp] = nome
    return saida


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "bhutanchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    a_div = t.find("A Division (Thimphu)")
    nl = t.find("National League")
    blocos = [(t[:a_div], None), (t[a_div:t.find("Number of Titles A Division")], 2011), (t[nl:t.find("Number of Wins")], None)]
    vc = vices()
    saida = []
    for bloco, ate in blocos:
        for linha in bloco.split("\n"):
            m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.+?)\s*(?:\[\*\])?\s*$", linha)
            if not m or re.search(r"(?i)not known", m.group(2)) or (ate and int(m.group(1)[:4]) > ate):
                continue
            tp = m.group(1)
            if tp in {x["temporada"] for x in saida}:
                continue
            vice = vc.get(tp)
            saida.append({"temporada": tp, "campeao": _c(m.group(2), tp), "co_campeao": None,
                          "vice": _c(vice, tp) if vice else None, "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["vice"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
