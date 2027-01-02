"""Para cada troca de nome de autor (base -> novo), diz onde (temporada, clube) e se o nome novo já existia na base no mesmo
clube na mesma temporada ou numa seguida (D-313). Uso: grafias_check.py slug base novo"""
import csv, io, subprocess, sys, unicodedata, re
from collections import Counter, defaultdict
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
sys.stdout.reconfigure(encoding="utf-8")
slug, cb, cn = sys.argv[1:4]
def ler(c, a):
    t = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"], cwd=RAIZ, capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(t))) if t else []
def norm(s):
    s = unicodedata.normalize("NFKD", s); s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]", "", s.lower())
for arq in ("gols", "cartoes"):
    GB, GN = ler(cb, arq), ler(cn, arq)
    if not GB: continue
    P = {r["id"]: r for r in ler(cn, "partidas")}
    temps = sorted({r["temporada"] for r in P.values()})
    idx = {t: i for i, t in enumerate(temps)}
    def clube(r):
        p = P.get(r["partida_id"]); 
        if not p: return ("?", "?")
        c = r.get("clube") or ""
        return (p["temporada"], c)
    usoB = defaultdict(Counter)
    for r in GB:
        t, c = clube(r); usoB[r["jogador"]][(t, c)] += 1
    usoN = defaultdict(Counter)
    for r in GN:
        t, c = clube(r); usoN[r["jogador"]][(t, c)] += 1
    kb = Counter((r["partida_id"], r["minuto"], r["jogador"]) for r in GB)
    kn = Counter((r["partida_id"], r["minuto"], r["jogador"]) for r in GN)
    mb = defaultdict(list)
    for (pid, m, j) in (kb - kn): mb[(pid, m)].append(j)
    pares = Counter()
    for (pid, m, j) in (kn - kb):
        if mb.get((pid, m)):
            x = mb[(pid, m)].pop(0)
            pares[(x, j)] += 1
    print(f"## {arq}: {sum(pares.values())} trocas em {len(pares)} pares")
    for (x, y), n in sorted(pares.items()):
        onde = sorted(usoB[x])
        alvo = usoB.get(y, {})
        ok = []
        for (t, c) in onde:
            viz = [(tt, c) for tt in temps if abs(idx.get(tt, -99) - idx.get(t, 99)) <= 1]
            ok.append(any(alvo.get(v) for v in viz))
        tag = "mesma/seguida" if all(ok) else ("PARCIAL" if any(ok) else "SEM o nome novo na base ao lado")
        mesmo = norm(x) == norm(y)
        print(f"  {x!r} -> {y!r} ({n}) [{'só acento/pontuação' if mesmo else 'grafia diferente'}] {tag}; base x: {dict(usoB[x])}; base y: {dict(alvo)}")
