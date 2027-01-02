"""AS32 (02/01/2027): grafias de autores que mudaram entre dois commits (D-313), com o clube e a temporada de cada gol.
Uso: python revisao/RC6/AS32/grafias.py <slug> <base> <novo>  (só leitura, git show)"""
import csv, io, subprocess, sys, difflib
from collections import Counter, defaultdict
slug, cb, cn = sys.argv[1:4]
R = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
def ler(c, a):
    t = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True, cwd=R).stdout.decode()
    return list(csv.DictReader(io.StringIO(t)))
def chave(r):
    return (r["partida_id"], r.get("minuto", ""), r.get("clube", ""), r.get("tipo", ""))
gb, gn = ler(cb, "gols"), ler(cn, "gols")
temp = {p["id"]: p["temporada"] for p in ler(cn, "partidas")}
# nomes por (clube, temporada) na base
nomes_base = defaultdict(set)
for r in gb:
    nomes_base[r["jogador"]].add((r.get("clube", ""), temp.get(r["partida_id"], "?")))
cb_ = Counter(tuple(sorted(r.items())) for r in gb)
cn_ = Counter(tuple(sorted(r.items())) for r in gn)
so_b = [dict(x) for x in (cb_ - cn_).elements()]
so_n = [dict(x) for x in (cn_ - cb_).elements()]
pb = defaultdict(list)
for r in so_b:
    pb[chave(r)].append(r)
pares = Counter()
sem_par = []
for r in so_n:
    k = chave(r)
    if pb.get(k):
        o = pb[k].pop(0)
        pares[(o["jogador"], r["jogador"], r.get("clube", ""), temp.get(r["partida_id"], "?"))] += 1
    else:
        sem_par.append(r)
print(f"### {slug}: {len(so_b)} linhas só na base, {len(so_n)} só no novo; {sum(pares.values())} trocas de nome")
for (a, b, c, t), n in sorted(pares.items(), key=lambda x: (x[0][3], x[0][0])):
    s = difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio()
    ja = "ja existia no clube/temp" if (c, t) in nomes_base.get(b, set()) else \
        ("ja existia no clube (outra temp): " + ",".join(sorted(tt for cc, tt in nomes_base.get(b, set()) if cc == c))) \
        if any(cc == c for cc, tt in nomes_base.get(b, set())) else "NOME NOVO"
    flag = "  <<< DIFERENTE" if s < 0.75 else ""
    print(f"  {t} | {c} | {a!r} -> {b!r} ({n}) sim={s:.2f} | {ja}{flag}")
for r in sem_par[:20]:
    print("  sem par (novo):", r)
for k, v in pb.items():
    for r in v[:3]:
        print("  sem par (base):", r)
