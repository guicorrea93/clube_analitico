"""RC6/AF6: varreduras simples no pacote atual. Uso: python revisao/RC6/AF6/varredura.py <slug>"""
import csv, re, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug = sys.argv[1]
P = f"data/coleta/{slug}/pacote/"
def ler(a):
    return list(csv.DictReader(open(P + a, encoding="utf-8")))
E = {r["temporada"]: r for r in ler("edicoes.csv")}
J = ler("partidas.csv")
C = ler("classificacao_final.csv")
CL = ler("clubes.csv")
print(f"== {slug}: {len(E)} edições, {len(J)} jogos, {len(CL)} clubes")
n = Counter()
for r in J:
    if r["mandante"] == r["visitante"]:
        print("CLUBE x ELE MESMO", r["id"], r["mandante"])
rep = Counter((r["temporada"], r["data"], r["mandante"], r["visitante"]) for r in J if r["data"])
for k, v in rep.items():
    if v > 1:
        print("JOGO REPETIDO", k, v)
dia = defaultdict(list)
for r in J:
    if r["data"]:
        for c in (r["mandante"], r["visitante"]):
            dia[(r["temporada"], r["data"], c)].append(r["id"])
d2 = [(k, v) for k, v in dia.items() if len(v) > 1]
print("clube com 2 jogos no mesmo dia:", len(d2))
for k, v in d2[:30]:
    print("   ", k, v)
for t, e in E.items():
    if e["vice"] and not e["campeao"]:
        print("VICE SEM CAMPEÃO", t, e["vice"])
    v = [r["clube"] for r in C if r["temporada"] == t and r["situacao"] == "vice"]
    if (e["vice"] or "") != (v[0] if v else ""):
        print("VICE edicoes x classificação", t, e["vice"], v)
fora = 0
for r in J:
    if not r["data"]:
        continue
    e = E[r["temporada"]]
    y = int(r["data"][:4])
    if r["data"].startswith("0000") or y < int(e["ano_inicio"]) - 1 or y > int(e["ano_fim"]) + 1:
        print("DATA FORA", r["id"], r["data"]); fora += 1
    elif not (int(e["ano_inicio"]) <= y <= int(e["ano_fim"])):
        print("data fora do(s) ano(s) da edição (±1)", r["id"], r["data"], r["mandante"], r["visitante"])
print("datas fora da janela:", fora)
nomes = {r["clube"] for r in CL} | {r["mandante"] for r in J} | {r["visitante"] for r in J}
for nm in sorted(nomes):
    if re.fullmatch(r"[\d\W]+", nm) or "�" in nm or "Ã" in nm:
        print("NOME ESTRANHO", nm)
semcad = nomes - {r["clube"] for r in CL}
print("clubes de jogos sem cadastro:", sorted(semcad))
# rebaixado que joga a edição seguinte
ords = list(E)
for i, t in enumerate(ords[:-1]):
    nxt = ords[i + 1]
    jog_nxt = {r["mandante"] for r in J if r["temporada"] == nxt} | {r["visitante"] for r in J if r["temporada"] == nxt} \
        | {r["clube"] for r in C if r["temporada"] == nxt}
    for r in C:
        if r["temporada"] == t and r["situacao"] == "rebaixado" and r["clube"] in jog_nxt:
            print("REBAIXADO NA EDIÇÃO SEGUINTE", t, "->", nxt, r["clube"])
# num_clubes x linhas
for t, e in E.items():
    k = sum(1 for r in C if r["temporada"] == t)
    if e["num_clubes"] and e["num_clubes"] != "0" and int(e["num_clubes"]) == k and k <= 4:
        print("num_clubes = nº de linhas (<=4)", t, e["num_clubes"], e["formato"])
