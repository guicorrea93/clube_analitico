"""AS32 (02/01/2027): mostra linhas de um arquivo do pacote num commit (só leitura).
Uso: python revisao/RC6/AS32/ver.py <slug> <commit> <arquivo> <campo=valor|campo~texto> ... [--cols a,b,c]"""
import csv, io, subprocess, sys
slug, commit, arq = sys.argv[1:4]
filtros = []
cols = None
for a in sys.argv[4:]:
    if a.startswith("--cols="):
        cols = a[7:].split(","); continue
    if "~" in a:
        k, v = a.split("~", 1); filtros.append((k, v, "~"))
    else:
        k, v = a.split("=", 1); filtros.append((k, v, "="))
txt = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True,
                     cwd=r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico").stdout.decode("utf-8")
for r in csv.DictReader(io.StringIO(txt)):
    ok = all((r.get(k, "") == v) if op == "=" else (v in r.get(k, "")) for k, v, op in filtros)
    if ok:
        print({c: r[c] for c in (cols or r.keys())})
