# RC6 / OC8: jogos cuja data mudou entre a66277554 e o pacote atual, nas 13 competições; formato do fonte_id. Só leitura.
import csv, io, subprocess, re
from collections import Counter
L13 = ["nzl-1","nzl-2","nzl-copa","tga-1","fij-1","fij-2","cok-1","tah-1","tah-2","tah-copa","ncl-1","ncl-2","van-2"]
def ler(slug, rev=None):
    c = f"data/coleta/{slug}/pacote/partidas.csv"
    t = subprocess.run(["git","show",f"{rev}:{c}"],capture_output=True).stdout.decode("utf-8-sig") if rev else open(c,encoding="utf-8-sig").read()
    return list(csv.DictReader(io.StringIO(t)))
for s in L13:
    a = {(p["temporada"], p["fonte_id"] or p["id"]): p for p in ler(s, "a66277554")}
    b = {(p["temporada"], p["fonte_id"] or p["id"]): p for p in ler(s)}
    perdeu = [k for k in a if k in b and a[k]["data"] and not b[k]["data"]]
    ganhou = [k for k in a if k in b and not a[k]["data"] and b[k]["data"]]
    trocou = [k for k in a if k in b and a[k]["data"] and b[k]["data"] and a[k]["data"] != b[k]["data"]]
    ent = [k for k in b if "data entre" in b[k]["observacao"]]
    entdata = [k for k in ent if b[k]["data"]]
    aprox = [k for k in b if "data aproximada" in b[k]["observacao"]]
    fmt = Counter(re.sub(r":[^|]*", "", b[k]["fonte_id"]) for k in perdeu)
    print(f"{s}: perdeu {len(perdeu)}, ganhou {len(ganhou)}, trocou {len(trocou)}; 'data entre' {len(ent)} (com data {len(entdata)}); 'data aproximada' {len(aprox)}; fonte_id {dict(fmt)}")
    perdeu_sem_nota = [k for k in perdeu if "data entre" not in b[k]["observacao"]]
    for k in perdeu_sem_nota[:8]: print("   perdeu sem 'data entre':", k, b[k]["mandante"], b[k]["visitante"], repr(b[k]["observacao"][:120]))
    print("   n perdeu sem nota:", len(perdeu_sem_nota))
    for k in ganhou[:5]+trocou[:8]: print("   ganhou/trocou:", k, a[k]["data"], "->", b[k]["data"], b[k]["mandante"], b[k]["visitante"], repr(b[k]["observacao"][:120]))
    for k in entdata[:5]: print("   'data entre' COM data:", k, b[k]["data"], b[k]["mandante"], b[k]["visitante"], repr(b[k]["observacao"][:120]))
    for k in aprox[:5]: print("   aproximada:", k, b[k]["data"], repr(b[k]["observacao"][:120]))
