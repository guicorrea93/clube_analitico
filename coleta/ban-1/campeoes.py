"""Campeão e vice de cada temporada da liga de Bangladesh pela lista da RSSSF (data/coleta/ban-1/rsssf/bangchamp.html, de
Faaris Na'il Hossain, atualizada em 23/05/2026), de 1948 a 2025/26: o escopo aprovado pelo Guilherme em 23/12/2026
(opção A, a contagem oficial de 69 títulos, "Number of Championships since 1948 (69; Dhaka League until 2005; B-League
since)"):
- a liga de Dhaka, de 1948 a 2004/05 (a seção "Dhaka League": a First Division até 1991/92 e a Premier Division de 1993
  em diante), contada como a 1ª divisão do país (a federação só passou a valer a liga nacional em 2007);
- a liga nacional, de 2007 a 2025/26 (a seção "Bangladesh National League").
Fica fora a seção "National Championship" (2000 a 2005/06, uma copa em paralelo, que a federação não contava como 1º
nível). Os anos "not held" (1971, 1991, 1998, 2005/06, 2006/07) não entram; os "abandoned" (1972 e 2020) entram sem
campeão. A 2026/27, em andamento, fica de fora.

O rótulo da temporada é o da lista, que bate com as datas dos jogos: um ano quando a liga coube num ano civil ("2012",
de fevereiro a julho de 2012; "2015", de abril a agosto; "2016", de julho a dezembro; "2019", de janeiro a agosto;
"2020", de fevereiro a março, quando parou; "2021", de janeiro a setembro; "2022", de fevereiro a agosto), dois quando
passou a virada ("2017/18", de julho de 2017 a janeiro de 2018). As páginas da RSSSF e a Wikipédia às vezes dão dois anos
a essas ("2011/12", "2018/19", "2014–15"...), o nome da temporada da federação. Uma troca (ROTULO): "2004/05" é a 2005 (a
liga foi jogada de 28/05 a 12/09/2005; a página da RSSSF é "Dhaka Premier League 2005", e a Wikipédia também diz "2005").
As temporadas sem jogos ficam com o rótulo da lista (a 1989/90 foi jogada de janeiro a abril de 1990, pela Wikipédia).

1973: a lista dá três vices empatados ("Abahani KC, Mohammedan SC, Dhaka Wanderers Club (jointly)"): o vice fica vazio,
com a nota. 1981: "not decided" (sem vice). 1951, 1953, 1954 e 1955: sem vice na lista.

Uso como biblioteca: lista() -> [{"temporada": "1948", "campeao", "co_campeao", "vice": nome de exibição ou None,
"sem_campeao": "", "nota_vice": ""}]; para conferir: python coleta/ban-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_ban import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "ban-1"
# o rótulo da lista -> o rótulo do pacote (pelas datas dos jogos)
ROTULO = {"2004/05": "2005"}
SEM_CAMPEAO = {"1972": "abandonada (RSSSF: \"abandoned\"; nenhuma fonte tem a tabela nem os jogos)",
               "2020": "abandonada pela covid-19 em 17/05/2020 (a federação anulou a temporada, \"null and void\")"}


def _c(txt: str, tp: str) -> str:
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_ban.REGRAS)")
    return c


def _texto() -> str:
    b = (DADOS / "rsssf" / "bangchamp.html").read_bytes()
    return html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1"))).replace("\r", "")


def lista() -> list[dict]:
    t = _texto()
    t = t[t.find("Dhaka First Division Football League\nSeason"):t.find("Number of B-League Titles")]
    dhaka, resto = t.split("Number of Dhaka League Wins", 1)
    nacional = resto[resto.find("Bangladesh National League"):]
    saida = []
    for linha in (dhaka + "\n" + nacional).split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.*?)\s*$", linha)
        if not m:
            continue
        rot, resto_l = m.group(1), m.group(2)
        if re.search(r"(?i)not held", resto_l):
            continue
        tp = ROTULO.get(rot, rot)
        if re.search(r"(?i)abandoned", resto_l):
            saida.append({"temporada": tp, "campeao": None, "co_campeao": None, "vice": None,
                          "sem_campeao": SEM_CAMPEAO[tp], "nota_vice": ""})
            continue
        # as colunas fixas do cabeçalho ("Season  Champions    ...   Runners-Up"): o campeão da coluna 8 à 43, o vice da
        # 44 em diante ("2010/11 Sheikh Jamal Dhanmondi Club (Dhaka) Muktijoddha Sangsad KC (Dhaka)", com um espaço só)
        camp = _c(linha[8:44].strip(), tp)
        vice_txt = linha[44:].strip()
        vice, nota = None, ""
        if re.search(r"(?i)jointly", vice_txt):
            nota = "três vices empatados na lista da RSSSF (" + vice_txt.replace(" (jointly)", "") + ")"
        elif re.search(r"(?i)not decided", vice_txt):
            nota = "vice não decidido (RSSSF: \"not decided\")"
        elif vice_txt:
            vice = _c(vice_txt, tp)
        saida.append({"temporada": tp, "campeao": camp, "co_campeao": None, "vice": vice, "sem_campeao": "",
                      "nota_vice": nota})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["vice"], "|", x["sem_campeao"] or x["nota_vice"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
