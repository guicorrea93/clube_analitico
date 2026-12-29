# RC6 / OC12 (29/12): regressão 7d95b2cfd^ (= base de cada liga, conferido) x 7d95b2cfd. Só leitura.
# python -I revisao/RC6/OC12/oc12_regressao.py
import csv, io, subprocess
from collections import Counter, defaultdict
CUR, BASE = "7d95b2cfd", "7d95b2cfd^"
LIGAS = ["nzl-1","nzl-2","nzl-copa","tga-2","fij-1","tah-1","tah-2","tah-copa","ncl-2","ncl-copa","van-2"]
SAIDA = "revisao/RC6/OC12/oc12_regressao_saida.txt"

def ler(slug, arq, rev):
    r = subprocess.run(["git","show",f"{rev}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    if r.returncode: return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))

def gi(x):
    try: return int(x)
    except Exception: return 0

L = []
for s in LIGAS:
    L.append(f"===== {s} =====")
    ea = {e["temporada"]: e for e in ler(s,"edicoes",BASE)}; eb = {e["temporada"]: e for e in ler(s,"edicoes",CUR)}
    for t in sorted(set(ea)|set(eb)):
        for k in ("campeao","vice"):
            if ea.get(t,{}).get(k) != eb.get(t,{}).get(k): L.append(f"  EDICAO {t} {k}: {ea.get(t,{}).get(k)!r} -> {eb.get(t,{}).get(k)!r}")
    ca = {(c["temporada"],c["clube"]): c for c in ler(s,"classificacao_final",BASE)}
    cb = {(c["temporada"],c["clube"]): c for c in ler(s,"classificacao_final",CUR)}
    if ca != cb: L.append(f"  CLASSIFICACAO mudou: {len(set(ca)^set(cb))} chaves; {sum(1 for k in ca.keys()&cb.keys() if ca[k]!=cb[k])} linhas")
    pa = {p["id"]: p for p in ler(s,"partidas",BASE)}; pb = {p["id"]: p for p in ler(s,"partidas",CUR)}
    L.append(f"  partidas {len(pa)} -> {len(pb)}; saíram {sorted(set(pa)-set(pb))}; entraram {sorted(set(pb)-set(pa))}")
    ja = Counter(p["temporada"] for p in pa.values()); jb = Counter(p["temporada"] for p in pb.values())
    if ja != jb: L.append(f"  JOGOS POR TEMPORADA MUDOU: {[(t,ja[t],jb[t]) for t in set(ja)|set(jb) if ja[t]!=jb[t]]}")
    perdeu = []
    for i in sorted(set(pa)&set(pb)):
        a, b = pa[i], pb[i]
        if (a["mandante"],a["visitante"],a["gols_mandante"],a["gols_visitante"]) != (b["mandante"],b["visitante"],b["gols_mandante"],b["gols_visitante"]):
            L.append(f"  JOGO TROCADO {i}: {a['mandante']} {a['gols_mandante']}-{a['gols_visitante']} {a['visitante']} -> {b['mandante']} {b['gols_mandante']}-{b['gols_visitante']} {b['visitante']}")
        cols = [c for c in a if a[c] != b.get(c)]
        if cols:
            L.append(f"  {i} {a['mandante']} x {a['visitante']} [{a['fase']}]: " + " | ".join(f"{c}: {a[c]!r} -> {b[c]!r}" for c in cols))
            if a["data"] and not b["data"]: perdeu.append(i)
    L.append(f"  perderam data: {perdeu}")
    ga = [tuple(g.values()) for g in ler(s,"gols",BASE)]; gb = [tuple(g.values()) for g in ler(s,"gols",CUR)]
    L.append(f"  gols {len(ga)} -> {len(gb)}")
    ca_, cb_ = Counter(ga), Counter(gb)
    for x in sorted((ca_-cb_).elements()): L.append(f"    - {x}")
    for x in sorted((cb_-ca_).elements()): L.append(f"    + {x}")
    for arq in ("artilheiros","conferencia","clubes","fases","tabelas_publicadas"):
        a_ = Counter(tuple(r.items()) for r in ler(s,arq,BASE)); b_ = Counter(tuple(r.items()) for r in ler(s,arq,CUR))
        for x in (a_-b_).elements(): L.append(f"  [{arq}] - {dict(x)}")
        for x in (b_-a_).elements(): L.append(f"  [{arq}] + {dict(x)}")
open(SAIDA,"w",encoding="utf-8").write("\n".join(L))
print("\n".join(L))
