# RC6/OC2: banco local (só leitura) x pacote nas marcas das correções desde 773deb0b.
import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def q(s, *a):
    return c.execute(s, a).fetchall()
def ed(slug):
    return q("select e.temporada, count(p.partida_id) from edicao e join competicao co using(competicao_id) left join partida p using(edicao_id) where co.slug=? group by e.temporada order by e.temporada", slug)
for s in ["nzl-1", "tah-1", "ncl-1", "fij-1", "png-1", "sol-1", "van-1", "cok-1", "sam-1", "nzl-copa"]:
    e = ed(s)
    print(s, "edições", len(e), "jogos", sum(n for _, n in e), "últimas", e[-2:] if e else None)
J = """select p.data, m.nome, p.gols_mandante, p.gols_visitante, v.nome, p.observacao from partida p join edicao e using(edicao_id)
 join competicao co using(competicao_id) join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id
 where co.slug=? and e.temporada=? and (m.nome like ? or v.nome like ?)"""
print("nzl-1 1978 Rangers:", q("select count(*) from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join clube m on m.clube_id in (p.mandante_id,p.visitante_id) where co.slug='nzl-1' and e.temporada in ('1978','1979') and m.nome like '%Rangers%' group by m.nome"), q("select nome from clube where nome like 'Courier%'"))
print("tah-1 2003/04 Vénus x Pirae:", [r for r in q(J, "tah-1", "2003/04", "%Vénus%", "%Vénus%") if "Pirae" in r[1] + r[4]])
print("nzl-1 2000 Chch City x Napier:", [r for r in q(J, "nzl-1", "2000", "Christchurch City", "Christchurch City") if "Napier" in r[1] + r[4]])
print("fij-1 2006 Labasa x Nasinu:", [r for r in q(J, "fij-1", "2006", "Labasa", "Labasa") if "Nasinu" in r[1] + r[4]])
print("ncl-1 2002 Poya x Auteuil:", [r for r in q(J, "ncl-1", "2002", "%Poya%", "%Poya%") if "Auteuil" in r[1] + r[4]])
print("None-None no banco (9 ligas):", q("select co.slug, count(*) from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where p.observacao like '%None-None%' group by co.slug"))
print("png-1 2014 fonte Lae City:", q("select cf.fonte from classificacao_final cf join edicao e using(edicao_id) join competicao co using(competicao_id) join clube cl on cl.clube_id=cf.clube_id where co.slug='png-1' and e.temporada='2014' and cl.nome='Lae City'"))
print("fij-1 1991 vice:", q("select e.vice_id, (select nome from clube where clube_id=e.vice_id) from edicao e join competicao co using(competicao_id) where co.slug='fij-1' and e.temporada='1991'"))
print("nzl-1 1994 final:", q(J, "nzl-1", "1994", "Napier%", "Napier%")[-1:])
print("nzl-copa 1971 Seatoun:", [r for r in q(J, "nzl-copa", "1971", "Seatoun", "Seatoun")])
