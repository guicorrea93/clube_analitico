"""Revisão SAB: clube que joga a 1ª e a 2ª divisão ao mesmo tempo (sinal de dois clubes juntados num cadastro).

Para cada clube, o período (1ª e última data) dos jogos dele em cada edição de <pais>-1 e <pais>-2; avisa quando os
períodos se cruzam. Uso: python -I revisao/SAB/duas_divisoes.py <pais>
"""
import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")

pais = sys.argv[1]
con = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
q = """SELECT k.slug, e.temporada, c.clube_id, c.nome, MIN(p.data), MAX(p.data), COUNT(*)
       FROM partida p JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id)
       JOIN clube c ON c.clube_id IN (p.mandante_id, p.visitante_id)
       WHERE k.slug IN (?, ?) AND p.data IS NOT NULL GROUP BY 1, 2, 3"""
per = {}
for slug, temp, cid, nome, d0, d1, n in con.execute(q, (f"{pais}-1", f"{pais}-2")):
    per.setdefault(cid, []).append((slug, temp, d0, d1, n, nome))
for cid, lst in per.items():
    um = [x for x in lst if x[0].endswith("-1")]
    dois = [x for x in lst if x[0].endswith("-2")]
    for a in um:
        for b in dois:
            if a[2] <= b[3] and b[2] <= a[3]:
                print(f"{a[5]} (id {cid}): {a[0]} {a[1]} {a[2]}..{a[3]} ({a[4]} j) x {b[0]} {b[1]} {b[2]}..{b[3]} ({b[4]} j)")
