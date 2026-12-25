"""RC6/CC12: mostra linhas do pacote atual (ou de um commit). Uso:
python -I revisao/RC6/CC12/ver.py <slug> <arquivo> <temporada|*> [filtro_regex] [--ref COMMIT]"""
import csv, io, os, re, subprocess, sys
a = sys.argv[1:]
ref = None
if "--ref" in a:
    i = a.index("--ref"); ref = a[i + 1]; del a[i:i + 2]
slug, arq, temp = a[:3]
filtro = re.compile(a[3], re.I) if len(a) > 3 else None
if ref:
    txt = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True).stdout.decode("utf-8")
else:
    txt = open(os.path.join("data", "coleta", slug, "pacote", arq + ".csv"), encoding="utf-8").read()
rows = list(csv.DictReader(io.StringIO(txt)))
for r in rows:
    t = r.get("temporada") or r.get("partida_id", "")
    if temp != "*" and t != temp and not t.startswith(temp.replace("/", "-") + "-"):
        continue
    s = " | ".join(f"{k}={v}" for k, v in r.items() if v)
    if filtro and not filtro.search(s):
        continue
    print(s)
