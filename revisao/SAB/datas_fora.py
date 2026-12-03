"""Revisão SAB: jogos com data fora da temporada (ano errado) e rodadas com datas espalhadas.

Uso: python -I revisao/SAB/datas_fora.py <slug> [<slug>...]
- data antes de 1º/jan do ano_inicio ou depois de 30/jun de ano_fim+1;
- jogo a mais de 120 dias da mediana da sua rodada (mesma fase e grupo).
"""
import sqlite3, sys, statistics
from datetime import date
sys.stdout.reconfigure(encoding="utf-8")

con = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(con.execute("SELECT clube_id, nome FROM clube"))
for slug in sys.argv[1:]:
    print("==", slug)
    linhas = con.execute("""SELECT e.temporada, e.ano_inicio, COALESCE(e.ano_fim, e.ano_inicio), f.nome, p.grupo, p.rodada, p.data,
                            p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante
                            FROM partida p JOIN edicao e USING (edicao_id) JOIN fase f USING (fase_id) JOIN competicao k USING (competicao_id)
                            WHERE k.slug = ? AND p.data IS NOT NULL""", (slug,)).fetchall()
    fora, rod = [], {}
    for t, a0, a1, fa, g, r, d, m, v, gm, gv in linhas:
        try:
            dd = date.fromisoformat(d)
        except ValueError:
            print("DATA INVÁLIDA:", t, fa, d, nome[m], nome[v], gm, gv)
            continue
        if dd < date(a0, 1, 1) or dd > date(a1 + 1, 6, 30):
            fora.append((t, fa, d, nome[m], nome[v], gm, gv))
        rod.setdefault((t, fa, g, r), []).append((dd, nome[m], nome[v], gm, gv, d))
    for x in fora:
        print("FORA DA TEMPORADA:", *x)
    esp = 0
    for k, js in rod.items():
        if k[3] is None or len(js) < 3:
            continue
        med = statistics.median(j[0].toordinal() for j in js)
        for j in js:
            if abs(j[0].toordinal() - med) > 120:
                esp += 1
                print("LONGE DA RODADA:", k[0], k[1], k[2] or "", "rod", k[3], j[5], j[1], j[2], j[3], j[4],
                      "(mediana", date.fromordinal(int(med)).isoformat() + ")")
    print(f"total: {len(linhas)} jogos com data; fora da temporada {len(fora)}; longe da rodada {esp}")
