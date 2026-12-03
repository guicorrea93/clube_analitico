"""Mostra o jogo no banco e o trecho da página da Wikipédia (es) com os dois clubes. Uso: ver.py slug temporada pagina termo1 termo2"""
import sqlite3, sys, json, re, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
slug, temp, pag, t1, t2 = sys.argv[1:6]
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def n(s): return unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode().lower()
for r in c.execute("""select f.nome,p.data,m.nome,p.gols_mandante,p.gols_visitante,v.nome,p.penaltis_mandante,p.penaltis_visitante,p.resultado_especial,p.fonte,p.fonte_id,p.observacao from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f using(fase_id) join clube m on m.clube_id=p.mandante_id join clube v on v.clube_id=p.visitante_id
   where co.slug=? and e.temporada=?""", (slug, temp)):
    s = n(r[2] + " " + r[5])
    if n(t1) in s and n(t2) in s: print("BANCO:", r)
t = json.load(open(f"data/cache/revisao/SAC/ed_es_{pag}.json", encoding="utf-8"))["parse"]["wikitext"]["*"]
ls = t.split("\n")
for i, l in enumerate(ls):
    if n(t1) in n(l):
        jan = n(" ".join(ls[max(0,i-8):i+9]))
        if n(t2) in jan:
            print("--- linha", i); print("\n".join(ls[max(0,i-6):i+8])[:1500]); break
