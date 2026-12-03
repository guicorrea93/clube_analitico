"""CL4: clube_id com intervalo grande (>= 30 anos) entre duas participações no banco (todas as competições juntas),
com os nomes de fonte de antes e de depois do intervalo. Sinal de clubes diferentes juntados. Só leitura."""
import sys, sqlite3, collections
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
info = {cid: (n, p, ci) for cid, n, p, ci in c.execute("select c.clube_id, c.nome, p.codigo, c.cidade from clube c join pais p using(pais_id)")}
anos = collections.defaultdict(lambda: collections.defaultdict(set))
for cid, slug, a in c.execute("""select x.cid, k.slug, e.ano_inicio from (select edicao_id, mandante_id cid from partida union select edicao_id, visitante_id from partida
     union select edicao_id, clube_id from classificacao_final) x join edicao e using(edicao_id) join competicao k using(competicao_id)"""):
    anos[cid][a].add(slug)
nomes = collections.defaultdict(list)
for cid, n, f, a1, a2 in c.execute("select clube_id, nome, fonte, ano_inicio, ano_fim from clube_nome"):
    nomes[cid].append((a1 or 0, a2 or 9999, f, n))
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 30
saida = []
for cid, d in anos.items():
    xs = sorted(d)
    for a, b in zip(xs, xs[1:]):
        if b - a >= LIM:
            antes = sorted({n for a1, a2, f, n in nomes[cid] if a1 <= a + 1 and a2 >= a - 1})
            depois = sorted({n for a1, a2, f, n in nomes[cid] if a1 <= b + 1 and a2 >= b - 1})
            saida.append((b - a, cid, a, b, "/".join(sorted(d[a])), "/".join(sorted(d[b])), antes, depois))
saida.sort(reverse=True)
for gap, cid, a, b, sa, sb, antes, depois in saida:
    n, p, ci = info[cid]
    print(f"{gap:3d} anos | {cid} {n} ({p}, {ci}) | {a} [{sa}] {antes[:4]} -> {b} [{sb}] {depois[:4]} | total {len(anos[cid])} anos")
print("casos:", len(saida))
