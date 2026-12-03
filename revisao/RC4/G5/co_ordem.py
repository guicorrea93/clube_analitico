"""CO-002/EC-001/EC-002: ordem da classificação final por fase alcançada (pacote, banco, site). Uso: python co_ordem.py <slug>"""
import collections, sys, re
from comum import *
slug = sys.argv[1]
NIV = [(r"^(Final|Finalísima|Desempate do título)$", 5), (r"^(Semifinal|Quadrangular|Hexagonal final|Octogonal final|Triangular|Fase final|Liguilla|Quadrangulares|Cuadrangular)", 4),
       (r"^Quartas", 3), (r"^Oitavas", 2)]
def niv(f):
    for rx, n in NIV:
        if re.search(rx, f): return n
    return 1
P = pacote(slug)
alc = collections.defaultdict(lambda: collections.defaultdict(int))
for r in P:
    if r.get("resultado_especial") in ("anulado",): continue
    for c in (r["mandante"], r["visitante"]):
        alc[r["temporada"]][c] = max(alc[r["temporada"]][c], niv(r["fase"]))
cf = collections.defaultdict(list)
for r in pacote(slug, "classificacao_final.csv"):
    cf[r["temporada"]].append((int(r["posicao"]), r["clube"]))
d = site(slug)
st = {str(e["id"]): [x[0] for x in e["tab"]] for e in d["EDS"]}
con = banco()
bk = collections.defaultdict(list)
for t, p, n in con.execute("select e.temporada, cf.posicao, cl.nome from classificacao_final cf join edicao e using(edicao_id) join competicao co using(competicao_id) join clube cl using(clube_id) where co.slug=? order by 1,2", (slug,)):
    bk[t].append(n)
nviol = 0
for t in cf:
    if max(alc[t].values(), default=1) == 1: continue
    ordem = [c for _, c in sorted(cf[t])]
    lv = [alc[t].get(c, 0) for c in ordem]
    # a partir da 3ª posição, nível não pode subir
    viol = [(i + 1, ordem[i], lv[i]) for i in range(3, len(lv)) if lv[i] > min(lv[2:i])]
    if viol:
        nviol += 1
        print(t, "pacote VIOLA:", viol[:4], "| top6:", list(zip(ordem[:6], lv[:6])))
    if bk[t] != ordem: print(t, "BANCO difere do pacote")
    if st.get(t) and st[t][:len(ordem)] != ordem: print(t, "SITE difere do pacote:", st[t][:5], ordem[:5])
print("edições com fase final:", sum(1 for t in cf if max(alc[t].values(), default=1) > 1), "violações:", nviol)
