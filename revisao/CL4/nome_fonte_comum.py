"""CL4: o mesmo nome de fonte (clube_nome.nome_chave) ligado a dois clube_id do mesmo país, com anos que se cruzam
e sem edição em comum. Só leitura."""
import sys, sqlite3, collections
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
info = {cid: (n, p, ci, r) for cid, n, p, ci, r in c.execute("select clube_id, nome, pais_id, cidade, regiao from clube")}
eds = collections.defaultdict(set); comps = collections.defaultdict(lambda: collections.defaultdict(set))
for cid, eid, slug, a in c.execute("""select x.cid, e.edicao_id, k.slug, e.ano_inicio from (select edicao_id, mandante_id cid from partida union select edicao_id, visitante_id from partida
     union select edicao_id, clube_id from classificacao_final) x join edicao e using(edicao_id) join competicao k using(competicao_id)"""):
    eds[cid].add(eid); comps[cid][slug].add(a)
g = collections.defaultdict(lambda: collections.defaultdict(list))
for cid, nk, f, a1, a2 in c.execute("select clube_id, nome_chave, fonte, ano_inicio, ano_fim from clube_nome"):
    g[(info[cid][1], nk)][cid].append((f, a1, a2))
vistos = set()
for (p, nk), d in sorted(g.items()):
    ids = sorted(d)
    if len(ids) < 2:
        continue
    for a in range(len(ids)):
        for b in range(a + 1, len(ids)):
            i, j = ids[a], ids[b]
            if eds[i] & eds[j] or (i, j) in vistos:
                continue
            ci, cj = (info[i][2] or "").lower(), (info[j][2] or "").lower()
            ri, rj = (info[i][3] or "").upper(), (info[j][3] or "").upper()
            if ci and cj and ci != cj:
                continue
            if (not ci or not cj) and ri and rj and ri != rj:
                continue
            si = {s for s in comps[i]}; sj = {s for s in comps[j]}
            if si & sj:      # jogaram a mesma competição em anos diferentes: provavelmente refundação já decidida
                continue
            ai = {x for s in comps[i].values() for x in s}; aj = {x for s in comps[j].values() for x in s}
            perto = min((abs(x - y) for x in ai for y in aj), default=999)
            if perto > 15:
                continue
            vistos.add((i, j))
            f = lambda k: "; ".join(f"{s} {min(v)}-{max(v)}" for s, v in sorted(comps[k].items()))
            print(f"[{p}] '{nk}': {i} {info[i][0]} ({info[i][2]}) [{f(i)}] x {j} {info[j][0]} ({info[j][2]}) [{f(j)}] dist {perto}")
