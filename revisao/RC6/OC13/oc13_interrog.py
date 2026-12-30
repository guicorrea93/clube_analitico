# RC6/OC13 (30/12): os jogos da Oceania com "data aproximada" e com "data incerta" no pacote de origin/main (7eba611be nas
# 11; as outras no commit do site), conferidos contra a página: o cabeçalho de data acima da linha do jogo tem "?"?
# Também: todo intervalo com "?" na página tem a nota "data incerta"? Só leitura. python -I revisao/RC6/OC13/oc13_interrog.py
import csv, io, re, subprocess, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce
SL = "asa-1 asa-2 asa-copa cok-1 cok-copa fij-1 fij-2 fij-copa kir-1 ncl-1 ncl-2 ncl-copa nzl-1 nzl-2 nzl-copa png-1 sam-1 sam-2 sam-copa sol-1 sol-copa tah-1 tah-2 tah-copa tga-1 tga-2 tga-copa tuv-1 tuv-copa van-1 van-2".split()
MR = "Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec"
ARQ = {f.stem: f for f in Path("data/coleta").glob("*/rsssf/*.htm*")}
pags = {}
def pag(n):
    if n not in pags: pags[n] = rsssf_oce.texto(ARQ[n]) if n in ARQ else None
    return pags[n]
hdr = re.compile(r"\[[^\]]*\b(?:" + MR + r")[a-z]*\.?\s*\d[^\]]*\]|\[date\?\]|\[[^\]]*\bbetween\b[^\]]*\]", re.I)
def cab(ls, L):
    for k in range(min(L, len(ls) - 1), max(-1, L - 120), -1):
        x = ls[k]
        # linha só de data, ou "Round N [..]"
        m = re.match(r"^\s*(?:Round \d+\S*\s*|Matchday \d+\s*|.*?(?:Final|final)s?\s*)?(\[[^\]]*\])\s*$", x)
        if m and hdr.search(m[1]): return k + 1, m[1]
    return None, None
out = []; tot = Counter(); ruim = []
for s in SL:
    t = subprocess.run(["git","show",f"origin/main:data/coleta/{s}/pacote/partidas.csv"],capture_output=True).stdout.decode("utf-8-sig")
    for p in csv.DictReader(io.StringIO(t)):
        o = p["observacao"]
        if "data aproximada" not in o and "data incerta" not in o: continue
        tipo = "aprox" if "data aproximada" in o else "incerta"
        m = re.search(r"rsssf:([A-Za-z0-9_-]+):(\d+)", p["fonte_id"])
        k = h = None
        if m and pag(m[1]): k, h = cab(pag(m[1]), int(m[2]) - 1)
        tem = bool(h and "?" in h)
        tot[(s, tipo, tem)] += 1
        linha = f"{s} {tipo} {p['id']} data={p['data'] or '-'} {p['mandante']} x {p['visitante']} | página {m[0] if m else '?'} cab l.{k} {h!r} | obs: {o[:140]}"
        out.append(linha)
        if not tem: ruim.append(linha)
res = ["CONTAGEM (liga, tipo, cabeçalho com ?):"] + [f"  {k}: {v}" for k, v in sorted(tot.items())] + ["SEM '?' NO CABEÇALHO:"] + ruim + ["TODOS:"] + out
Path("revisao/RC6/OC13/oc13_interrog_saida.txt").write_text("\n".join(res), encoding="utf-8")
print("\n".join(res[:len(tot) + 2 + len(ruim)]))
