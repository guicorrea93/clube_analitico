# RC6 / OC8: fij-1, gols novos de fcad2ea4 ("Nome (2)"): por jogo, gols do gols.csv x placar, por clube; nomes. Só leitura.
import csv, io, subprocess, re
from collections import Counter, defaultdict
def ler(arq, rev=None):
    c = f"data/coleta/fij-1/pacote/{arq}.csv"
    t = subprocess.run(["git","show",f"{rev}:{c}"],capture_output=True).stdout.decode("utf-8-sig") if rev else open(c,encoding="utf-8-sig").read()
    return list(csv.DictReader(io.StringIO(t)))
ps = {p["id"]: p for p in ler("partidas")}
pa = {(p["temporada"], p["fonte_id"]): p for p in ler("partidas", "a66277554")}
ga, gb = ler("gols", "a66277554"), ler("gols")
ca = Counter(g["partida_id"] for g in ga); cb = Counter(g["partida_id"] for g in gb)
L = [f"gols.csv: {len(ga)} -> {len(gb)} (+{len(gb)-len(ga)}); jogos com gols mudados: {sum(1 for k in set(ca)|set(cb) if ca[k]!=cb[k])}"]
porj = defaultdict(list)
for g in gb: porj[g["partida_id"]].append(g)
prob = []
tot = 0
for k in sorted(set(ca) | set(cb)):
    if ca[k] == cb[k]: continue
    p = ps[k]; gs = porj[k]
    ant = pa.get((p["temporada"], p["fonte_id"]), {})
    n_m = sum(1 for g in gs if g["clube"] == p["mandante"]); n_v = sum(1 for g in gs if g["clube"] == p["visitante"])
    outros = [g["clube"] for g in gs if g["clube"] not in (p["mandante"], p["visitante"])]
    gm, gv = int(p["gols_mandante"] or 0), int(p["gols_visitante"] or 0)
    ok = n_m <= gm and n_v <= gv and not outros
    full = n_m == gm and n_v == gv
    tot += cb[k] - ca[k]
    nomes = [g["jogador"] for g in gs]
    ruim = [n for n in nomes if re.search(r"\(|\)|\d|\?|^\s*$|;|,", n)]
    L.append(f"{'OK ' if ok else 'ERRO'} {'(todos)' if full else '(parcial)'} {k} {p['temporada']} {p['data']} {p['mandante']} {gm}-{gv} {p['visitante']}: "
             f"{ca[k]} -> {cb[k]} gols (m {n_m}, v {n_v}{', outros '+str(outros) if outros else ''}); texto antes {ant.get('gols_texto','')!r}; agora {p['gols_texto']!r}; "
             f"nomes {Counter(nomes).most_common()}" + (f"; NOMES ESTRANHOS {ruim}" if ruim else ""))
    if not ok or ruim: prob.append(k)
L.append(f"soma das diferenças {tot}; com problema: {prob}")
# gols_texto que ficou com "(n)" sem ir para o gols.csv
sobra = [(p["id"], p["gols_texto"]) for p in ps.values() if re.search(r"\(\d\)", p["gols_texto"])]
L.append(f"jogos com '(n)' ainda no gols_texto: {len(sobra)} {sobra[:5]}")
open("revisao/RC6/OC8/fij1_gols_saida.txt", "w", encoding="utf-8").write("\n".join(L))
print("\n".join(L))
