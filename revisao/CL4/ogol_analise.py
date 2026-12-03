"""CL4: a partir de ogol_ids.json: (A) um id do ogol ligado a vários clube_id (mesmo clube em cadastros diferentes?);
(B) um clube_id ligado a vários ids do ogol (clubes diferentes juntados?). Só leitura."""
import sys, json, sqlite3, collections
sys.stdout.reconfigure(encoding="utf-8")
d = json.load(open(sys.argv[1], encoding="utf-8"))
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
cl = {r[0]: r[1:] for r in c.execute("select c.clube_id, c.nome, p.codigo, c.cidade from clube c join pais p using(pais_id)")}
por_oid = collections.defaultdict(lambda: collections.defaultdict(set))
por_cid = collections.defaultdict(lambda: collections.defaultdict(set))
for slug, ano, oid, onome, img, cid in d["pares"]:
    por_oid[oid][cid].add((slug, ano, onome))
    por_cid[cid][oid].add((slug, ano, onome))
def resumo(xs):
    por = collections.defaultdict(list)
    for s, a, n in xs: por[(s, n)].append(a)
    return "; ".join(f"{s} '{n}' {min(a)}-{max(a)}" for (s, n), a in sorted(por.items()))
print("=== (A) um id do ogol, vários clube_id ===")
nA = 0
for oid, cids in sorted(por_oid.items()):
    if len(cids) > 1:
        nA += 1
        print(f"ogol {oid}:")
        for cid, xs in cids.items():
            print(f"   {cid} {cl[cid][0]} ({cl[cid][1]}, {cl[cid][2]}): {resumo(xs)}")
print("total A:", nA)
print("\n=== (B) um clube_id, vários ids do ogol ===")
nB = 0
for cid, oids in sorted(por_cid.items(), key=lambda x: cl[x[0]][0]):
    if len(oids) > 1:
        nB += 1
        print(f"{cid} {cl[cid][0]} ({cl[cid][1]}, {cl[cid][2]}):")
        for oid, xs in oids.items():
            print(f"   ogol {oid}: {resumo(xs)}")
print("total B:", nB)
