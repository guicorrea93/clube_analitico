"""RC6/T8: rebaixados (situacao=rebaixado) e linhas com "posição desconhecida" no classificacao_final.csv das 17 recargas,
cfdf9236^ x cfdf9236; e se cada rebaixado de cfdf9236 está em e.rb do painel a52259da (=site). Só leitura."""
import csv, io, json, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
L = "can-1 crc-1 cuw-1 dom-1 gua-1 guy-1 hai-1 hon-1 jam-1 mex-1 pan-1 pur-1 slv-1 sur-1 tri-1 usa-1 nca-1".split()
def cf(rev, s):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{s}/pacote/classificacao_final.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if not r.returncode else []
def P(s):
    t = subprocess.run(["git", "show", f"a52259da:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
tot = 0
for s in L:
    a = {(r["temporada"], r["clube"]) for r in cf("cfdf9236^", s) if r.get("situacao") == "rebaixado"}
    b = {(r["temporada"], r["clube"]) for r in cf("cfdf9236", s) if r.get("situacao") == "rebaixado"}
    D = P(s); rb = {(e["id"], c) for e in D["EDS"] for c in e.get("rb", [])}
    # o painel usa o nome de exibição; compara por temporada e quantidade
    from collections import Counter
    cb = Counter(t for t, _ in b); cp = Counter(t for t, _ in rb)
    novos = sorted(b - a); sairam = sorted(a - b); tot += len(novos)
    print(f"{s}: rebaixados {len(a)} -> {len(b)} (novos {len(novos)}, saíram {len(sairam)}); painel rb {len(rb)}; por temporada iguais: {cb == cp}")
    if novos: print("   novos:", novos[:12], "..." if len(novos) > 12 else "")
    if sairam: print("   saíram:", sairam[:12])
    if cb != cp: print("   DIF", {t: (cb[t], cp[t]) for t in set(cb) | set(cp) if cb[t] != cp[t]})
print("novos no total:", tot)
