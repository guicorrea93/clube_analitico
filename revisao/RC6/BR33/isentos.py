"""BR33: refaz, com as constantes ORDEM/TURNO_ALCANCE/FORA_DO_ALCANCE do importar.py de cada UF no 518a58421, a detecção do
isento da classificacao() (só a fase, sem rótulo de grupo, sem 'Turno' nem 'Desempate') e lista, por edição, os níveis
(alcance) com isento e quem 'pulou' qual fase. Saída: isentos.txt."""
import ast, csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
REV = sys.argv[1] if len(sys.argv) > 1 else "518a58421"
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
                except Exception as e: out[t.id] = None
    return out
res = open(f"revisao/RC6/BR33/isentos_{REV[:7]}.txt", "w", encoding="utf-8")
for uf in UFS:
    k = const(git(f"coleta/bra-{uf}-1/importar.py"))
    ORDEM, TA, FA = k.get("ORDEM") or {}, k.get("TURNO_ALCANCE") or {}, k.get("FORA_DO_ALCANCE") or set()
    eds = defaultdict(list)
    for p in csv.DictReader(io.StringIO(git(f"data/coleta/bra-{uf}-1/pacote/partidas.csv"))):
        eds[p["temporada"]].append(p)
    for t, ps in eds.items():
        of = {}
        for p in ps:
            f = p["fase"]
            if f in of: continue
            of[f] = 0 if f in FA else TA.get(f, ORDEM.get(f, 0))
        alc = defaultdict(int); sinal = defaultdict(set)
        for p in ps:
            o = of[p["fase"]]
            for c in (p["mandante"], p["visitante"]):
                alc[c] = max(alc[c], o)
                if o > 0 and "Turno" not in p["fase"] and "Desempate" not in p["fase"]:
                    sinal[c].add(p["fase"])
        nivel = defaultdict(list)
        for c in alc: nivel[alc[c]].append(c)
        for a, cs in sorted(nivel.items(), reverse=True):
            if len(cs) < 2: continue
            todas = set().union(*(sinal[c] for c in cs))
            pul = {}
            for c in cs:
                topo = max((of.get(f, 0) for f in sinal[c]), default=0)
                x = sorted(f for f in todas if f not in sinal[c] and of.get(f, 0) < topo)
                if x: pul[c] = x
            if pul:
                res.write(f"bra-{uf}-1 {t} alcance {a}: {len(cs)} clubes; pularam: " +
                          "; ".join(f"{c} ({', '.join(v)})" for c, v in pul.items()) + "\n")
res.close()
