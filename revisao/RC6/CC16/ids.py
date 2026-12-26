"""RC6 / CC16: mostra no pacote atual as linhas de cada id reconferido (só leitura).
Uso: python -I revisao/RC6/CC16/ids.py > revisao/RC6/CC16/ids_saida.txt (da raiz do projeto)"""
import csv, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def L(slug, arq):
    with open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def jogos(slug, temp, *nomes, campos=("data", "mandante", "gols_mandante", "gols_visitante", "visitante", "resultado_especial", "fonte_id", "observacao")):
    for p in L(slug, "partidas"):
        if p["temporada"] == temp and all(any(n.lower() in p[c].lower() for c in ("mandante", "visitante")) for n in nomes):
            print("   ", " | ".join(p[c] for c in campos))


def cls(slug, temp):
    for r in L(slug, "classificacao_final"):
        if r["temporada"] == temp:
            print("   ", r["posicao"] or "(vazia)", r["clube"], r["jogos"], r["vitorias"], r["empates"], r["derrotas"],
                  r["gols_pro"], r["gols_contra"], r["pontos"], r["situacao"], "|", r["fonte"], "|", r["observacao"][:160])


def ed(slug, temp, *campos):
    for e in L(slug, "edicoes"):
        if e["temporada"] == temp:
            print("   ", {c: e[c] for c in campos})


print("== BRB1-013 (gols 2010-0008, 2003-0009, 2011-0086)")
for p in L("brb-1", "partidas"):
    if p["id"] in ("2010-0008", "2003-0009", "2011-0086", "2008-0096", "2008-0105", "2004-0011"):
        print("   ", p["id"], p["data"], p["mandante"], p["gols_mandante"], p["gols_visitante"], p["visitante"], p["resultado_especial"],
              "| gt:", p["gols_texto"][:100], "| obs:", p["observacao"][:200])
g = L("brb-1", "gols")
print("    colunas gols:", list(g[0].keys()))
for x in g:
    if x.get("partida_id") in ("2010-0008", "2011-0086", "2003-0009"):
        print("    gol", x)
print("== BRB1-022"); cls("brb-1", "2003")
print("== BLZ1-007")
jogos("blz-1", "2016 Apertura", "Freedom Fighters", "FC Belize"); jogos("blz-1", "2017 Clausura", "Police United", "Belmopan")
print("== BLZ1-009"); ed("blz-1", "1991", "campeao", "vice", "observacao"); ed("blz-1", "1991/92", "campeao", "vice", "observacao")
print("== RC5-185"); jogos("bah-1", "2016/17", "Lyford"); jogos("bah-1", "2016/17", "Dynamos", "Bears")
print("== RC5-186"); cls("skn-1", "2001/02"); ed("skn-1", "2001/02", "campeao", "vice", "num_clubes", "observacao")
print("== RC5-187")
for e in L("skn-1", "edicoes"):
    if e["temporada"] >= "2017":
        print("   ", e["temporada"], e["nome_oficial"])
print("== RC5-188"); cls("grn-1", "1999")
print("== RC5-189"); cls("dma-1", "1972")
print("== RC5-190"); jogos("dma-1", "2016/17", "Pointe Michel", "Portsmouth")
print("== RC5-191"); jogos("dma-1", "2012/13", "Pointe Michel", "Bath Estate"); ed("dma-1", "2012/13", "observacao")
print("== RC5-192"); ed("grn-1", "2019/20", "num_clubes"); cls("grn-1", "2019/20")
print("== RC5-194"); ed("brb-1", "1964", "num_clubes")
print("== RC5-195"); jogos("ber-1", "2020/21", "PHC Zebras", "North Village")
print("== RC5-196 (ex. 2003/04 Kouroucien x Saint-Georges)"); jogos("guf-1", "2003/04", "Kouroucien", "Saint-Georges")
print("== RC5-201"); jogos("sur-1", "1991/92", "Robinhood", "Santos"); ed("sur-1", "1991/92", "num_clubes")
print("== RC5-202"); cls("crc-1", "1988/89"); ed("crc-1", "1988/89", "campeao", "vice", "num_clubes")
print("== RC5-203"); jogos("pan-1", "2007 Apertura", "Plaza Amador", "Chiriqu")
print("== RC5-204")
for p in L("usa-1", "partidas"):
    if p["temporada"] == "2001" and p["resultado_especial"] == "n/p":
        print("   ", p["data"], p["rodada"], p["mandante"], "x", p["visitante"], p["fonte_id"], p["observacao"][:120])
print("== RC5-205"); jogos("pur-1", "2005", "Caguas", "Mayag"); jogos("pur-1", "2005", "Quintana", "Magic")
print("== RC5-206")
for s, t in [("jam-1", "1978/79"), ("tri-1", "1971"), ("sur-1", "1941/42"), ("sur-1", "1955"), ("cuw-1", "1923/24"), ("cuw-1", "1939"), ("cuw-1", "1946")]:
    print("   ", s, end=" "); ed(s, t, "campeao", "vice", "formato")
print("== RC5-207"); cls("sur-1", "1955/56")
print("== RC5-208")
jogos("hai-1", "2003 Ouverture", "Capoise", "Cavaly")
for p in L("hai-1", "partidas"):
    if p["temporada"].startswith("2025") and ("annulled" in p["observacao"] or "ESPN" in p["observacao"]):
        print("   ", p["temporada"], p["data"], p["mandante"], p["gols_mandante"], p["gols_visitante"], p["visitante"], p["resultado_especial"], p["observacao"][:160])
n_espn = sum(1 for p in L("hai-1", "partidas") if "a ESPN registra" in p["observacao"] and p["resultado_especial"] == "n/p")
print("    hai-1 n/p com 'a ESPN registra':", n_espn)
jogos("atg-1", "2000/01", "Empire", "Bassa"); jogos("atg-1", "2000/01", "Empire", "Lion Hill"); cls("atg-1", "2000/01")
print("== RC5-193 (posição vazia nas ligas antigas)")
for s in ("sur-1", "atg-1", "lca-1", "mex-1", "crc-1"):
    v = [r for r in L(s, "classificacao_final") if not r["posicao"]]
    print("   ", s, len(v), "com números:", sum(1 for r in v if r["jogos"]), "campeão/vice:", sum(1 for r in v if r["situacao"] in ("campeao", "vice")))
print("== LCA1-007 / VIN1-009: wo restantes")
for s in ("lca-1", "vin-1"):
    from collections import Counter
    print("   ", s, Counter(p["resultado_especial"] for p in L(s, "partidas") if p["resultado_especial"]))
