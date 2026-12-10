"""RC5 AF1: jogos que tinham autores de gol em 03/12 e perderam autores no pacote atual; nomes com aspas
desbalanceadas ou com texto de nota. Só leitura. Uso: python -I revisao/RC5/AF1/autores_jogos.py"""
import collections, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from regressao import ler, SLUGS, RENOMES
sys.stdout.reconfigure(encoding="utf-8")
out = []
for s in SLUGS:
    def mapa(rev):
        ren = RENOMES.get(s, {}) if rev else {}
        par = {p["id"]: p for p in ler(s, "partidas", rev)}
        g = collections.defaultdict(list)
        for x in ler(s, "gols", rev):
            p = par.get(x["partida_id"])
            if p:
                g[(p["temporada"], ren.get(p["mandante"], p["mandante"]), ren.get(p["visitante"], p["visitante"]), p["gols_mandante"], p["gols_visitante"])].append(x["jogador"])
        return g, par
    (a, _), (b, parb) = mapa("fd10782e"), mapa(None)
    perdas = []
    for k, js in a.items():
        n0, n1 = len(js), len(b.get(k, []))
        if n1 < n0 and s != "cod-1" or (s == "cod-1" and n1 < n0 and k[0] != "2005/06" or (s == "cod-1" and k[0] == "2005/06" and n1 < n0 and "AS Dragons" not in k)):
            perdas.append((k, n0, n1, js, b.get(k, [])))
    out.append(f"## {s}: jogos que perderam autores: {len(perdas)} (autores perdidos: {sum(x[1]-x[2] for x in perdas)})")
    for k, n0, n1, j0, j1 in sorted(perdas)[:40]:
        out.append(f"   {k[0]} {k[1]} {k[3]}-{k[4]} {k[2]}: {n0} -> {n1}; antes {j0}; agora {j1}")
    ruins = [(p["temporada"], p["mandante"], p["visitante"], x["jogador"]) for x in ler(s, "gols") for p in [parb.get(x["partida_id"], {})]
             if x["jogador"].count('"') % 2 == 1 or re.search(r"\b(result|stood|later|revoked|awarded|match)\b|\]|\[", x["jogador"])]
    out.append(f"   nomes com aspas desbalanceadas ou texto de nota: {len(ruins)}")
    for r in ruins[:15]:
        out.append(f"      {r}")
txt = "\n".join(out)
(Path(__file__).parent / "autores_jogos.txt").write_text(txt, encoding="utf-8")
print(txt)
