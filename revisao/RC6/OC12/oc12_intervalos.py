# RC6/OC12: em todas as ligas da Oceania, linhas de data da RSSSF com "or", "between", "to", "Played" (RC5-385/386) e o que o
# pacote 7d95b2cfd tem no 1º jogo logo abaixo (data e nota). Só leitura. python -I revisao/RC6/OC12/oc12_intervalos.py
import csv, io, re, subprocess, sys, glob, os
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce
PAT = re.compile(r"\[[^\]]*\b([A-Z][a-z]{2})\s*\d{1,2}\s*(or|to)\s*(([A-Z][a-z]{2})\s*)?\d{1,2}[^\]]*\]|between [A-Z][a-z]{2} \d+ and|Played [A-Z][a-z]+ \d+ to", re.I)
L = []
for d in sorted(glob.glob("data/coleta/*/rsssf")):
    slug = d.split(os.sep)[-2] if os.sep in d else d.split("/")[-2]
    r = subprocess.run(["git", "show", f"7d95b2cfd:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True)
    if r.returncode: continue
    ps = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
    if not any(p["id"] for p in ps): continue
    por = {}
    for p in ps:
        for f in p["fonte_id"].split("|"):
            m = re.match(r"rsssf:([^:]+):(\d+)$", f)
            if m: por[(m[1], int(m[2]))] = p
    for pag in sorted(glob.glob(f"{d}/*.html")):
        stem = Path(pag).stem
        ls = rsssf_oce.texto(Path(pag))
        for i, l in enumerate(ls):
            if not PAT.search(l) or len(l) > 120: continue
            # 1º jogo do pacote nas 12 linhas de baixo (a numeração do fonte_id pode ser i+1 ou i+2)
            achou = None
            for k in range(i + 1, min(i + 14, len(ls) + 1)):
                if (stem, k + 1) in por: achou = por[(stem, k + 1)]; break
                if (stem, k) in por and k > i + 1: achou = por[(stem, k)]; break
            if not achou: continue
            ok = "data entre" in achou["observacao"] or ("dia d" in achou["observacao"])
            L.append(f"{'OK ' if ok else '?? '}{slug} {stem}:{i+1} '{l.strip()[:60]}' -> {achou['id']} data={achou['data']!r} obs={achou['observacao'][:110]!r}")
open("revisao/RC6/OC12/oc12_intervalos_saida.txt", "w", encoding="utf-8").write("\n".join(L))
print(len(L), "linhas;", sum(1 for x in L if x.startswith("??")), "sem a nota")
print("\n".join(x for x in L if x.startswith("??")))
