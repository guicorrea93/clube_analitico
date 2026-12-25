# RC6 / OC7: conferência dos ids no pacote atual (jogos por competição + temporada + clubes). Só leitura.
# python -I revisao/RC6/OC7/checar.py > revisao/RC6/OC7/checar_saida.txt
import csv, io, re, subprocess, sys
from collections import Counter
sys.path.insert(0, "revisao/RC6/OC6")
from lib import ler, acha, fmt

def mostra(slug, temp, m, v, rev=None):
    for p in acha(ler(slug, rev=rev), temp, m, v):
        print(f"  [{slug}{'@'+rev if rev else ''}] {p['id']} {p['fase']} | " + fmt(p))

def gols_de(slug, pid):
    return [(g["clube"], g["jogador"], g["minuto"], g["tipo"]) for g in ler(slug, "gols") if g["partida_id"] == pid]

print("== NZL1-004 (nzl-1 1994, mata-mata)")
for p in ler("nzl-1"):
    if p["temporada"] == "1994" and p["fase"] != "Fase única" and not p["fase"].startswith("Primeira"):
        print("  ", p["fase"], fmt(p))
print("== RC5-139")
for slug, t, m, v in [("fij-1", "2008", "Labasa", "Rewa"), ("fij-1", "2008", "Navua", "Nasinu"), ("ncl-1", "2011", "Mont-Dore", "Magenta"),
                      ("fij-1", "2009", "Nasinu", "Labasa"), ("fij-1", "2009", "Tavua", "Lautoka"), ("tah-1", "2004/05", "Tefana", "Dragon"),
                      ("nzl-1", "2000", "Mt Wellington", "Manawatu"), ("nzl-1", "2000", "Napier", "Dunedin"), ("fij-1", "2001", "Nasinu", "Lautoka"),
                      ("fij-1", "2008", "Nadi", "Suva")]:
    for p in acha(ler(slug), t, m, v):
        print(f"  [{slug}] {p['id']} " + fmt(p).replace("obs=", "\n        obs=")[:500], "| gols.csv:", gols_de(slug, p["id"]))
e = {x["temporada"]: x for x in ler("tah-1", "edicoes")}
print("  tah-1 2004/05 edicao obs:", e["2004/05"]["observacao"][:400])
print("== RC5-140 (~ no nome, todas da Oceania)")
import glob
for f in glob.glob("data/coleta/*/pacote/gols.csv"):
    s = f.replace("\\", "/").split("/")[2]
    if s.startswith(("nzl", "fij", "ncl", "tah", "tga", "cok", "png", "sol", "van", "sam", "asa", "kir", "tuv")):
        r = [g for g in ler(s, "gols") if "~" in g["jogador"]]
        if r: print("  ", s, r[:5])
for slug, nome in [("tah-1", "Shan Sei"), ("fij-1", "Marika Rodu"), ("nzl-1", "Ayloff"), ("png-1", "Gunemba"), ("png-1", "Maemae"), ("png-1", "Benjamin Mela"), ("sol-1", "George Lui")]:
    print("  ", slug, [(g["partida_id"], g["jogador"], g["minuto"]) for g in ler(slug, "gols") if nome in g["jogador"]][:4])
print("== TGAC-002"); mostra("tga-copa", "2011", "Marist", "Lotoha")
e = {x["temporada"]: x for x in ler("tga-copa", "edicoes")}; print("  ed 2011:", {k: e["2011"][k] for k in ("campeao", "vice", "fontes", "observacao")})
print("  classif 2011:", [(c["clube"], c["posicao"], c["jogos"], c["vitorias"], c["empates"], c["derrotas"], c["gols_pro"], c["gols_contra"]) for c in ler("tga-copa", "classificacao_final") if c["temporada"] == "2011"])
print("== FIJ2-011"); print("  ", ler("fij-2", "artilheiros"))
print("== NZL2-005")
g = ler("nzl-2", "gols"); print("  gols.csv", len(g), Counter(x["partida_id"][:4] for x in g))
mostra("nzl-2", "2001", "North Shore", "Caversham"); print("   gols:", gols_de("nzl-2", acha(ler("nzl-2"), "2001", "North Shore", "Caversham")[0]["id"]))
for p in acha(ler("nzl-2"), "2000", "Metro", "Caversham"): print("  ", p["id"], fmt(p), gols_de("nzl-2", p["id"]))
for p in ler("nzl-2"):
    if p["temporada"] in ("2000", "2001", "2002") and p["gols_texto"]: print("   texto ficou:", p["id"], fmt(p))
print("== NZL2-009")
cl = {c["clube"] for c in ler("nzl-2", "clubes")}
print("  ", [x for x in cl if re.search("Naenae|Gisborne|Blenheim|Rangers AFC|Papanui|Parklands", x)])
print("== NZLC-003"); mostra("nzl-copa", "2000", "Drury", "Greenhithe")
print("== NZLC-005")
for t, m, v in [("1989", "New Plymouth", "Woodleigh"), ("2000", "Palmerston North End", "Brooklyn"), ("1972", "Grey Lynn", "Mt Albert"), ("1979", "Porirua", "Victoria"), ("1987", "Massey", "Red Sox")]:
    mostra("nzl-copa", t, m, v)
