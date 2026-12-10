# FR-009 (RC5): a lista revisao/FR/datas_tm_ogol_lista.txt contra o pacote atual do fra-1
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, collections, re
P = collections.defaultdict(list)
for r in csv.DictReader(open("data/coleta/fra-1/pacote/partidas.csv", encoding="utf-8")):
    P[(r["temporada"], r["mandante"], r["visitante"])].append(r["data"])
res = collections.Counter(); faltam = []
for l in open("revisao/FR/datas_tm_ogol_lista.txt", encoding="utf-8"):
    if l.startswith("#") or not l.strip():
        continue
    t, par, pac, tm, og, dias, *_ = l.rstrip("\n").split("\t")
    m, v = par.split(" x ", 1)
    m = "FC Nancy (1935)" if m == "Nancy" and t < "1963" else m
    v = "FC Nancy (1935)" if v == "Nancy" and t < "1963" else v
    tm = tm.split()[1]; pac = pac.split()[1]; d = int(dias.split()[0])
    atual = P.get((t, m, v), ["?"])
    grupo = "3+" if d >= 3 else "1-2"
    if tm in atual:
        res[(grupo, "TM")] += 1
    elif pac in atual:
        res[(grupo, "base")] += 1
        if grupo == "3+": faltam.append(l.strip())
    else:
        res[(grupo, "outra:" + ",".join(atual))] += 1; print("nao casou:", l.strip())
print(dict(res))
for f in faltam: print("falta:", f)
