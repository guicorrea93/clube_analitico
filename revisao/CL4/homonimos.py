"""CL4: homônimos (nome de exibição igual ou mesmo arquivo de escudo) entre clube_ids. Só leitura."""
import sqlite3, unicodedata, json, collections, sys
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def slugf(n):
    s = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return "".join(ch if ch.isalnum() else "-" for ch in s).strip("-")
comps = collections.defaultdict(set); jogos = collections.Counter()
for k, cid, n in c.execute("""select k.slug, x.cid, count(*) from (select edicao_id, mandante_id cid from partida union all select edicao_id, visitante_id from partida
   union all select edicao_id, clube_id from classificacao_final) x join edicao e using(edicao_id) join competicao k using(competicao_id) group by 1,2"""):
    comps[cid].add(k); jogos[cid] += n
cl = {r[0]: r for r in c.execute("select c.clube_id,c.nome,p.codigo,c.cidade,c.regiao from clube c join pais p using(pais_id)")}
pornome = collections.defaultdict(list); porslug = collections.defaultdict(list)
for cid, r in cl.items():
    pornome[r[1]].append(cid); porslug[slugf(r[1])].append(cid)
saida = []
print("== nome igual em mais de um clube_id ==")
for n, ids in sorted(pornome.items()):
    if len(ids) > 1:
        ativos = [i for i in ids if comps[i]]
        mesmo = set.intersection(*[comps[i] for i in ids]) if all(comps[i] for i in ids) else set()
        print(n, [(i, cl[i][2], cl[i][3], sorted(comps[i]), jogos[i]) for i in ids], "MESMA COMP:" if mesmo else "", sorted(mesmo))
        saida.append({"tipo": "nome", "nome": n, "ids": [(i, cl[i][2], cl[i][3], sorted(comps[i]), jogos[i]) for i in ids]})
print("\n== nomes diferentes, mesmo arquivo de escudo ==")
for s, ids in sorted(porslug.items()):
    nomes = {cl[i][1] for i in ids}
    if len(nomes) > 1:
        print(s, [(i, cl[i][1], cl[i][2], cl[i][3], sorted(comps[i]), jogos[i]) for i in ids])
        saida.append({"tipo": "slug", "slug": s, "ids": [(i, cl[i][1], cl[i][2], cl[i][3], sorted(comps[i]), jogos[i]) for i in ids]})
print("\nclubes sem jogo nem classificação:", sum(1 for i in cl if not comps[i]))
json.dump(saida, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
