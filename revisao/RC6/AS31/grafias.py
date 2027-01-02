"""AS31: grafias do mesmo autor no mesmo clube e temporada que sobraram no pacote (só leitura, git show).
Uso: python revisao/RC6/AS31/grafias.py <slug> <commit_base> <commit_novo>
Conta, na base e no novo: (1) pares que só diferem por acento, caixa, apóstrofo, hífen, ponto, espaço ou '*';
(2) pares a uma letra de distância (nomes de 5+ letras)."""
import csv, io, subprocess, sys, unicodedata, re
from collections import Counter, defaultdict
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
def ler(c, s, a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{s}/pacote/{a}.csv"], cwd=RAIZ, capture_output=True)
    if r.returncode: return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
def chave(n):
    n = unicodedata.normalize("NFKD", n)
    n = "".join(ch for ch in n if not unicodedata.combining(ch)).lower()
    return re.sub(r"[\s'’´`\-\.\*]", "", n)
def dist1(a, b):
    if abs(len(a) - len(b)) > 1 or a == b: return False
    if len(a) == len(b): return sum(x != y for x, y in zip(a, b)) == 1
    if len(a) > len(b): a, b = b, a
    for i in range(len(b)):
        if b[:i] + b[i+1:] == a: return True
    return False
def analisa(c, s):
    P = {p["id"]: p["temporada"] for p in ler(c, s, "partidas")}
    cont = defaultdict(Counter)
    for g in ler(c, s, "gols"):
        if g.get("tipo") == "contra": continue
        cont[(P.get(g["partida_id"], "?"), g["clube"])][g["jogador"]] += 1
    tip, d1 = [], []
    for (t, cl), cc in cont.items():
        grp = defaultdict(list)
        for n in cc: grp[chave(n)].append(n)
        for k, ns in grp.items():
            if len(ns) > 1: tip.append((t, cl, [(n, cc[n]) for n in ns]))
        ks = sorted(grp)
        for i in range(len(ks)):
            for j in range(i+1, len(ks)):
                if len(ks[i]) >= 5 and dist1(ks[i], ks[j]):
                    d1.append((t, cl, [(n, cc[n]) for n in grp[ks[i]] + grp[ks[j]]]))
    return sorted(tip), sorted(d1)
s, cb, cn = sys.argv[1:4]
for nome, c in (("base", cb), ("novo", cn)):
    tip, d1 = analisa(c, s)
    print(f"{s} {nome} {c}: tipográficas {len(tip)}, a uma letra {len(d1)}")
    if nome == "novo":
        for x in tip[:40]: print("   tip", x)
        for x in d1[:40]: print("   d1 ", x)
