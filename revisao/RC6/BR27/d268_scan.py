"""BR27: varredura independente da D-268 e da D-292 no 8e11eb4a8, nas 27 ligas.
Para cada edição e cada nível (clubes com a mesma fase alcançada, pelo ORDEM/TURNO_ALCANCE/FORA_DO_ALCANCE do importar.py
de cada liga), as "casas" de cada clube: (fase, 'G' se teve grupo com nome, '' se não). Quando os clubes do nível não
jogaram as mesmas casas (alguém isento de uma casa), compara a ordem do pacote com:
  (a) D-268: pontos da última casa de liga que todos jogaram (os turnos da mesma ordem somam);
  (b) D-292: pontos de todas as casas que todos jogaram (só quando a(s) comum(ns) são só mata-mata).
Só posições >= 3, fonte calculada. Saída: d268_scan.txt (pares invertidos)."""
import ast, csv, io, re, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
REV = sys.argv[1] if len(sys.argv) > 1 else "8e11eb4a8"
def git(c):
    r = subprocess.run(["git", "show", f"{REV}:{c}"], capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else ""
def tab(c): return list(csv.DictReader(io.StringIO(git(c))))
def literal(src, nome):
    m = re.search(rf"^{nome}\s*(?::[^=]*)?=\s*", src, re.M)
    if not m: return {}
    i = m.end(); depth = 0; j = i
    for j in range(i, len(src)):
        ch = src[j]
        if ch in "{[(": depth += 1
        elif ch in "}])":
            depth -= 1
            if depth == 0: break
    txt = re.sub(r"#[^\n]*", "", src[i:j + 1])
    return ast.literal_eval(txt)
out = open(f"revisao/RC6/BR27/d268_scan{'' if REV == '8e11eb4a8' else '_' + REV}.txt", "w", encoding="utf-8")
tot = 0
for uf in UFS:
    s = f"bra-{uf}-1"
    src = git(f"coleta/{s}/importar.py")
    ORDEM, TURNO, FORA = literal(src, "ORDEM"), literal(src, "TURNO_ALCANCE"), literal(src, "FORA_DO_ALCANCE")
    pv = {e["temporada"]: int(e["pontos_vitoria"] or 2) for e in tab(f"data/coleta/{s}/pacote/edicoes.csv")}
    parts = defaultdict(list)
    for p in tab(f"data/coleta/{s}/pacote/partidas.csv"): parts[p["temporada"]].append(p)
    cls = defaultdict(list)
    for l in tab(f"data/coleta/{s}/pacote/classificacao_final.csv"): cls[l["temporada"]].append(l)
    for t, ps in parts.items():
        cl = sorted(cls.get(t, []), key=lambda l: int(l["posicao"]))
        if not cl or not cl[0]["fonte"].startswith("calculada"): continue
        def of(f):
            if f in FORA: return 0
            if f in TURNO: return TURNO[f]
            return ORDEM.get(f, 0)
        alc = defaultdict(float); casas = defaultdict(set); riv = defaultdict(set)
        for p in ps:
            for c in (p["mandante"], p["visitante"]):
                alc[c] = max(alc[c], of(p["fase"]))
            k = (p["fase"], "G" if p["grupo"] else "")
            riv[(k, p["mandante"])].add(p["visitante"]); riv[(k, p["visitante"])].add(p["mandante"])
            if p["fase"] not in FORA:
                casas[p["mandante"]].add(k); casas[p["visitante"]].add(k)
        liga = {k for (k, _), r in riv.items() if len(r) >= 2}
        def pts(c, ks):
            v = e = 0
            for p in ps:
                if (p["fase"], "G" if p["grupo"] else "") not in ks or c not in (p["mandante"], p["visitante"]): continue
                if p["gols_mandante"] == "" or p["gols_visitante"] == "":
                    o = p["observacao"]
                    if "vitória do" in o or "vitória de" in o:
                        nm = o.split("vitória d")[1][2:].split(" (")[0].split(";")[0].strip()
                        v += nm and (nm in c or c in nm)
                    continue
                a, b = int(p["gols_mandante"]), int(p["gols_visitante"])
                if p["visitante"] == c: a, b = b, a
                v += a > b; e += a == b
            return pv.get(t, 2) * v + e
        pos = {l["clube"]: i for i, l in enumerate(cl)}
        nivel = defaultdict(list)
        for c in pos:
            if pos[c] >= 2: nivel[alc[c]].append(c)
        for a, cs in nivel.items():
            if len(cs) < 2: continue
            com = set.intersection(*(casas[c] for c in cs))
            if all(casas[c] == com for c in cs): continue   # ninguém isento
            if not com: continue
            topo = max(of(k[0]) for k in com)
            com_liga = {k for k in com if k in liga}
            if com_liga:
                tl = max(of(k[0]) for k in com_liga)
                ref = {k for k in com_liga if of(k[0]) == tl}
                regra = f"D-268 casas {sorted(ref)}"
            else:
                ref = com
                regra = f"D-292 casas {sorted(ref)}"
            cs.sort(key=lambda c: pos[c])
            for x, y in zip(cs, cs[1:]):
                px, py = pts(x, ref), pts(y, ref)
                if py > px:
                    tot += 1
                    out.write(f"{s} {t} nível {a}: {pos[x]+1}º {x} ({px}) antes de {pos[y]+1}º {y} ({py}) | {regra} | "
                              f"casas {x}: {sorted(casas[x] - com)} ; {y}: {sorted(casas[y] - com)}\n")
out.write(f"TOTAL pares invertidos: {tot}\n")
out.close()
print(tot)
