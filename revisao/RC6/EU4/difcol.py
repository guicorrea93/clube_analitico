# RC6 / EU4: diferença coluna a coluna de um arquivo do pacote entre 773deb0b e o atual.
# Uso: python -I revisao/RC6/EU4/difcol.py slug arquivo chave1,chave2 [max]
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, io, subprocess, collections

slug, arq, ch = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 60
BASE = "773deb0b"
t = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}"], capture_output=True).stdout.decode("utf-8")
old = list(csv.DictReader(io.StringIO(t)))
with open(f"data/coleta/{slug}/pacote/{arq}", encoding="utf-8", newline="") as f:
    new = list(csv.DictReader(f))


def idx(rows):
    c = collections.Counter(); d = {}
    for r in rows:
        k = tuple(r.get(x, "") for x in ch); c[k] += 1; d[k + (c[k],)] = r
    return d


o, n = idx(old), idx(new)
print("colunas antes:", list(old[0].keys()) if old else []); print("colunas agora:", list(new[0].keys()) if new else [])
cnt = collections.Counter(); k_ = 0
for k in sorted(set(o) | set(n), key=str):
    a, b = o.get(k), n.get(k)
    if a is None or b is None:
        print("NOVA" if a is None else "SUMIU", k); continue
    for c in sorted(set(a) | set(b)):
        if (a.get(c) or "") != (b.get(c) or ""):
            cnt[c] += 1
            if k_ < mx:
                print(k, c, repr(a.get(c)), "->", repr(b.get(c))); k_ += 1
print("mudanças por coluna:", dict(cnt))
