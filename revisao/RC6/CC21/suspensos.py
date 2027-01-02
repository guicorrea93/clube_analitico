"""RC6 / CC21, item 6 (D-259): jogo suspenso e completado depois. Lista, por liga, os jogos com "remaining"/"completed"/
"finished on" na observação, se há o registro "abd" do início (mesma temporada e mesmo par) e a data gravada.
Uso: python revisao/RC6/CC21/suspensos.py > revisao/RC6/CC21/suspensos_saida.txt"""
import sys, re, collections
sys.path.insert(0, "revisao/RC6/CC21")
from comum import SLUGS, ler
PAT = re.compile(r"\bremaining\b|complet|finished on|resumed", re.I)
tot = collections.Counter()
for s in SLUGS:
    pj = ler(s, "partidas")
    abd = collections.defaultdict(list)
    for j in pj:
        if j["resultado_especial"] == "abd":
            abd[(j["temporada"], frozenset((j["mandante"], j["visitante"])))].append(j)
    linhas = []
    for j in pj:
        if j["resultado_especial"] == "abd" or not PAT.search(j["observacao"]):
            continue
        a = abd.get((j["temporada"], frozenset((j["mandante"], j["visitante"]))), [])
        a = [x for x in a if x["data"] <= (j["data"] or "9999")] or a
        nota259 = "suspenso em" in j["observacao"]
        tot[s] += 1
        linhas.append(f"  {j['id']} {j['data'] or '(sem data)'} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}"
                      f" | abd: {', '.join(x['id'] + ' ' + (x['data'] or '?') for x in a) or '-'} | nota D-259: {'sim' if nota259 else 'não'}"
                      f" | {j['observacao'][:80]}")
    if linhas:
        print(f"== {s}: {len(linhas)}")
        print("\n".join(linhas))
print("TOTAL", sum(tot.values()), dict(tot))
