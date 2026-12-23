"""Campeão e vice de cada edição da liga do Afeganistão.

Escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 37 edições), pela lista de campeões da RSSSF
(data/coleta/afg-1/rsssf/afghchamp.html, de Hans Schöggl e Neil Morrison, atualizada em 12/11/2026), em três blocos:
- "Kabul City League" (a liga de Cabul, a 1ª divisão de fato até 2011): os 22 anos com campeão conhecido de 1946 a
  2011 (decisão (1)). Ficam fora os "not known" (1956 a 1982, 1985 a 1994, 1996, 1999 a 2002; decisão (3)), o "not
  played" de 2008 e 2012 e 2013, já da era da APL, quando a liga de Cabul virou regional (decisão (7)). Em 1997/98 o
  campeão é o Maiwand CSC; a nota "[*] Pamir Kabul FC claim to have won 5 consecutive titles between 1997 and 2001" vai
  na observação (decisão (2)).
- "Afghan Premier League" (2012 a 2020): campeão e vice pela final da lista ("2012  Toofan Harirod FC  2-1 Simorgh
  Alborz FC").
- "Afghanistan Champions League" (2021 em diante): o campeão; "2023 not held" fica fora (decisão (3)). Os rótulos são os
  da RSSSF ("2024/25", "2025"; decisão (5)); 2026 entra (decisão (6)). O vice de 2021 vem da Wikipédia (o artigo
  "Afghanistan Champions League": "Sorkh Poshan || Istiqlal"; decisão (4)); nas outras temporadas o vice é o 2º da
  tabela (importar.py).

Uso: lista() -> [{"temporada", "campeao", "vice", "co_campeao", "sem_campeao", "liga", "nota"}];
python coleta/afg-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_afg import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "afg-1"
FIM_CABUL = 2011


def _c(txt: str, tp: str) -> str:
    nome = re.sub(r"\s*\[[^\]]*\]", "", txt)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome.strip())
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_afg.REGRAS)")
    return c


def vices_wiki() -> dict[str, str]:
    """{temporada: vice} da tabela "Champions" do artigo da Champions League na Wikipédia (com o rótulo da RSSSF)."""
    t = (DADOS / "wikipedia" / "en_afghanistan_champions_league.txt").read_text(encoding="utf-8")
    t = t[t.find("==Champions=="):t.find("==League wins")]
    saida = {}
    for linha in re.split(r"\n\|-", t):
        cel = [c.strip() for c in re.split(r"\|\||\n\|", linha) if c.strip()]
        cel = [re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", c).strip() for c in cel]
        if len(cel) >= 3 and re.fullmatch(r"\d{4}(?:–\d{2})?", cel[0]):
            # a "2025–26" da Wikipédia é a "2025" da RSSSF (novembro e dezembro de 2025); a "2024–25", a "2024/25"
            tp = {"2025–26": "2025"}.get(cel[0], cel[0].replace("–", "/"))
            saida[tp] = cel[2]
    return saida


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "afghchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1"))).replace("\r", "")
    cabul = t[t.find("Kabul City League"):t.find("Afghan Premier League")]
    apl = t[t.find("Afghan Premier League"):t.find("Number of Wins")]
    acl = t[t.find("Afghanistan Champions League"):t.find("About this document")]
    nota_pamir = re.search(r"\[\*\]\s*(Pamir.*?)\n\s*\((.*?)\)", cabul, flags=re.S)
    vw = vices_wiki()
    saida = []
    for linha in cabul.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.+?)\s*$", linha)
        if not m or int(m.group(1)[:4]) > FIM_CABUL or re.search(r"(?i)not known|not played", m.group(2)) \
                or re.match(r"^\d{4}-\d{2}", linha):
            continue
        tp = m.group(1)
        nota = ""
        if tp == "1997/98" and nota_pamir:
            nota = (f"a RSSSF anota que \"{' '.join(nota_pamir.group(1).split())}\" ({nota_pamir.group(2)}): de 1999 a "
                    "2002 não há campeão conhecido (\"not known\") e não há edição; fica o Maiwand CSC, da RSSSF")
        saida.append({"temporada": tp, "campeao": _c(m.group(2), tp), "vice": None, "co_campeao": None,
                      "sem_campeao": "", "liga": "cabul", "nota": nota, "texto": m.group(2).strip()})
    for linha in apl.split("\n"):
        m = re.match(r"^(\d{4})\s+(.+?)\s{2,}(\d+)-(\d+)\s+(.+?)(?:\s{2,}(\[.*\]))?\s*$", linha)
        if not m:
            continue
        tp = m.group(1)
        saida.append({"temporada": tp, "campeao": _c(m.group(2), tp), "vice": _c(m.group(5), tp), "co_campeao": None,
                      "sem_campeao": "", "liga": "apl", "nota": "", "texto": linha.strip(),
                      "final": (int(m.group(3)), int(m.group(4)), m.group(6) or "")})
    for linha in acl.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.+?)\s*$", linha)
        if not m or re.search(r"(?i)not held", m.group(2)):
            continue
        tp = m.group(1)
        vice = vw.get(tp) if tp == "2021" else None
        saida.append({"temporada": tp, "campeao": _c(m.group(2), tp), "vice": _c(vice, tp) if vice else None,
                      "co_campeao": None, "sem_campeao": "", "liga": "acl", "nota": "", "texto": m.group(2).strip(),
                      "vice_wiki": vw.get(tp)})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["liga"], "|", x["campeao"], "|", x["vice"], "|", x.get("vice_wiki"), "|", x["nota"][:60])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
