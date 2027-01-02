"""BR32: os jogos citados nos ids (pelo id do 518a58421), achados no dfaa0825b pelos clubes e data; gols_texto, observacao e gols."""
import sys
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "revisao/RC6/BR35")
from comum import *
C = {"bra-ce-1": ["2002-0128", "2000-0063", "2001-0064"], "bra-mg-1": ["2004-0007", "1957-0012", "1928-0072", "1915-0016", "1933-0029"],
     "bra-pr-1": ["2005-0018", "2005-0094", "2024-0050", "2024-0062", "1941-0041"], "bra-rj-1": ["1953-0090", "1991-0260", "1997-0106", "1973-0099", "1971-0092", "2003-0060", "1909-0031"],
     "bra-ba-1": ["2009-0101"], "bra-sp-1": ["2018-0003", "2018-0017", "2018-0019", "2018-0029", "2018-0030", "2018-0058", "2018-0065"],
     "bra-pi-1": ["1989-0032"], "bra-es-1": ["2014-0001", "1984-0093", "1980-0058"], "bra-pb-1": ["1992-0211", "1949-0016", "1935-0007"],
     "bra-sc-1": ["1955-0002"], "bra-ma-1": ["2007-0096", "2021-0011", "1988-0058"], "bra-am-1": ["2023-0049", "2023-0050"],
     "bra-mt-1": ["1977-0043"], "bra-ms-1": ["1988-0037"], "bra-pe-1": ["1937-0064", "1954-0049", "1979-0079", "1924-0008"], "bra-go-1": ["1981-0250"],
     "bra-rs-1": ["2008-0120"], "bra-rr-1": ["2006-0025"], "bra-ro-1": ["2005-0035"], "bra-se-1": ["2006-0057"]}
if len(sys.argv) > 1: C = {sys.argv[1]: sys.argv[2:]}
for s, ids in C.items():
    A = {p["id"]: p for p in show(PREV, s, "partidas.csv")}; B = show(ATUAL, s, "partidas.csv")
    G = {}
    for g in show(ATUAL, s, "gols.csv"): G.setdefault(g["partida_id"], []).append(f"{g['clube'][:10]}:{g['jogador']}" + ("(c)" if g["tipo"] == "contra" else "(p)" if g["tipo"] == "penalti" else ""))
    for i in ids:
        x = A.get(i)
        if not x: print(s, i, "não está no PREV"); continue
        ys = [p for p in B if p["temporada"] == x["temporada"] and {p["mandante"], p["visitante"]} == {x["mandante"], x["visitante"]} and p["data"] == x["data"]]
        print(f"== {s} {i} {x['data']} {x['mandante']} {x['gols_mandante']}-{x['gols_visitante']} {x['visitante']} {x['resultado_especial']}")
        print(f"   PREV GT: {x['gols_texto'][:250]}\n   PREV OB: {x['observacao'][:250]}")
        for y in ys:
            print(f"   ATUAL {y['id']} {y['gols_mandante']}-{y['gols_visitante']} {y['resultado_especial']} GT: {y['gols_texto'][:250]}\n   ATUAL OB: {y['observacao'][:300]}\n   GOLS: {G.get(y['id'], [])}")
        if not ys: print("   ATUAL: SUMIU")
