"""Clubes das competições do grupo BRA no banco (só leitura): nome, cidade, UF, temporadas, outras competições do banco.
Grava SCRATCH/BRA/clubes_<slug>.tsv. Uso: python -I revisao/BRA/clubes_db.py <pasta_saida>"""
import sqlite3, sys, unicodedata, collections
sys.stdout.reconfigure(encoding="utf-8")
SAIDA = sys.argv[1]
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
cols = [r[1] for r in c.execute("pragma table_info(clube)")]
print(cols)
def chave(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return "".join(ch for ch in s if ch.isalnum())
comps = {}
for cid, slug in c.execute("""select distinct x.clube_id, k.slug from classificacao_final x join edicao e using(edicao_id) join competicao k using(competicao_id)
    union select distinct p.mandante_id, k.slug from partida p join edicao e using(edicao_id) join competicao k using(competicao_id)"""):
    comps.setdefault(cid, set()).add(slug)
todos = {r[0]: r for r in c.execute("select * from clube")}
porchave = collections.defaultdict(list)
for cid, r in todos.items():
    porchave[chave(r[1])].append(cid)
for slug in ["bra-rj-1", "bra-mg-1", "bra-rs-1", "bra-pr-1"]:
    linhas = []
    for cid, n in c.execute("""select clube_id, count(distinct e.edicao_id) from (
        select edicao_id, clube_id from classificacao_final union select edicao_id, mandante_id from partida union select edicao_id, visitante_id from partida) x
        join edicao e using(edicao_id) join competicao k using(competicao_id) where slug=? group by clube_id order by 2 desc""", (slug,)):
        r = todos[cid]
        d = dict(zip(cols, r))
        anos = c.execute("""select min(ano_inicio), max(ano_inicio) from edicao e join competicao k using(competicao_id) where slug=? and edicao_id in (
            select edicao_id from classificacao_final where clube_id=? union select edicao_id from partida where mandante_id=? or visitante_id=?)""", (slug, cid, cid, cid)).fetchone()
        homon = [todos[x][1] for x in porchave[chave(d["nome"])] if x != cid]
        linhas.append("\t".join(map(str, [cid, d["nome"], d.get("cidade"), d.get("estado"), n, f"{anos[0]}-{anos[1]}", ",".join(sorted(comps.get(cid, set()) - {slug})), "|".join(homon)])))
    open(f"{SAIDA}/clubes_{slug}.tsv", "w", encoding="utf-8").write("\n".join(linhas))
    print(slug, len(linhas))
