"""Campeão, co-campeão e vice de cada edição da liga de Laos.

Escopo aprovado pelo Guilherme em 23/12/2026 (opção A, 34 edições): a lista de campeões da RSSSF inteira, de 1990 a
2025/26 (data/coleta/lao-1/rsssf/laoschamp.html, atualizada em 9/11/2026): 1990 a 1998, 2000 a 2005, 2005/06, 2006/07,
2008, 2010 a 2020, 2021 sem campeão, 2022, 2023, 2024/25 e 2025/26. Ficam fora 1999 ("not known", decisão (2)), 2009
("not held") e a 2026/27 (em andamento).
- Decisão (1), D-07: em 1993, 1995 e 1997 houve dois torneios; uma edição por ano, com os dois campeões. O principal é o
  do torneio de Vientiane (1993 Lao Army, 1995 Education Team, 1997 Lao Army); o outro fica como co-campeão (Savannakhet,
  Pakse, Sayaboury), com a nota da RSSSF ("the tournaments won 1993 by Savannakhet and 1995 by Pakse were held without
  Vientiane teams, who were excluded, and apparently organised a second championship. The second championship in 1997,
  won by Lao Army, was the first official championship, played by 4 teams from Vientiane and 4 from the provinces").
- Decisão (3): 1998 (Khammouan Province Team, "unclear whether league championship") e 2000 (Vientiane Municipality, a
  final dos Jogos Nacionais) entram com o campeão da lista e a nota de que pode não ser a liga.
- Decisão (5): os rótulos da lista da RSSSF (2005/06, 2006/07 e 2008; a Wikipédia usa 2006, 2007 e 2008).
- Vice: o "Runners-Up" das páginas de 1991 (Public Health Ministry) e 2002 (Vientiane Municipality) e o perdedor das
  finais de 2000 (Champasak Province, "Vientiane Municipality bt Champassak Province") e 2001 (Ministry of the Interior,
  "Banks 3-1 Ministry of the Interior"); com a tabela, o 2º dela (importar.py).
- A lista da Wikipédia ("Lao League 1", "Winners") é cópia da RSSSF; wiki_lista() confere.

Uso: lista() -> [{"temporada", "campeao", "vice", "co_campeao", "sem_campeao", "nota"}]; python coleta/lao-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_lao import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "lao-1"
# a lista dá os dois campeões na ordem da página (o de fora de Vientiane primeiro em 1993, 1995 e 1997): o principal
# é o do torneio de Vientiane (decisão (1))
PRINCIPAL = {"1993": "Lao Army", "1995": "Education Team", "1997": "Lao Army"}
VICE = {"1991": "Public Health Ministry", "2000": "Champasak Province", "2001": "Ministry of the Interior",
        "2002": "Vientiane Municipality"}
NOTA = {
    "1993": "dois torneios no ano (D-07, decisão do Guilherme de 23/12/2026): o Lao Army ganhou o de Vientiane e o "
            "Savannakhet (a seleção da província) o outro, jogado em Thakhek; a RSSSF: \"the tournaments won 1993 by "
            "Savannakhet and 1995 by Pakse were held without Vientiane teams, who were excluded, and apparently "
            "organised a second championship\"",
    "1995": "dois torneios no ano (D-07, decisão do Guilherme de 23/12/2026): o Education Team ganhou o de Vientiane e o "
            "Pakse (a seleção da cidade) o outro, sem os times de Vientiane, que foram excluídos (RSSSF)",
    "1997": "dois torneios no ano (D-07, decisão do Guilherme de 23/12/2026): o Lao Army ganhou o de Vientiane, que a "
            "RSSSF diz ter sido \"the first official championship, played by 4 teams from Vientiane and 4 from the "
            "provinces\"; o Sayaboury (a seleção da província) ganhou o outro, jogado em Luang Prabang",
    "1998": "a RSSSF não sabe se o título do Khammouan Province Team foi de liga (\"unclear whether league championship\"); "
            "entra como na lista (decisão do Guilherme de 23/12/2026, (3)); o Public Health Ministry deixou a liga, "
            "onde estava sem interrupção desde pelo menos 1982",
    "2000": "o campeão da lista é o vencedor dos 6º Jogos Nacionais (Vientiane, novembro de 2000), \"Vientiane "
            "Municipality bt Champassak Province\" na final, sem o placar; pode não ser a liga (decisão do Guilherme de "
            "23/12/2026, (3)); a RSSSF diz ainda que o National Bank jogou a A-Division (campeão não conhecido) e ganhou o "
            "\"National Trophy\" (\"presumably a cup competition, maybe the league title\")",
}


def _c(txt: str, tp: str) -> str:
    nome = re.sub(r"\s*\[[^\]]*\]\s*$", "", txt.strip())
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_lao.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "laoschamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1"))).replace("\r", "")
    t = t[:t.find("NB:")]
    saida, ultimo = [], None
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.*?)\s*$", linha)
        if m:
            tp, txt = m.groups()
            if not txt or re.search(r"(?i)not known|not held", txt):   # 1999, 2009, 2026/27
                ultimo = None
                continue
            x = {"temporada": tp, "campeao": None, "co_campeao": None, "vice": VICE.get(tp), "sem_campeao": "",
                 "nota": NOTA.get(tp, "")}
            if re.search(r"(?i)abandoned", txt):
                x["sem_campeao"] = "abandonada (covid-19)"
            else:
                x["campeao"] = _c(txt, tp)
            saida.append(x)
            ultimo = x
        elif linha.strip() and ultimo and linha[:1].isspace():   # o segundo campeão do ano (1993, 1995, 1997)
            outro = _c(linha, ultimo["temporada"])
            if PRINCIPAL[ultimo["temporada"]] == outro:
                ultimo["campeao"], ultimo["co_campeao"] = outro, ultimo["campeao"]
            else:
                ultimo["co_campeao"] = outro
    for x in saida:
        assert x["temporada"] not in PRINCIPAL or x["campeao"] == PRINCIPAL[x["temporada"]], x
    return saida


def wiki_lista() -> dict[str, list[str]]:
    """{temporada: [campeões]} da lista "Winners" do artigo da liga na Wikipédia (o rótulo da Wikipédia vira o da
    RSSSF: "2006" é a 2005/06, "2007" a 2006/07, "2024–25" a 2024/25)."""
    t = (DADOS / "wikipedia" / "en_lao_league_1.txt").read_text(encoding="utf-8")
    t = t[t.find("==Winners=="):t.find("===Titles by club")]
    rot = {"2006": "2005/06", "2007": "2006/07"}
    saida = {}
    for ano, txt in re.findall(r"\|(?:\[\[[^|\]]*\|)?(\d{4}(?:–\d{2})?)\]?\]?\s*\n\|(.*)", t):
        tp = rot.get(ano, ano.replace("–", "/"))
        if re.search(r"(?i)unknown|not held|abandoned", txt):
            continue
        nomes = []
        for parte in txt.split(" / "):
            nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", parte)
            nome = re.sub(r"\s*\(\d+\)\s*$", "", nome).strip()
            nome = {"Lao Bank": "Bank of Laos", "SHB Champassak": "SHB Champasak"}.get(nome, nome)
            nomes.append(clube(nome, tp) or nome)
        saida[tp] = nomes
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    wl = wiki_lista()
    for x in xs:
        w = wl.get(x["temporada"])
        nossa = [c for c in (x["co_campeao"], x["campeao"]) if c]
        print(x["temporada"], "|", x["campeao"], "|", x["co_campeao"], "|", x["vice"], "|", x["sem_campeao"],
              "" if w is None or sorted(w) == sorted(nossa) else f"| Wikipédia: {w}")
    print(len(xs), Counter(c for x in xs for c in (x["campeao"], x["co_campeao"]) if c).most_common())