print("== NZLC-006")
clc = {c["clube"]: c for c in ler("nzl-copa", "clubes")}
for n in ["Maycenvale", "Maycenvale United", "South End United", "Southend United", "Selwyn", "Selwyn United", "Fury", "AFC Fury", "Kawerau", "Kawerau Town", "Mad Hatters", "Madhatters", "Western Subrubs", "Northern Heart", "Marist Palm. North", "Petone Wests", "Island Bay United Marist"]:
    print("  ", n, "->", clc[n]["nomes_fonte"][:200] if n in clc else "(não existe)")
ps = ler("nzl-copa")
for n in ["Kawerau", "Kawerau Town", "Maycenvale United", "Southend United", "Selwyn United", "AFC Fury"]:
    print("   anos de", n, sorted({p["temporada"] for p in ps if n in (p["mandante"], p["visitante"])}))
print("== NZLC-014")
for p in ps:
    if p["fase"] == "Final" and p["temporada"] in ("1992", "2015", "2022", "2023", "2024"): print("  ", p["temporada"], fmt(p))
print("  2015 sem data:", sum(1 for p in ps if p["temporada"] == "2015" and not p["data"]), "de", sum(1 for p in ps if p["temporada"] == "2015"))
print("== NZLC-015")
gc = ler("nzl-copa", "gols"); print("  gols 2023 com autor:", sum(1 for x in gc if x["partida_id"].startswith("2023")))
for t, m, v in [("2023", "Bucklands", "Warkworth"), ("2023", "South Auckland", "Ngongotaha"), ("2023", "West Auckland", "Papakura")]:
    for p in acha(ps, t, m, v): print("  ", p["id"], fmt(p), gols_de("nzl-copa", p["id"]))
for p in ps:
    if (p["temporada"] == "1986" and p["fase"] == "Final") or (p["temporada"] == "2007" and p["fase"] == "Final"):
        print("  ", p["id"], fmt(p), gols_de("nzl-copa", p["id"]))
print("  jogos 2023 com gols e sem autores no gols.csv:", sum(1 for p in ps if p["temporada"] == "2023" and (int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)) > 0 and not gols_de.__defaults__ and p["id"] not in {x["partida_id"] for x in gc}))
print("== NZLC-016")
for pid in ["1979-0040", "1982-0095", "2013-0111", "2016-0021", "2013-0021"]:
    for p in ps:
        if p["id"] == pid: print("  ", pid, fmt(p))
print("== NZLC-017 / RC5-166")
print("  com grupo:", sum(1 for p in ps if p["grupo"]), "; quartas/semi/final com grupo:", sum(1 for p in ps if p["grupo"] and p["fase"] in ("Quartas de final", "Semifinal", "Final")))
for t, m, v in [("1973", "Naenae", "Christian Youth"), ("1973", "Burndale", "Woolston"), ("1965", "Raumati", "Karori"), ("1979", "North Shore", "Eden"), ("1989", "Waitakere", "Burndale"), ("1971", "Invercargill", "Caversham")]:
    for p in acha(ps, t, m, v): print("  ", p["id"], p["fase"], repr(p["grupo"]), p["mandante"], "x", p["visitante"])
print("== FIJC-002"); [print("  ", p["fase"], fmt(p)) for p in ler("fij-copa") if p["temporada"] == "2004" and p["fase"] in ("Semifinal", "Final")]
print("== NCLC-004"); mostra("ncl-copa", "2003/04", "Gélima", "Poum")
print("== KIR1-010"); mostra("kir-1", "2013", "Makin", "Butaritari")
print("== RC5-162"); print("  ", [(c["clube"], c["jogos"], c["vitorias"], c["gols_pro"], c["gols_contra"], c["fonte"]) for c in ler("cok-copa", "classificacao_final") if c["temporada"] == "2007"])
print("== RC5-164"); mostra("nzl-copa", "2005", "Royal Navy", "Three Kings")
print("== RC5-165"); mostra("nzl-copa", "1965", "Wanganui United", "Western Suburbs"); mostra("nzl-copa", "1968", "Lower Hutt", "Northern")
print("== RC5-168"); mostra("png-1", "2013", "Welgris", "Besta"); mostra("png-1", "2013", "Oro", "Besta")
print("== RC5-169"); e = {x["temporada"]: x for x in ler("tga-1", "edicoes")}; print("  ", e["2023"]["fontes"], "|", e["2023"]["observacao"])
print("== RC5-167 fij-1 2000 early May"); mostra("fij-1", "2000", "Lautoka", "Navua"); mostra("fij-1", "2000", "Labasa", "Lautoka")
