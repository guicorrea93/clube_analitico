# RC6 / OC13 (30/12): regressão base (o que está no site) x 7eba611be. Só leitura.
# python -I revisao/RC6/OC13/oc13_regressao.py
import csv, io, subprocess
from collections import Counter
CUR = "7eba611be"
BASES = {"nzl-1":"7d95b2cfd","nzl-2":"7d95b2cfd","fij-1":"7d95b2cfd","tah-1":"7d95b2cfd","ncl-2":"7d95b2cfd",
         "ncl-copa":"7d95b2cfd","van-2":"7d95b2cfd","fij-copa":"16520fc98","cok-1":"16520fc98","sam-1":"16520fc98",
         "fij-2":"fcad2ea49"}
SAIDA = "revisao/RC6/OC13/oc13_regressao_saida.txt"
def ler(slug, arq, rev):
    r = subprocess.run(["git","show",f"{rev}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    if r.returncode: return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
L = []
for s, BASE in BASES.items():
    L.append(f"===== {s} (base {BASE}) =====")
    ea = {e["temporada"]: e for e in ler(s,"edicoes",BASE)}; eb = {e["temporada"]: e for e in ler(s,"edicoes",CUR)}
    for t in sorted(set(ea)|set(eb)):
        if ea.get(t) != eb.get(t): L.append(f"  EDICAO {t}: " + " | ".join(f"{k}: {ea.get(t,{}).get(k)!r} -> {eb.get(t,{}).get(k)!r}" for k in set(ea.get(t,{}))|set(eb.get(t,{})) if ea.get(t,{}).get(k)!=eb.get(t,{}).get(k)))
    ca = {(c["temporada"],c["clube"]): c for c in ler(s,"classificacao_final",BASE)}
    cb = {(c["temporada"],c["clube"]): c for c in ler(s,"classificacao_final",CUR)}
    if ca != cb: L.append(f"  CLASSIFICACAO mudou: {len(set(ca)^set(cb))} chaves; {sum(1 for k in ca.keys()&cb.keys() if ca[k]!=cb[k])} linhas")
    pa = {p["id"]: p for p in ler(s,"partidas",BASE)}; pb = {p["id"]: p for p in ler(s,"partidas",CUR)}
    L.append(f"  partidas {len(pa)} -> {len(pb)}; saíram {sorted(set(pa)-set(pb))}; entraram {sorted(set(pb)-set(pa))}")
    ja = Counter(p["temporada"] for p in pa.values()); jb = Counter(p["temporada"] for p in pb.values())
    if ja != jb: L.append(f"  JOGOS POR TEMPORADA MUDOU: {[(t,ja[t],jb[t]) for t in set(ja)|set(jb) if ja[t]!=jb[t]]}")
    perdeu = []; troc = []; ndif = 0; colc = Counter()
    for i in sorted(set(pa)&set(pb)):
        a, b = pa[i], pb[i]
        if (a["mandante"],a["visitante"],a["gols_mandante"],a["gols_visitante"]) != (b["mandante"],b["visitante"],b["gols_mandante"],b["gols_visitante"]):
            troc.append(i); L.append(f"  JOGO TROCADO {i}: {a['mandante']} {a['gols_mandante']}-{a['gols_visitante']} {a['visitante']} -> {b['mandante']} {b['gols_mandante']}-{b['gols_visitante']} {b['visitante']}")
        cols = [c for c in a if a[c] != b.get(c)]
        if cols:
            ndif += 1; colc.update(cols)
            if s != "nzl-2": L.append(f"  {i} {a['mandante']} x {a['visitante']} [{a['fase']}]: " + " | ".join(f"{c}: {a[c]!r} -> {b[c]!r}" for c in cols))
            if a["data"] and not b["data"]: perdeu.append(i)
            if a["data"] and b["data"] and a["data"] != b["data"]: L.append(f"  DATA MUDOU {i}: {a['data']} -> {b['data']}")
    L.append(f"  linhas mudadas {ndif}; colunas {dict(colc)}; trocados {troc}; perderam data: {perdeu}")
    ga = [tuple(g.values()) for g in ler(s,"gols",BASE)]; gb = [tuple(g.values()) for g in ler(s,"gols",CUR)]
    L.append(f"  gols {len(ga)} -> {len(gb)}")
    ca_, cb_ = Counter(ga), Counter(gb)
    for x in sorted((ca_-cb_).elements()): L.append(f"    - {x}")
    for x in sorted((cb_-ca_).elements()): L.append(f"    + {x}")
    for arq in ("artilheiros","conferencia","clubes","fases","tabelas_publicadas","edicoes"):
        a_ = Counter(tuple(r.items()) for r in ler(s,arq,BASE)); b_ = Counter(tuple(r.items()) for r in ler(s,arq,CUR))
        for x in (a_-b_).elements(): L.append(f"  [{arq}] - {dict(x)}")
        for x in (b_-a_).elements(): L.append(f"  [{arq}] + {dict(x)}")
open(SAIDA,"w",encoding="utf-8").write("\n".join(L))
