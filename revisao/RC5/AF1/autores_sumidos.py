"""RC5 AF1: autores de gol (gols.csv) que estavam no pacote de 03/12 e sumiram (ou mudaram) no atual, por jogo
(competição + data + clubes). Só leitura. Uso: python -I revisao/RC5/AF1/autores_sumidos.py"""
import collections, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from regressao import ler, SLUGS, RENOMES
sys.stdout.reconfigure(encoding="utf-8")
out = []
for s in SLUGS:
    def mapa(rev):
        ren = RENOMES.get(s, {}) if rev else {}
        par = {p["id"]: (p["temporada"], p["data"], ren.get(p["mandante"], p["mandante"]), ren.get(p["visitante"], p["visitante"])) for p in ler(s, "partidas", rev)}
        g = collections.defaultdict(collections.Counter)
        for x in ler(s, "gols", rev):
            if x["partida_id"] in par:
                g[par[x["partida_id"]][0], par[x["partida_id"]][2], par[x["partida_id"]][3]][x["jogador"]] += 1
        return g
    a, b = mapa("fd10782e"), mapa(None)
    sumiu = collections.Counter(); novo = collections.Counter()
    for k in set(a) | set(b):
        for j, n in (a.get(k, collections.Counter()) - b.get(k, collections.Counter())).items():
            sumiu[j] += n
        for j, n in (b.get(k, collections.Counter()) - a.get(k, collections.Counter())).items():
            novo[j] += n
    out.append(f"## {s}: autores que saíram {sum(sumiu.values())}, entraram {sum(novo.values())}")
    out.append("   saíram: " + "; ".join(f"{j!r} x{n}" for j, n in sumiu.most_common(60)))
    out.append("   entraram: " + "; ".join(f"{j!r} x{n}" for j, n in novo.most_common(40)))
txt = "\n".join(out)
(Path(__file__).parent / "autores_sumidos.txt").write_text(txt, encoding="utf-8")
print(txt)
