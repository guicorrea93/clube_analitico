"""RC6 / CC20: os 6 ids abertos da CONCACAF no pacote do origin/main (430c1fe4).
Uso: python revisao/RC6/CC20/ids.py > revisao/RC6/CC20/ids_saida.txt"""
import csv, io, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
REF = "origin/main"

def ler(slug, arq, ref=REF):
    t = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(t)))

print("== RC5-227 / RC5-231: vit_m/vit_v com a nota da página")
SL = [s + "-1" for s in "aia aru atg bah ber blz bon brb can cay crc cub cuw dma dom glp grn gua guf guy hai hon jam lca mex msr mtq nca pan pur skn slv smn sur sxm tca tri usa vgb vin vir".split()]
tot = Counter(); cnota = Counter(); wo = Counter()
for s in SL:
    for j in ler(s, "partidas"):
        r = j["resultado_especial"]
        if r in ("vit_m", "vit_v"):
            tot[s] += 1
            if "com a nota" in j["observacao"]:
                cnota[s] += 1
                if s in ("sur-1", "cub-1", "atg-1", "vin-1", "blz-1", "glp-1"):
                    print(f"  {s} {j['temporada']} {j['data'] or '-'} {j['mandante']} x {j['visitante']} {r} [{j['gols_mandante']}-{j['gols_visitante']}] {j['fonte_id']} | {j['observacao']}")
            if j["gols_mandante"] or j["gols_visitante"]:
                print("  !! vit com gols", s, j["id"])
        if r == "wo":
            wo[s] += 1
        if "com a nota" in j["observacao"] and r not in ("vit_m", "vit_v"):
            cnota["outro:" + s] += 1
            print(f"  (nota fora de vit) {s} {j['temporada']} {j['mandante']} x {j['visitante']} {r} | {j['observacao'][:160]}")
print("vit_m/vit_v:", sum(tot.values()), dict(tot))
print("com a nota:", sum(v for k, v in cnota.items()), dict(cnota))
print("wo:", sum(wo.values()))
print("== RC5-228 vin-1 2017")
for j in ler("vin-1", "partidas"):
    if j["temporada"] == "2017" and ("antes de" in j["observacao"] or "até" in j["observacao"]):
        print(f"  {j['data'] or '-'} {j['mandante']} x {j['visitante']} {j['fonte_id']} | {j['observacao']}")
print("== 'jogado antes de' / 'jogado até' nas 41")
c = Counter()
for s in SL:
    for j in ler(s, "partidas"):
        o = j["observacao"]
        if "jogado antes de" in o: c[(s, "antes")] += 1
        if "jogado até" in o: c[(s, "até")] += 1
print(dict(c))
print("== BRB1-022 brb-1 2003 / 2004")
for r in ler("brb-1", "classificacao_final"):
    if r["temporada"] in ("2003",) and r["clube"] in ("Brittons Hill", "Benfica (Barbados)"):
        print("  ", r)
print("== BLZ1-007")
for j in ler("blz-1", "partidas"):
    if j["data"] in ("2016-10-09", "2016-12-04", "2017-02-08", "2017-03-18") and ({j["mandante"], j["visitante"]} & {"Freedom Fighters", "Police United (Belize)"}):
        print(f"  {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} | {j['observacao']}")
print("== BLZ1-009")
for e in ler("blz-1", "edicoes"):
    if e["temporada"] in ("1991", "1991/92"):
        print("  ", e["temporada"], e["campeao"], "/", e["vice"], "|", e["observacao"][:200])
