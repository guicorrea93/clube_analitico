"""Campeão de cada temporada da liga da Coreia do Norte, pelo escopo aprovado pelo Guilherme em 23/12/2026 (opção A:
de 1985 a 2025/26, 41 edições).

- Base: a lista de campeões da RSSSF (data/coleta/prk-1/rsssf/nkorchamp.html, Jiri Tomes, atualizada em 9/10/2025):
  "Technical Innovation Contest" de 1985 a 2009 (só o campeão) e "Premier Soccer League"/"DPRK Premier League" de 2010
  a 2023/24, com o vice e o 3º. Antes de 1985 ela diz "1960-84 unknown".
- Completam a lista (explicacoes.EDICOES_EXTRA): 2017, a última Highest Class Football League (março a outubro de
  2017; April 25 campeão e Hwaebul vice, pela Wikipédia e pelo ogol; decisão 2 do Guilherme); 2024/25 (April 25,
  Sobaeksu e Ryomyong, pela Wikipédia; o ogol também dá o April 25) e 2025/26 (Ryomyong, pela Wikipédia e pelo
  ogol). A RSSSF deixa a 2024/25 em branco e não tem a 2025/26.
- Sem edição: 2020/21 (decisão 1 do Guilherme: a RSSSF diz "apparently not contested" e chama a 2021/22 de "fourth
  edition"; a Wikipédia e o ogol dão um título ao Ryomyong, com uma fonte que fala do Mangyongdae Prize de 2022) e 1984
  (decisão 3: só a Wikipédia, citando um livro de Pyongyang de 2014, dá o título ao April 25).
- Sem campeão: 2019/20 ("abandoned", covid-19), com a tabela do abandono.
- 2007: Pyongyang City (decisão 4: a lista da RSSSF e a Wikipédia; a página nkor07 da RSSSF diz "Champions: Amnokgang"
  na fase final de maio). 2014: Hwaebul, a liga (decisão 5; o ogol rotula "2013/14").

Conferência: o campeão de cada temporada contra o da lista da Wikipédia (artigo da liga, wiki_lista) e o do ogol
(fontes.ogol_campeoes); as diferenças vão na observação da edição (importar.py).

Uso como biblioteca: lista() -> [{"temporada", "campeao", "vice", "terceiro", "quarto", "co_campeao", "sem_campeao",
"fonte"}]; para conferir: python coleta/prk-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_prk import clube  # noqa: E402
from explicacoes import EDICOES_EXTRA, FORA_DA_LISTA  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "prk-1"


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_prk.REGRAS)")
    return c


def rsssf_lista() -> list[dict]:
    b = (DADOS / "rsssf" / "nkorchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1"))).replace("\r", "")
    t = t[t.find("Technical Innovation Contest\n\n"):t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.*?)\s*$", linha)
        if not m:
            continue
        tp, resto = m.group(1), m.group(2)
        if not resto or re.search(r"(?i)unknown", resto):
            continue
        if re.search(r"(?i)abandoned", resto):
            saida.append({"temporada": tp, "campeao": None, "vice": None, "terceiro": None, "quarto": None,
                          "co_campeao": None, "sem_campeao": "abandonada pela covid-19 (RSSSF: \"abandoned\")",
                          "fonte": "lista de campeões (RSSSF)"})
            continue
        if re.search(r"(?i)not contested", resto):
            continue
        cols = [c for c in re.split(r"\s{2,}", resto) if c]
        nomes = [_c(c, tp) for c in cols] + [None, None, None]
        saida.append({"temporada": tp, "campeao": nomes[0], "vice": nomes[1], "terceiro": nomes[2], "quarto": None,
                      "co_campeao": None, "sem_campeao": "", "fonte": "lista de campeões (RSSSF)"})
    return saida


def wiki_lista() -> dict[str, tuple[str | None, str | None]]:
    """{temporada: (campeão, vice)} das tabelas "Champions" do artigo da liga na Wikipédia em inglês."""
    t = (DADOS / "wikipedia" / "en_dpr_korea_premier_football_league.txt").read_text(encoding="utf-8")
    t = t[t.find("==Champions=="):t.find("==Performance by club==")]
    t = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    saida = {}
    for linha_bloco in re.split(r"\n\|-", t):
        cel = []
        for l in re.findall(r"^\|(?![}-])(.*)$", linha_bloco, re.M):
            for c in re.split(r"\|\|", l):
                c = re.sub(r'^\s*(?:style|colspan)="[^"]*"\s*\|?', "", c.strip()).strip().lstrip("|").strip()
                if c:
                    cel.append(c)
        if not cel:
            continue
        rot = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", cel[0])
        m = re.match(r"(\d{4})(?:[–-](\d{2}))?$", rot.strip())
        if not m:
            continue
        tp = m.group(1) + (f"/{m.group(2)}" if m.group(2) else "")
        nomes = []
        for c in cel[1:3]:
            n = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", c)
            n = re.sub(r"'''\(\d+\)'''|''", "", n).strip()
            nomes.append(clube(n, tp) if n and not re.search(r"(?i)cancel|unknown", n) else None)
        saida[tp] = (nomes + [None, None])[0], (nomes + [None, None])[1]
    return saida


def lista() -> list[dict]:
    saida = [x for x in rsssf_lista() if x["temporada"] not in FORA_DA_LISTA]
    tem = {x["temporada"] for x in saida}
    for tp, x in EDICOES_EXTRA.items():
        if tp not in tem:
            saida.append(dict({"temporada": tp, "vice": None, "terceiro": None, "quarto": None, "co_campeao": None,
                               "sem_campeao": ""}, **x))
    return sorted(saida, key=lambda x: x["temporada"])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    sys.path.insert(0, str(AQUI))
    from fontes import ogol_campeoes
    xs = lista()
    w, o = wiki_lista(), ogol_campeoes()
    for x in xs:
        tp = x["temporada"]
        print(tp, "|", x["campeao"], "|", x["vice"], "|", x["terceiro"], "|", x["sem_campeao"], "| wiki", w.get(tp), "| ogol",
              o.get(tp))
    print(len(xs), Counter(x["campeao"] for x in xs if x["campeao"]).most_common())
    print("só na Wikipédia:", sorted(set(w) - {x["temporada"] for x in xs}))
