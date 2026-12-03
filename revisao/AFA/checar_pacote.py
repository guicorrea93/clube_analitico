"""Checagens internas do pacote (egy-1, mar-1, alg-1, tun-1):
- pontos fora de ordem na classificação final;
- pontos != V*pv + E*pe + D*pd + ajuste;
- J != V+E+D;
- campeão/vice do edicoes.csv x 1º/2º da classificação;
- soma dos jogos do partidas.csv x classificação (J, V, E, D, GP, GC) nas edições com jogos completos.
Uso: python -I revisao/AFA/checar_pacote.py [slug ...]"""
import csv, os, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def ler(slug, arq):
    return list(csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq), encoding="utf-8")))


def i(x):
    return int(x) if x not in ("", None) else None


for slug in sys.argv[1:] or ["egy-1", "mar-1", "alg-1", "tun-1"]:
    print("=" * 20, slug)
    eds = {e["temporada"]: e for e in ler(slug, "edicoes.csv")}
    cl = defaultdict(list)
    for r in ler(slug, "classificacao_final.csv"):
        cl[r["temporada"]].append(r)
    jogos = defaultdict(list)
    for p in ler(slug, "partidas.csv"):
        jogos[p["temporada"]].append(p)
    for t, e in eds.items():
        pv = i(e["pontos_vitoria"]) or 2
        pe = i(e.get("pontos_empate", "")) if e.get("pontos_empate") else 1
        pd = i(e.get("pontos_derrota", "")) if e.get("pontos_derrota") else 0
        rows = sorted(cl.get(t, []), key=lambda r: int(r["posicao"]))
        msgs = []
        # campeão / vice
        if rows:
            if e["campeao"] and rows[0]["clube"] != e["campeao"]:
                msgs.append(f"campeão {e['campeao']} mas 1º da tabela é {rows[0]['clube']}")
            if e["vice"] and len(rows) > 1 and rows[1]["clube"] != e["vice"]:
                msgs.append(f"vice {e['vice']} mas 2º da tabela é {rows[1]['clube']}")
        # ordem de pontos e contas
        ant = None
        for r in rows:
            J, V, E, D, P, aj = i(r["jogos"]), i(r["vitorias"]), i(r["empates"]), i(r["derrotas"]), i(r["pontos"]), i(r["ajuste_pontos"])
            if None not in (J, V, E, D) and J != V + E + D:
                msgs.append(f"{r['posicao']}º {r['clube']}: J {J} != V+E+D {V+E+D}")
            if None not in (V, E, D, P):
                calc = V * pv + E * pe + D * pd + (aj or 0)
                if calc != P:
                    msgs.append(f"{r['posicao']}º {r['clube']}: pontos {P} != {V}*{pv}+{E}*{pe}+{D}*{pd}{'+'+str(aj) if aj else ''} = {calc}")
            if P is not None and ant is not None and P > ant[1] and "grupo" not in e["formato"] and "fase final" not in e["formato"] and "mata" not in e["formato"]:
                msgs.append(f"{r['posicao']}º {r['clube']} {P}p acima de {ant[0]} {ant[1]}p (ordem)")
            if P is not None:
                ant = (r["clube"], P)
        # soma dos jogos x tabela (só "pontos corridos")
        if e["formato"].startswith("pontos corridos") and jogos.get(t):
            soma = defaultdict(lambda: [0] * 6)
            for p in jogos[t]:
                if p["fase"].startswith("Desempate"):
                    continue
                gm, gv = i(p["gols_mandante"]), i(p["gols_visitante"])
                m, v = p["mandante"], p["visitante"]
                if gm is None or gv is None:
                    continue
                for c, a, b in ((m, gm, gv), (v, gv, gm)):
                    s = soma[c]
                    s[0] += 1
                    s[1] += a > b
                    s[2] += a == b
                    s[3] += a < b
                    s[4] += a
                    s[5] += b
            for r in rows:
                tab = [i(r[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
                if None in tab:
                    continue
                s = soma.get(r["clube"])
                if s and s != tab:
                    msgs.append(f"   jogos x tabela {r['posicao']}º {r['clube']}: jogos {s} tabela {tab}")
        if msgs:
            print(f"-- {t} ({e['formato'][:40]})")
            for m in msgs:
                print("  ", m)
