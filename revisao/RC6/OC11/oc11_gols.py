# RC6 / OC11: na nzl-copa (ids que mudaram com a data nova), os gols de cada jogo, pelo conteúdo do jogo, antes (16520fc98^)
# e agora (16520fc98); e os clubes do gols.csv batem com o mandante/visitante do id. Só leitura.
import csv, io, subprocess
from collections import Counter, defaultdict
def ler(arq, rev):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/nzl-copa/pacote/{arq}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
res = {}
for rev in ("16520fc98^", "16520fc98"):
    P = {p["id"]: p for p in ler("partidas", rev)}
    G = defaultdict(list); ruim = []
    for g in ler("gols", rev):
        p = P.get(g["partida_id"])
        if not p: ruim.append(("id sem jogo", g["partida_id"])); continue
        if g["clube"] not in (p["mandante"], p["visitante"]): ruim.append(("clube fora do jogo", g["partida_id"], g["clube"], p["mandante"], p["visitante"]))
        G[(p["temporada"], p["fase"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"])].append((g["clube"], g["jogador"], g["minuto"], g["tipo"]))
    res[rev] = ({k: Counter(v) for k, v in G.items()}, ruim)
a, b = res["16520fc98^"][0], res["16520fc98"][0]
dif = [k for k in a.keys() | b.keys() if a.get(k) != b.get(k)]
print("jogos com gols diferentes (pelo conteúdo):", len(dif), dif[:5])
print("problemas antes:", len(res["16520fc98^"][1]), "agora:", len(res["16520fc98"][1]), res["16520fc98"][1][:5])
