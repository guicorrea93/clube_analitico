"""RC4/G1: QC-007 (inglês em observacao e notas de rodapé em gols_texto) no pacote e no banco."""
import re
from comum import *
con = banco()
EN = re.compile(r"\b(played|abandoned|awarded|match|leg|after|players?|fielded|bye|clubs|replayed|walkover|withdrew|annulled|ineligible|suspended|in the|was|were|and the)\b", re.I)
ROD = re.compile(r"(\[[a-z*\d]\]|\(\*\)|- The |\bThe \d)")
for s in ["bra-serie-c", "bra-serie-d", "bra-copa-do-brasil"]:
    P = pacote(s)
    obs = [(r["temporada"], r["mandante"], r["visitante"], r["observacao"]) for r in P if r["observacao"] and EN.search(r["observacao"])]
    gt = [(r["temporada"], r["mandante"], r["visitante"], r["gols_texto"][-120:]) for r in P if r["gols_texto"] and (ROD.search(r["gols_texto"]) or EN.search(r["gols_texto"]))]
    print("==", s, "pacote: obs em inglês", len(obs), "gols_texto com nota/inglês", len(gt))
    for x in obs[:6]: print("   obs", x)
    for x in gt[:6]: print("   gt ", x)
    bo = con.execute("SELECT e.temporada, cm.nome, cv.nome, p.observacao, p.gols_texto FROM partida p JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id) JOIN clube cm ON cm.clube_id=p.mandante_id JOIN clube cv ON cv.clube_id=p.visitante_id WHERE c.slug=?", (s,)).fetchall()
    bobs = [x[:4] for x in bo if x[3] and EN.search(x[3])]
    bgt = [x[:3] + (x[4][-120:],) for x in bo if x[4] and (ROD.search(x[4]) or EN.search(x[4]))]
    print("   banco: obs em inglês", len(bobs), "gols_texto com nota/inglês", len(bgt))
    for x in bobs[:4]: print("   b-obs", x)
    for x in bgt[:4]: print("   b-gt ", x)
# exemplos do achado
for s, t, a, b in [("bra-serie-c", "1999", "Fluminense", "Moto Club"), ("bra-serie-c", "2001", "Tocantinópolis", "Moto Club"), ("bra-serie-c", "2003", "Americano-RJ", "Goytacaz"), ("bra-copa-do-brasil", "1998", "Botafogo", "São Raimundo")]:
    for r in jogo_banco(con, s, t, a, b): print("  ex", s, r[1], r[2], r[3], "|", r[12])
