"""Revisão BOL3: jogos de 2013 e de 2014 (3º lugar e final) do pacote (fonte RSSSF) x os da página da Wikipédia es da
mesma edição (data/coleta/bol-3/wikipedia/es_<ano>.txt, que a coleta só usou para a ficha nesses jogos), lidos com o
leitor da própria coleta (coleta/bol-3/wikipedia_jogos.py, só leitura) e casados por data e placar/nome normalizado.
Uso (na raiz): python -I revisao/BOL3/wiki_x_rsssf.py"""
import csv, sys, unicodedata, re
sys.path.insert(0, "coleta/bol-3")
sys.stdout.reconfigure(encoding="utf-8")
import wikipedia_jogos as wj
n = lambda s: re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower())
P = [r for r in csv.DictReader(open("data/coleta/bol-3/pacote/partidas.csv", encoding="utf-8"))]
for ano, so_fonte in (("2013", "RSSSF"), ("2014", "RSSSF")):
    pk = [r for r in P if r["temporada"] == ano and r["fonte"].startswith(so_fonte)]
    wk = wj.jogos(ano)
    iguais = difs = sem = 0
    for r in pk:
        cand = [j for j in wk if j.data and abs((__import__("datetime").date.fromisoformat(j.data) - __import__("datetime").date.fromisoformat(r["data"])).days) <= 1 and
                ({n(r["mandante"])[:5], n(r["visitante"])[:5]} & {n(j.mandante)[:5], n(j.visitante)[:5]})]
        if not cand: sem += 1; print(ano, "sem par na Wikipédia:", r["data"], r["mandante"], r["gols_mandante"], r["gols_visitante"], r["visitante"]); continue
        j = cand[0]
        gw = (getattr(j, "gm", None), getattr(j, "gv", None))
        if n(j.mandante)[:5] != n(r["mandante"])[:5]: gw = gw[::-1]
        if gw == (int(r["gols_mandante"]), int(r["gols_visitante"])): iguais += 1
        else: difs += 1; print(ano, "placar:", r["data"], r["mandante"], r["gols_mandante"], r["gols_visitante"], r["visitante"], "| wiki", j.mandante, gw, j.visitante, j.pen_m, j.pen_v)
    print(f"{ano}: {len(pk)} jogos RSSSF no pacote; {iguais} iguais à Wikipédia, {difs} diferentes, {sem} sem par")
