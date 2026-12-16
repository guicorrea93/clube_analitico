"""Campeão e vice de cada temporada da liga australiana.

- Campeão: a lista da RSSSF (data/coleta/aus-1/rsssf/auschamp.html): National Soccer League (1977 a 2003/04; "Season
  Champions") e A-League (2005/06 em diante; "Season  Champions  placar  Runners-Up", o placar da Grand Final). 2004/05
  sem liga ("no league"). O campeão é o vencedor da fase final (Grand Final) desde 1984; antes, o primeiro da tabela.
- Vice: o da lista da RSSSF (A-League) ou o da lista de campeões da Wikipédia em inglês ("List of Australian soccer
  champions", wikipedia/en_campeoes.txt: temporada, campeão, placar da final e vice; até 1983, o 2º da tabela).

Uso como biblioteca: lista() -> [{"temporada": "1977" | "1989/90", "campeao", "vice": nome de exibição ou None}];
para conferir: python coleta/aus-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_aus import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "aus-1"


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_aus.REGRAS)")
    return c


def _limpa(cel: str) -> str:
    cel = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", cel, flags=re.S)
    cel = re.sub(r"\{\{(efn|flagicon)[^}]*\}\}", "", cel)
    cel = re.sub(r'^\s*(align|style|data-sort-value)="?[^|"]*"?\s*\|', "", cel)
    cel = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", cel)
    cel = re.sub(r"'{2,3}|\{\{[^}]*\}\}|\(\d+\)|<[^>]*>", "", cel)
    return cel.strip()


def vices_wiki() -> dict[str, str]:
    """{temporada: vice} da lista de campeões da Wikipédia (temporada, campeão, [placar], vice)."""
    t = (DADOS / "wikipedia" / "en_campeoes.txt").read_text(encoding="utf-8")
    t = t[:t.find("Six teams have finished")]
    saida = {}
    for bloco in re.split(r"\n\|-[^\n]*", t):
        m = re.search(r"\[\[[^|\]]*(?:National Soccer League|A-League)[^|\]]*\|(\d{4})(?:[–-](\d{2}))?\]\]", bloco)
        if not m:
            continue
        tp = m.group(1) + (f"/{m.group(2)}" if m.group(2) else "")
        cel = [_limpa(c) for c in re.split(r"\n\|", bloco[m.end():]) if _limpa(c)]
        if len(cel) >= 3 and re.fullmatch(r"\d+[–-]\d+.*", cel[1]):
            vice = cel[2]
        elif len(cel) >= 2:
            vice = cel[1]
        else:
            continue
        c = clube(vice, tp)
        if c:
            saida.setdefault(tp, c)
    return saida


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "auschamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[t.find("National Soccer League"):t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.+?)\s*$", linha)
        if not m or re.search(r"(?i)no league", m.group(2)):
            continue
        tp = m.group(1)
        f = re.match(r"(.+?)\s+\d+-\d+\s+(.+?)(?:\s+\[.*)?$", m.group(2))
        camp, vice = (f.group(1), f.group(2)) if f else (m.group(2), None)
        saida.append({"temporada": tp, "campeao": _c(camp.strip(), tp), "vice": _c(vice.strip() if vice else None, tp)})
    vw = vices_wiki()
    # a tabela da Wikipédia não tem o de 1987; o texto do artigo sim: "Six teams have finished as runners-up without ever
    # winning the championship: ... Preston Lions (1987)"
    vw.setdefault("1987", "Preston Lions")
    for x in saida:
        x["vice"] = x["vice"] or vw.get(x["temporada"])
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in lista():
        print(x["temporada"], "|", x["campeao"], "|", x["vice"])
