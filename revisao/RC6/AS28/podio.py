# -*- coding: utf-8 -*-
"""RC6/AS28 (cópia do AS20): pódio (campeão, vice, 3º) e rebaixados por edição, base x alvo, pelo git show.
Uso: python revisao/RC6/AS28/podio.py <slug> <base> <alvo>  (só leitura)"""
import csv, io, subprocess, sys
from collections import defaultdict

slug, base, alvo = sys.argv[1:4]


def ler(commit, arq):
    r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    if r.returncode:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def info(commit):
    ed = {e["temporada"]: e for e in ler(commit, "edicoes")}
    cl = defaultdict(list)
    for r in ler(commit, "classificacao_final"):
        cl[r["temporada"]].append(r)
    out = {}
    for t in set(ed) | set(cl):
        rows = cl.get(t, [])
        pos = {}
        for r in rows:
            pos.setdefault(r["posicao"], []).append(r["clube"])
        terc = pos.get("3", [])
        reb = sorted(r["clube"] for r in rows if "rebaix" in r["situacao"])
        e = ed.get(t, {})
        out[t] = dict(campeao=e.get("campeao", ""), vice=e.get("vice", ""), terceiro=";".join(terc), rebaixados=reb,
                      obs_reb={r["clube"]: r["observacao"] for r in rows if "rebaix" in r["situacao"]},
                      ordem=[(r["posicao"], r["clube"]) for r in rows])
    return out


B, A = info(base), info(alvo)
print(f"### {slug}: {base} -> {alvo}")
for t in sorted(set(B) | set(A)):
    x, y = B.get(t), A.get(t)
    if not x or not y:
        print("  edição só num lado:", t); continue
    for c in ["campeao", "vice", "terceiro"]:
        if x[c] != y[c]:
            print(f"  {t} {c}: {x[c]!r} -> {y[c]!r}")
    if x["rebaixados"] != y["rebaixados"]:
        print(f"  {t} rebaixados: -{sorted(set(x['rebaixados']) - set(y['rebaixados']))} +{sorted(set(y['rebaixados']) - set(x['rebaixados']))}")
        for c in sorted(set(y["rebaixados"]) - set(x["rebaixados"])):
            print(f"      + {c}: {y['obs_reb'][c][:200]}")
    if x["ordem"] != y["ordem"]:
        mud = [(p, c) for (p, c) in y["ordem"] if (p, c) not in x["ordem"]]
        print(f"  {t} ordem mudou em {len(mud)} linhas: {mud[:12]}")
