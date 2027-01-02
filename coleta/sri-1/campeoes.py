"""Campeão de cada edição da liga do Sri Lanka.

Escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 35 edições): a lista de campeões inteira da RSSSF
(data/coleta/sri-1/rsssf/srilankachamp.html, "National League (since 1985)", "Number of Titles (35)", atualizada em
11/08/2026), de 1985 a 2021/22. A Colombo Football League (1985 a 1988) conta como a 1ª divisão, como na RSSSF e na
Wikipédia. Os anos "not held" (2019/20, 2020/21, 2022/23 a 2024/25) não têm edição; a Super League de 2026, em
andamento, fica de fora (entra quando acabar).

Decisões do Guilherme (23/12/2026):
- rótulos (ROTULO): o ano civil nas cinco temporadas de um ano só (2002/03 -> "2002", 2007/08 -> "2007", 2008/09 ->
  "2008", 2009/10 -> "2009", 2021/22 -> "2021"), com o rótulo da RSSSF na observação; nas outras, o rótulo da lista
  ("2003", "2013", "2015", e não os "2003/04", "2013–14" e "2015–16" das páginas da RSSSF e da Wikipédia);
- 1988: Old Bens campeão, com a nota do York SC (parte2.TEXTO);
- o Champions of Champions (2003/04, 2005/06, 2006/07, 2011/12) fica de fora (copa).

Uso: lista() -> [{"temporada", "campeao", "vice", "co_campeao", "rotulo_lista", "nome_lista"}];
wiki_lista() -> {temporada: (campeão, vice)} do artigo da Wikipédia; python coleta/sri-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_sri import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "sri-1"
ROTULO = {"2002/03": "2002", "2007/08": "2007", "2008/09": "2008", "2009/10": "2009", "2021/22": "2021"}
# o rótulo da Wikipédia (artigo "Sri Lanka Champions League") -> o da lista
ROTULO_WIKI = {"2007-08": "2007", "2008-09": "2008", "2009-10": "2009", "2013-14": "2013", "2015-16": "2015",
               "1997-98": "1997/98", "2010-11": "2010/11", "2011-12": "2011/12", "2014-15": "2014/15",
               "2016-17": "2016/17", "2017-18": "2017/18", "2018-19": "2018/19", "2004-05": "2004/05",
               "2005-06": "2005/06", "2006-07": "2006/07", "1998-99": "1998/99", "1999-00": "1999/00",
               "2000-01": "2000/01", "2001-02": "2001/02", "2002-03": "2002"}
# o vice que só a página da temporada dá (sem tabela): 1991, "Runners-Up: Ratnams SC" (srilanka91.html); 1997, o perdedor
# da final ("Final [Mar 1] Saunders SC bt Renown SC", srilanka97.html; D-316, SRI1-002)
VICE = {"1991": "Ratnams SC", "1997": "Renown SC"}


def _c(txt: str, tp: str) -> str:
    c = clube(txt.strip(), tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_sri.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "srilankachamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    bloco = t[t.find("National League (since 1985)"):t.find("Number of Titles (35)")]
    saida = []
    for linha in bloco.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", linha)
        if not m or re.search(r"(?i)not held", m.group(2)):
            continue
        tp = ROTULO.get(m.group(1), m.group(1))
        saida.append({"temporada": tp, "campeao": _c(m.group(2), tp), "co_campeao": None,
                      "vice": _c(VICE[tp], tp) if tp in VICE else None, "rotulo_lista": m.group(1),
                      "nome_lista": m.group(2).strip()})
    assert len(saida) == 35, len(saida)
    return saida


def wiki_lista() -> dict[str, tuple[str, str | None]]:
    """{temporada: (campeão, vice)} da tabela "Previous winners" do artigo "Sri Lanka Champions League" (a 1ª divisão até
    2018/19; a "2021–22" e a "2025–26" dele são da 2ª divisão e ficam de fora) e o campeão de 2021 do artigo "Sri Lanka
    Super League" (o infobox: "Blue Star (1st title)")."""
    t = (DADOS / "wikipedia" / "en_sri_lanka_champions_league.txt").read_text(encoding="utf-8")
    t = t[t.find("==Previous winners=="):]
    t = t[:t.find("|}")]
    saida = {}
    for linha in t.split("\n|-")[1:]:
        cel = [re.sub(r'^\s*style="[^"]*"\s*\|', "", c).strip() for c in linha.split("\n|") if c.strip()]
        if len(cel) < 2 or any("colspan" in c for c in cel):
            continue
        rot = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", cel[0]).strip().replace("–", "-")
        rot = {"1999-2000": "1999/00", "2003-04": "2003"}.get(rot, rot)
        if rot in ("2021-22", "2025-26"):
            continue
        tp = ROTULO_WIKI.get(rot, rot)
        nomes = [re.sub(r"<ref.*", "", re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", c)).strip() for c in cel[1:3]]
        saida[tp] = (nomes[0], nomes[1] if len(nomes) > 1 and nomes[1] else None)
    s = (DADOS / "wikipedia" / "en_sri_lanka_super_league.txt").read_text(encoding="utf-8")
    m = re.search(r"\|\s*champions\s*=\s*\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", s)
    if m:
        saida["2021"] = (m.group(1).strip(), None)
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    w = wiki_lista()
    for x in xs:
        print(x["temporada"], x["rotulo_lista"], "|", x["campeao"], "|", x["vice"], "| Wikipédia:", w.get(x["temporada"]))
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
    print("só na Wikipédia:", {k: v for k, v in w.items() if k not in {x["temporada"] for x in xs}})
