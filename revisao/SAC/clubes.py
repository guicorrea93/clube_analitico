"""Clubes das 7 copas: só-na-copa x cadastros parecidos do mesmo país; homônimos de outros países. Só leitura."""
import sqlite3, sys, re, unicodedata, difflib
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
SL = ["arg-copa","chi-copa","col-copa","ecu-copa","par-copa","uru-copa","ven-copa"]
STOP = {"club","clube","de","del","la","el","los","las","fc","cf","sc","cd","ca","ac","cs","deportivo","deportes","atletico","sport","sporting","social","y","futbol","football","asociacion","union","real","san","santa","1","2","3","the","sd","ad","csd","sad","fbc","futbol","club"}
def norm(s): 
    s = unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]"," ",s)
def toks(s): return {t for t in norm(s).split() if t not in STOP and len(t)>2}
comps = defaultdict(set)
for cid, slug in c.execute("""select distinct x.cl, co.slug from (select edicao_id, mandante_id cl from partida union select edicao_id, visitante_id from partida union select edicao_id, clube_id from classificacao_final) x join edicao e using(edicao_id) join competicao co using(competicao_id)"""):
    comps[cid].add(slug)
info = {r[0]: r[1:] for r in c.execute("select clube_id,nome,pais_id,cidade from clube")}
nomes = defaultdict(set)
for cid, n in c.execute("select clube_id,nome from clube_nome"): nomes[cid].add(n)
porpais = defaultdict(list)
for cid,(n,p,cd) in info.items(): porpais[p].append(cid)
saida = []
for s in SL:
    pais = c.execute("select pais_id from competicao where slug=?", (s,)).fetchone()[0]
    clubes = [cid for cid, cs in comps.items() if s in cs]
    so = [cid for cid in clubes if comps[cid] == {s}]
    saida.append(f"===== {s}: {len(clubes)} clubes, {len(so)} só na copa")
    for cid in sorted(so, key=lambda x: info[x][0]):
        n, p, cd = info[cid]
        tk = toks(n) | set().union(*[toks(x) for x in nomes[cid]] or [set()])
        cands = []
        for o in porpais[p]:
            if o == cid or not comps.get(o): continue
            on, op, ocd = info[o]
            otk = toks(on) | set().union(*[toks(x) for x in nomes[o]] or [set()])
            r = difflib.SequenceMatcher(None, norm(n), norm(on)).ratio()
            inter = tk & otk
            if r > 0.82 or (inter and (len(inter) >= 2 or (cd and ocd and norm(cd)==norm(ocd)))) or (inter and len(tk)==1):
                cands.append(f"{on} [{cid if False else o}; {ocd}; {','.join(sorted(comps[o]))}]")
        if cands:
            saida.append(f"  {n} [{cid}; {cd}] ~ " + " | ".join(cands[:6]))
    # homônimos em outros países (nome normalizado igual)
    for cid in clubes:
        n = info[cid][0]
        for o, (on, op, ocd) in info.items():
            if o != cid and op != info[cid][1] and norm(on).strip() == norm(n).strip():
                saida.append(f"  HOMONIMO outro país: {n} [{cid}] = {on} [{o}, país {op}, {','.join(sorted(comps.get(o,[])))}]")
print("\n".join(saida))
