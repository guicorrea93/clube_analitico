"""Mata-mata sem decisão: confronto empatado sem pênaltis nos campos (e se o gol fora resolve); pênaltis só na observação. Só leitura."""
import sqlite3, sys, re
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
SL = ["arg-copa","chi-copa","col-copa","ecu-copa","par-copa","uru-copa","ven-copa"]
nome = dict(c.execute("select clube_id,nome from clube"))
for s in SL:
    print("=====", s)
    # observação com pênaltis e campos vazios
    for r in c.execute("""select e.temporada,f.nome,p.data,p.mandante_id,p.gols_mandante,p.gols_visitante,p.visitante_id,p.observacao from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f using(fase_id)
        where co.slug=? and p.penaltis_mandante is null and (lower(p.observacao) like '%pen%' or lower(p.observacao) like '%nalti%')""",(s,)):
        print(f"  OBS-PEN {r[0]} {r[1]} {r[2]} {nome[r[3]]} {r[4]}-{r[5]} {nome[r[6]]} | {r[7][:120]}")
    rows = c.execute("""select e.temporada,f.fase_id,f.nome,f.tipo,coalesce(p.grupo,''),p.data,p.mandante_id,p.visitante_id,p.gols_mandante,p.gols_visitante,p.penaltis_mandante,p.penaltis_visitante,coalesce(p.resultado_especial,''),coalesce(p.observacao,'')
        from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f using(fase_id) where co.slug=? order by e.ano_inicio,f.ordem,p.data""",(s,)).fetchall()
    tie = defaultdict(list)
    for r in rows:
        if r[3] != "mata_mata" and "Final" not in r[2] and "final" not in r[2]: continue
        if re.search(r"grupo|pontos corridos|quadrangular|Fase única", r[2], re.I): continue
        tie[(r[0], r[1], frozenset((r[6], r[7])))].append(r)
    for (t, fid, par), js in tie.items():
        if any(j[12] for j in js) or any(j[8] is None for j in js): continue
        if len(par) < 2:
            print(f"  CLUBE CONTRA ELE MESMO {t} {js[0][2]} {nome[list(par)[0]]}"); continue
        a, b = sorted(par)
        ga = sum(j[8] if j[6]==a else j[9] for j in js); gb = sum(j[9] if j[6]==a else j[8] for j in js)
        pens = [j for j in js if j[10] is not None]
        if len(js) > 3:
            print(f"  >3 JOGOS {t} {js[0][2]} {nome[a]} x {nome[b]}: {len(js)}"); continue
        if ga == gb and not pens:
            fora = ""
            if len(js) == 2:
                fa = sum(j[9] for j in js if j[7]==a); fb = sum(j[9] for j in js if j[7]==b)
                fora = f" (gol fora: {nome[a]} {fa} x {fb} {nome[b]})" if fa != fb else " (gol fora empata)"
            desc = "; ".join(f"{j[5]} {nome[j[6]]} {j[8]}-{j[9]} {nome[j[7]]}" + (f" [{j[13][:50]}]" if j[13] else "") for j in js)
            print(f"  EMPATE SEM PEN {t} {js[0][2]} agregado {ga}-{gb}{fora}: {desc}")
        if pens and ga != gb:
            print(f"  PEN COM AGREGADO DIFERENTE {t} {js[0][2]} {nome[a]} {ga}-{gb} {nome[b]}")
        if len(pens) == 1 and len(js) == 2 and pens[0] is js[0] and js[0][5] and js[1][5] and js[0][5] < js[1][5]:
            print(f"  PEN NO 1º JOGO {t} {js[0][2]} {nome[a]} x {nome[b]}")
        if len(pens)==1 and len(js)==2 and (js[0][5] is None or js[1][5] is None):
            j0 = [j for j in js if j[5] is None]
            if j0 and j0[0][10] is not None:
                print(f"  PEN NO JOGO SEM DATA (ordem incerta) {t} {js[0][2]} {nome[a]} x {nome[b]}")
