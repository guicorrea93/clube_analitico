# CL4-022: clubes brasileiros sem cidade nos pacotes bra-* que já existiam em 773deb0b (10/12) x hoje. Só leitura.
import sys, os, glob, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from pacotes import ler, BASE, RAIZ
r = subprocess.run(["git", "-C", RAIZ, "ls-tree", "-d", "--name-only", BASE, "data/coleta/"], capture_output=True, text=True)
SL = sorted(os.path.basename(p) for p in r.stdout.split() if os.path.basename(p).startswith("bra-"))
out = []
for nome, c in (("773deb0b", BASE), ("hoje", None)):
    d = {}
    for s in SL:
        for x in ler(s, "clubes", c):
            if x.get("pais", "BRA") == "BRA":
                d.setdefault(x["clube"], set()).add(x["cidade"])
    sem = sorted(k for k, v in d.items() if v == {""})
    out.append(f"{nome}: {len(SL)} pacotes, {len(d)} clubes BRA; sem cidade em todos: {len(sem)}")
    out.append("   " + ", ".join(sem))
open(os.path.join(os.path.dirname(__file__), "sem_cidade_saida.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(x for x in out if not x.startswith("   ")))
