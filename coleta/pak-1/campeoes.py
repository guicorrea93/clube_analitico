"""Campeão e vice de cada edição da 1ª divisão do Paquistão pela lista da RSSSF (data/coleta/pak-1/rsssf/pakichamp.html,
de Syed Akber Ali Wahidi e Malik Riaz Hai Naveed, atualizada em 19/11/2025): o escopo de 23/12/2026 (opção A), as 62
edições numeradas da lista.

- National Championship, de 1948 a 2003 (edições 1 a 49): um torneio por ano, em sede única, de seleções de província,
  de divisão e times de departamento. Os rótulos são os da lista ("1961/62", "1964/65", "1992/93"...). Em 1975, 1989 e
  1997 houve duas edições no mesmo ano: "1975-1" e "1975-2", "1989-1" e "1989-2", "1997-1" e "1997-2" (decisão do
  Guilherme).
- National Football League / Pakistan Premier League, de 2004 a 2021/22 (edições 50 a 62). Os rótulos são os da lista
  (2008, 2009, 2010, 2011, 2012/13...), não os dos títulos das páginas (2008/09, 2009/10...). 2021/22 foi abandonada:
  sem campeão.

Decisões do Guilherme (23/12/2026):
- as 4 edições que a PFF não reconhece (1989-1, 1992/93, 1993/94 e 1994: "denoting them as national leagues initiated by
  Haafiz Salman Butt and not as national championships") entram como oficiais, com a nota (NOTA);
- 1948: o Sindh Red campeão, com a nota de que algumas fontes dão o Karachi Red;
- 2018/19: o KRL campeão oficial, com a nota das duas federações.

O placar da final que a lista dá ("P.I.A.  3-1 Punjab A", "A.B.L.  0-0 P.I.A.  [3-0 pen]") fica em `final`; o local e as
datas, em `sede`.

Uso como biblioteca: lista() -> [{"temporada", "edicao", "campeao", "co_campeao", "vice", "sem_campeao", "final",
"sede", "nota"}]; para conferir: python coleta/pak-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_pak import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "pak-1"
SEM_CAMPEAO = {"2021/22": "a liga foi abandonada em novembro de 2021 e anulada (RSSSF: \"abandoned\"; \"league apparently "
                          "abandoned\"); a classificação é a tabela no momento do abandono"}
# as notas de cada edição (decisões do Guilherme e as notas da lista)
NOTA = {
    "1948": "algumas fontes dão o Karachi Red como campeão; a RSSSF e a Wikipédia dão o Sindh Red (decisão do Guilherme de "
            "23/12/2026); o vice, o Sindh Blue, era o segundo time do Sindh (RSSSF: \"the second-string team of Sindh\")",
    "1989-1": "a PFF não reconhece esta edição (RSSSF: \"the PFF hierarchy do not recognise 4 editions in 1989, 1992, 1993 "
              "and 1994 ... denoting them as national leagues initiated by Haafiz Salman Butt and not as national "
              "championships\"); fica oficial, como na lista e na contagem da RSSSF e da Wikipédia (decisão do Guilherme "
              "de 23/12/2026)",
    "2018/19": "a liga foi organizada pela PFF de Faisal Saleh Hayat, numa época de duas federações rivais; a RSSSF e a "
               "Wikipédia dão o título ao KRL (51 pontos, saldo +28; o PAF também fez 51, com +27), e a FIFA e a AFC teriam "
               "deixado de reconhecê-la; fica oficial (decisão do Guilherme de 23/12/2026)",
}
for _tp in ("1992/93", "1993/94", "1994"):
    NOTA[_tp] = NOTA["1989-1"]


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_pak.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "pakichamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("utf-8", "replace")))
    t = t[t.find("National Championship"):t.find("NB: the PFF announced")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^\s*(\d+)\s+(\d{4}(?:/\d{2}|-\d)?)\s+(.*?)\s*$", linha)
        if not m:
            continue
        ed, tp, resto = int(m.group(1)), m.group(2), m.group(3)
        if tp in SEM_CAMPEAO:
            saida.append({"temporada": tp, "edicao": ed, "campeao": None, "co_campeao": None, "vice": None,
                          "sem_campeao": SEM_CAMPEAO[tp], "final": None, "sede": "", "nota": NOTA.get(tp, "")})
            continue
        pen = re.search(r"\[(\d+)-(\d+) pen\]", resto)
        resto = re.sub(r"\s*\[\d+-\d+ pen\]", "  ", resto)
        sc = re.match(r"^(.+?)\s+(\d+)-(\d+)\s+(.+)$", resto)
        if sc:
            camp, gm, gv, resto2 = sc.group(1), int(sc.group(2)), int(sc.group(3)), sc.group(4)
        else:
            partes = re.split(r"\s{2,}", resto, maxsplit=1)
            camp, resto2, gm, gv = partes[0], partes[1] if len(partes) > 1 else "", None, None
        partes = re.split(r"\s{2,}", resto2.strip(), maxsplit=1)
        vice, sede = partes[0], partes[1] if len(partes) > 1 else ""
        final = None
        if gm is not None:
            final = {"gm": gm, "gv": gv, "pm": int(pen.group(1)) if pen else None, "pv": int(pen.group(2)) if pen else None}
        saida.append({"temporada": tp, "edicao": ed, "campeao": _c(camp.strip(), tp), "co_campeao": None,
                      "vice": _c(vice.strip(), tp), "sem_campeao": "", "final": final, "sede": sede.strip(),
                      "nota": NOTA.get(tp, ""), "nomes": (camp.strip(), vice.strip())})
    assert len(saida) == 62, len(saida)
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["edicao"], x["temporada"], "|", x["campeao"], "|", x["vice"], "|", x["final"], "|", x["sede"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
