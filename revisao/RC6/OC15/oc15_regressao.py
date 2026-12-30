# RC6 / OC15 (30/12): regressão base e3b124fb2 (liberado) x a60abe8e7. Só leitura.
# python -I revisao/RC6/OC15/oc15_regressao.py
import csv, io, subprocess
from collections import Counter, defaultdict
BASE, CUR = "e3b124fb2", "a60abe8e7"
SAIDA = "revisao/RC6/OC15/oc15_regressao_saida.txt"
def ler(slug, arq, rev):
    r = subprocess.run(["git","show",f"{rev}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    return [] if r.returncode else list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
L = []
for s in ["nzl-copa", "fij-copa"]:
    L.append(f"===== {s} =====")
    for arq in ["edicoes","gols","artilheiros","fases","tabelas_publicadas"]:
        a, b = ler(s,arq,BASE), ler(s,arq,CUR)
        L.append(f"  {arq}: {'igual' if a==b else 'MUDOU'} ({len(a)} -> {len(b)})")
    def top(rev):
        d = defaultdict(dict)
        for c in ler(s,"classificacao_final",rev):
            if c["posicao"] in ("1","2","3"): d[c["temporada"]][c["posicao"]] = c["clube"]
        return d
    ta, tb = top(BASE), top(CUR)
    L.append(f"  top3 mudou: {[(t, ta.get(t), tb.get(t)) for t in sorted(set(ta)|set(tb)) if ta.get(t)!=tb.get(t)]}")
    ca = {(c["temporada"],c["clube"]): c for c in ler(s,"classificacao_final",BASE)}
    cb = {(c["temporada"],c["clube"]): c for c in ler(s,"classificacao_final",CUR)}
    L.append(f"  classificação: clubes saíram {sorted(set(ca)-set(cb))}, entraram {sorted(set(cb)-set(ca))}")
    for k in sorted(ca.keys() & cb.keys()):
        dif = [c for c in ca[k] if c != "posicao" and ca[k][c] != cb[k][c]]
        if dif: L.append(f"    {k}: " + " | ".join(f"{c}: {ca[k][c]}->{cb[k][c]}" for c in dif))
    pa, pb = ler(s,"partidas",BASE), ler(s,"partidas",CUR)
    ja, jb = Counter(p["temporada"] for p in pa), Counter(p["temporada"] for p in pb)
    L.append(f"  partidas {len(pa)} -> {len(pb)}; jogos por temporada mudou: {[(t,ja[t],jb[t]) for t in set(ja)|set(jb) if ja[t]!=jb[t]]}")
    chave = lambda p: (p["temporada"], p["fase"], p["mandante"], p["visitante"])
    ka = defaultdict(list); kb = defaultdict(list)
    for p in pa: ka[chave(p)].append(p)
    for p in pb: kb[chave(p)].append(p)
    L.append(f"  jogos (temporada, fase, mandante, visitante) só na base: {sorted(set(ka)-set(kb))}")
    L.append(f"  só no novo: {sorted(set(kb)-set(ka))}")
    perdeu = []
    for k in sorted(set(ka) & set(kb)):
        for a, b in zip(ka[k], kb[k]):
            cols = [c for c in a if c != "id" and a[c] != b[c]]
            if a["data"] and not b["data"]: perdeu.append((a["id"], k))
            if cols or a["id"] != b["id"]:
                L.append(f"  {a['id']}->{b['id']} {k[0]} {k[1]} {k[2]} x {k[3]}: " + " | ".join(f"{c}: {a[c]!r} -> {b[c]!r}" for c in cols))
    L.append(f"  jogos que perderam a data: {perdeu}")
    # mesmo id, jogo diferente
    ida = {p["id"]: chave(p) for p in pa}; idb = {p["id"]: chave(p) for p in pb}
    mud = [(i, ida[i][2]+" x "+ida[i][3], idb[i][2]+" x "+idb[i][3]) for i in sorted(ida.keys() & idb.keys()) if ida[i] != idb[i]]
    L.append(f"  partida_id que mudaram de jogo ({len(mud)}):")
    for m in mud: L.append(f"    {m[0]}: {m[1]} -> {m[2]}")
    # varreduras no novo
    dia = Counter()
    for p in pb:
        if p["data"]:
            for c in (p["mandante"], p["visitante"]): dia[(p["data"], c)] += 1
    L.append(f"  clube com 2 jogos no dia (novo): {[k for k,v in dia.items() if v>1]}")
    diab = Counter()
    for p in pa:
        if p["data"]:
            for c in (p["mandante"], p["visitante"]): diab[(p["data"], c)] += 1
    L.append(f"  clube com 2 jogos no dia (base): {[k for k,v in diab.items() if v>1]}")
    L.append(f"  clube contra ele mesmo: {[p['id'] for p in pb if p['mandante']==p['visitante']]}")
    rep = Counter((p["data"], p["mandante"], p["visitante"]) for p in pb if p["data"])
    L.append(f"  jogo repetido: {[k for k,v in rep.items() if v>1]}")
    L.append(f"  datas vazias {sum(not p['data'] for p in pa)} -> {sum(not p['data'] for p in pb)}")
    ga = sum(int(p['gols_mandante'] or 0)+int(p['gols_visitante'] or 0) for p in pa)
    gb = sum(int(p['gols_mandante'] or 0)+int(p['gols_visitante'] or 0) for p in pb)
    L.append(f"  gols nas partidas {ga} -> {gb}")
open(SAIDA,"w",encoding="utf-8").write("\n".join(L)+"\n")
print("\n".join(L))
