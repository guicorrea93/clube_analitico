"""Clubes dos 5 estaduais no banco: id, nome, UF, cidade, outras competições; e possíveis duplicados
(mesma chave de nome em outro cadastro do Brasil). Uso: python -I revisao/BRB/clubes.py"""
import sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum
c = comum.db()
comps = defaultdict(set)
for cid, slug in c.execute("""select x.cl, co.slug from (select edicao_id, mandante_id cl from partida union
        select edicao_id, visitante_id from partida union select edicao_id, clube_id from classificacao_final) x
        join edicao using(edicao_id) join competicao co using(competicao_id)"""):
    comps[cid].add(slug)
clubes = {r[0]: r for r in c.execute("select clube_id, nome, regiao, cidade, pais_id, escudo from clube")}
bra = c.execute("select pais_id from pais where codigo='BRA'").fetchone()[0]
porchave = defaultdict(list)
for cid, r in clubes.items():
    if r[4] == bra:
        porchave[comum.chave(r[1])].append(cid)
out = []
for slug, uf in comum.SLUGS.items():
    ids = [cid for cid, s in comps.items() if slug in s]
    out.append("== %s: %d clubes" % (slug, len(ids)))
    for cid in sorted(ids, key=lambda i: clubes[i][1]):
        r = clubes[cid]
        outros = sorted(comps[cid] - {slug})
        dup = [clubes[x][1] + "(" + str(x) + "," + str(clubes[x][2]) + "," + str(clubes[x][3]) + ")" for x in porchave[comum.chave(r[1])] if x != cid]
        flag = ""
        if r[2] and r[2] != uf:
            flag += " UF!=%s" % uf
        if r[4] != bra:
            flag += " PAIS!"
        out.append("  %5d %-35s %s %-20s escudo=%s outras=%s%s%s" % (cid, r[1], r[2], r[3], "sim" if r[5] else "NÃO",
                   ",".join(outros), (" MESMA CHAVE: " + "; ".join(dup)) if dup else "", flag))
Path(__file__).with_name("saida_clubes.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("ok")
