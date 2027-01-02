"""BR36 (cópia do BR33, com o commit no argumento): nos níveis com isento (D-268/D-295), os empates nos pontos das fases comuns: a ordem do pacote (518a58421) contra o
desempate oficial dentro dessas fases (vitórias, saldo, gols pró; D-263). Refaz a detecção de isentos.py. Saída:
empates_isento.txt."""
import ast, csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
REV = sys.argv[1] if len(sys.argv) > 1 else "dfaa0825b"
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
def git(c):
    r = subprocess.run(["git", "show", f"{REV}:{c}"], capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else ""
def const(src):
    out = {}
    for n in ast.parse(src).body:
        if isinstance(n, (ast.Assign, ast.AnnAssign)):
            t = n.targets[0] if isinstance(n, ast.Assign) else n.target
            if isinstance(t, ast.Name) and t.id in ("ORDEM", "TURNO_ALCANCE", "FORA_DO_ALCANCE"):
                try: out[t.id] = ast.literal_eval(n.value)
                except Exception: out[t.id] = None
    return out
res = open("revisao/RC6/BR36/empates_isento_" + REV[:7] + ".txt", "w", encoding="utf-8")
for uf in UFS:
    k = const(git(f"coleta/bra-{uf}-1/importar.py"))
    ORDEM, TA, FA = k.get("ORDEM") or {}, k.get("TURNO_ALCANCE") or {}, k.get("FORA_DO_ALCANCE") or set()
    eds = defaultdict(list)
    for p in csv.DictReader(io.StringIO(git(f"data/coleta/bra-{uf}-1/pacote/partidas.csv"))):
        eds[p["temporada"]].append(p)
    cls = defaultdict(list)
    for l in csv.DictReader(io.StringIO(git(f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv"))):
        cls[l["temporada"]].append(l)
    for t, ps in eds.items():
        if not cls[t] or not cls[t][0]["fonte"].startswith("calculada"): continue
        pos = {l["clube"]: int(l["posicao"]) for l in cls[t]}
        pv = 3 if int(t[:4]) >= 1995 else 2
        of = {}
        for p in ps:
            f = p["fase"]
            if f not in of: of[f] = 0 if f in FA else TA.get(f, ORDEM.get(f, 0))
        riv = defaultdict(set)
        for p in ps:
            riv[(p["fase"], p["mandante"])].add(p["visitante"]); riv[(p["fase"], p["visitante"])].add(p["mandante"])
        liga = {f for (f, _), r in riv.items() if len(r) >= 2}
        alc = defaultdict(int); sinal = defaultdict(set)
        for p in ps:
            o = of[p["fase"]]
            for c in (p["mandante"], p["visitante"]):
                alc[c] = max(alc[c], o)
                if o > 0 and "Turno" not in p["fase"] and "Desempate" not in p["fase"]: sinal[c].add(p["fase"])
        nivel = defaultdict(list)
        for c in alc: nivel[alc[c]].append(c)
        for a, cs in nivel.items():
            if len(cs) < 2: continue
            todas = set().union(*(sinal[c] for c in cs))
            def pulou(c):
                topo = max((of.get(f, 0) for f in sinal[c]), default=0)
                return any(f not in sinal[c] and of.get(f, 0) < topo for f in todas)
            if not any(pulou(c) for c in cs): continue
            com = set.intersection(*(sinal[c] for c in cs)) & liga
            if not com: continue
            top = max(of[f] for f in com); fs = {f for f in com if of[f] == top}
            st = defaultdict(lambda: [0, 0, 0, 0])   # pts, v, gp, gc
            for p in ps:
                if p["fase"] not in fs or p["gols_mandante"] == "" or p["gols_visitante"] == "": continue
                x, y = int(p["gols_mandante"]), int(p["gols_visitante"])
                for c, g1, g2 in ((p["mandante"], x, y), (p["visitante"], y, x)):
                    s = st[c]; s[0] += pv * (g1 > g2) + (g1 == g2); s[1] += g1 > g2; s[2] += g1; s[3] += g2
            grupos = defaultdict(list)
            for c in cs:
                if c in pos: grupos[st[c][0]].append(c)
            for ptsv, g in grupos.items():
                if len(g) < 2: continue
                pac = sorted(g, key=lambda c: pos[c])
                ofi = sorted(g, key=lambda c: (-st[c][1], -(st[c][2] - st[c][3]), -st[c][2], pos[c]))
                if pac != ofi:
                    res.write(f"bra-{uf}-1 {t} (fases comuns {sorted(fs)}, {ptsv} p): pacote " +
                              ", ".join(f"{pos[c]}º {c} ({st[c][1]} V, {st[c][2]-st[c][3]:+d})" for c in pac) +
                              " | pelo desempate na fase: " + ", ".join(ofi) + "\n")
res.close()
