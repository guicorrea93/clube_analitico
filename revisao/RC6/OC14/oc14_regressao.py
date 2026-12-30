# RC6 / OC14 (30/12): regressão base (e3b124fb2~1, o que está no site) x e3b124fb2. Só leitura.
# python -I revisao/RC6/OC14/oc14_regressao.py
import csv, io, subprocess, re
from collections import Counter
CUR = "e3b124fb2"; BASE = "e3b124fb2~1"
LIGAS = "nzl-1 nzl-2 nzl-copa asa-1 asa-2 fij-1 fij-2 fij-copa cok-1 tah-1 tah-2 ncl-1 ncl-2 ncl-copa van-1 van-2 sam-1 sol-1 png-1 tga-1 tah-copa".split()
SAIDA = "revisao/RC6/OC14/oc14_regressao_saida.txt"
def ler(slug, arq, rev):
    r = subprocess.run(["git","show",f"{rev}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    if r.returncode: return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
RX_ANT = re.compile(r"data aproximada \(RSSSF\)")
L = []
for s in LIGAS:
    L.append(f"===== {s} =====")
    ea = {e["temporada"]: e for e in ler(s,"edicoes",BASE)}; eb = {e["temporada"]: e for e in ler(s,"edicoes",CUR)}
    for t in sorted(set(ea)|set(eb)):
        if ea.get(t) != eb.get(t): L.append(f"  EDICAO {t}: " + " | ".join(f"{k}: {ea.get(t,{}).get(k)!r} -> {eb.get(t,{}).get(k)!r}" for k in set(ea.get(t,{}))|set(eb.get(t,{})) if ea.get(t,{}).get(k)!=eb.get(t,{}).get(k)))
    ca = {(c["temporada"],c["clube"]): c for c in ler(s,"classificacao_final",BASE)}
    cb = {(c["temporada"],c["clube"]): c for c in ler(s,"classificacao_final",CUR)}
    if ca != cb:
        L.append(f"  CLASSIFICACAO: saíram {sorted(set(ca)-set(cb))}; entraram {sorted(set(cb)-set(ca))}")
        for k in sorted(ca.keys()&cb.keys()):
            if ca[k]!=cb[k]: L.append(f"    {k}: " + " | ".join(f"{c}: {ca[k][c]!r}->{cb[k].get(c)!r}" for c in ca[k] if ca[k][c]!=cb[k].get(c)))
        # posições 1-3 por temporada
        def top(cc):
            d={}
            for (t,cl),r in cc.items():
                p=r.get("posicao","")
                if p in ("1","2","3"): d.setdefault(t,{})[p]=cl
            return d
        ta, tb = top(ca), top(cb)
        for t in sorted(set(ta)|set(tb)):
            if ta.get(t)!=tb.get(t): L.append(f"    TOP3 {t}: {ta.get(t)} -> {tb.get(t)}")
    pa = {p["id"]: p for p in ler(s,"partidas",BASE)}; pb = {p["id"]: p for p in ler(s,"partidas",CUR)}
    L.append(f"  partidas {len(pa)} -> {len(pb)}; saíram {sorted(set(pa)-set(pb))}; entraram {sorted(set(pb)-set(pa))}")
    ja = Counter(p["temporada"] for p in pa.values()); jb = Counter(p["temporada"] for p in pb.values())
    if ja != jb: L.append(f"  JOGOS POR TEMPORADA MUDOU: {[(t,ja[t],jb[t]) for t in set(ja)|set(jb) if ja[t]!=jb[t]]}")
    perdeu = []; troc = []; ndif = 0; colc = Counter(); d246 = 0; outros_nota = []
    for i in sorted(set(pa)&set(pb)):
        a, b = pa[i], pb[i]
        cols = [c for c in a if a[c] != b.get(c)]
        if not cols: continue
        ndif += 1; colc.update(cols)
        if (a["gols_mandante"],a["gols_visitante"]) != (b["gols_mandante"],b["gols_visitante"]) or \
           (a["mandante"],a["visitante"]) != (b["mandante"],b["visitante"]):
            troc.append(i)
        if a["data"] and not b["data"]: perdeu.append(i)
        only_nota = cols == ["observacao"] or cols == ["nota"]
        nc = [c for c in cols if c in ("observacao","nota")]
        if only_nota and RX_ANT.search(a[nc[0]]) and "data incerta (a página:" in b[nc[0]]:
            d246 += 1
            L.append(f"  D246 {i} {a['data']} | {a[nc[0]]!r} -> {b[nc[0]]!r}")
            continue
        L.append(f"  {i} {a['mandante']} {a['gols_mandante']}-{a['gols_visitante']} {a['visitante']} [{a.get('fase','')}]: " + " | ".join(f"{c}: {a[c]!r} -> {b[c]!r}" for c in cols))
    L.append(f"  RESUMO linhas mudadas {ndif}; D-246 puras {d246}; colunas {dict(colc)}; mando/placar/clube mudou {troc}; perderam data: {perdeu}")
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
