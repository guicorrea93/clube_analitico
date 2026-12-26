"""BR9 (CL4-022): clubes BRA sem cidade nos 19 pacotes bra-* que existiam em 773deb0b (10/12): cbd8bd23 x hoje. Só leitura."""
import csv, io, subprocess
r = subprocess.run(["git", "ls-tree", "-d", "--name-only", "773deb0b", "data/coleta/"], capture_output=True, text=True)
SL = sorted(p.split("/")[-1] for p in r.stdout.split() if p.split("/")[-1].startswith("bra-"))
out = []
for nome in ("cbd8bd23", "hoje"):
    d = {}
    for s in SL:
        if nome == "hoje":
            try:
                txt = open(f"data/coleta/{s}/pacote/clubes.csv", encoding="utf-8").read()
            except FileNotFoundError:
                txt = ""
        else:
            txt = subprocess.run(["git", "show", f"{nome}:data/coleta/{s}/pacote/clubes.csv"], capture_output=True).stdout.decode()
        for x in csv.DictReader(io.StringIO(txt)):
            if x.get("pais", "BRA") == "BRA":
                d.setdefault(x["clube"], set()).add(x["cidade"])
    sem = sorted(k for k, v in d.items() if v == {""})
    out.append(f"{nome}: {len(SL)} pacotes, {len(d)} clubes BRA; sem cidade em todos: {len(sem)}")
    out.append("   " + ", ".join(sem))
open("revisao/RC6/BR9/sem_cidade_saida.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(o for o in out if not o.startswith("   ")))
