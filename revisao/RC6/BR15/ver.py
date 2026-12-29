"""RC6 BR15: imprime linhas de um csv do pacote num commit, filtrando por temporada (e texto). Só leitura.
Uso: python revisao/RC6/BR15/ver.py <rev> <slug> <arquivo.csv> <temporada|*> [texto]"""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
rev, slug, arq, temp = sys.argv[1:5]
txt = sys.argv[5] if len(sys.argv) > 5 else None
s = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}"], capture_output=True).stdout.decode("utf-8")
r = list(csv.DictReader(io.StringIO(s)))
for x in r:
    t = x.get("temporada") or x.get("partida_id", "")[:4]
    if temp != "*" and not t.startswith(temp):
        continue
    linha = " | ".join(f"{k}={v}" for k, v in x.items() if v not in ("", None))
    if txt and txt not in linha:
        continue
    print(linha)
