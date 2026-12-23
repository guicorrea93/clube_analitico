"""Banco: edições cuja última fase de liga se chama "Fase final" e em que a ordem do 3º para baixo (entre os clubes da
fase) não segue a tabela da fase pelos jogos (pontos, saldo). Mostra o alcance do defeito do eh_mata + _GRUPOS.
Uso: python -I revisao/ECU3/fase_final_banco.py"""
import sqlite3, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
q = """select k.slug, e.temporada, e.edicao_id, f.fase_id, e.pontos_vitoria from fase f join edicao e using(edicao_id)
 join competicao k using(competicao_id) where f.nome='Fase final' and f.tipo='liga'
 and f.ordem=(select max(ordem) from fase g where g.edicao_id=e.edicao_id)"""
n = 0
for slug, t, ed, fid, pv in db.execute(q).fetchall():
    pts = Counter(); sg = Counter(); cl = set()
    for m, v, gm, gv in db.execute("select mandante_id, visitante_id, gols_mandante, gols_visitante from partida where fase_id=? and gols_mandante is not null", (fid,)):
        cl |= {m, v}; pts[m] += pv if gm > gv else 1 if gm == gv else 0; pts[v] += pv if gv > gm else 1 if gm == gv else 0
        sg[m] += gm - gv; sg[v] += gv - gm
    pos = dict(db.execute("select clube_id, posicao from classificacao_final where edicao_id=?", (ed,)).fetchall())
    resto = [c for c in sorted(cl, key=lambda c: pos.get(c, 999))][2:]
    ordem = sorted(resto, key=lambda c: (-pts[c], -sg[c]))
    if [pts[c] for c in resto] != [pts[c] for c in ordem]:
        nome = lambda c: db.execute("select nome from clube where clube_id=?", (c,)).fetchone()[0]
        n += 1; print(slug, t, "classificação:", [(nome(c), pos.get(c), pts[c]) for c in resto])
print("edições com a ordem fora da tabela da Fase final:", n)
