"""RC6 / CC20: os 455 "data incerta (a página: dd/mm?)": a página tem mesmo "<Mês> <dia>?" (ou "<dia> <Mês>?")?
Uso: python -I revisao/RC6/CC20/d246_pagina.py > revisao/RC6/CC20/d246_pagina_saida.txt"""
import csv, io, subprocess, sys, re, glob
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
SL = [s + "-1" for s in "aia aru atg bah ber blz bon brb can cay crc cub cuw dma dom glp grn gua guf guy hai hon jam lca mex msr mtq nca pan pur skn slv smn sur sxm tca tri usa vgb vin vir".split()]
MES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
ok = Counter(); ruim = Counter(); cache = {}
for s in SL:
    t = subprocess.run(["git", "show", f"origin/main:data/coleta/{s}/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8")
    for j in csv.DictReader(io.StringIO(t)):
        m = re.search(r"data incerta \(a página: (\d\d)/(\d\d)\?\)", j["observacao"])
        if not m:
            continue
        d, mm = int(m.group(1)), int(m.group(2))
        pag = j["fonte_id"].split(":")[1]
        if (s, pag) not in cache:
            a = glob.glob(f"data/coleta/{s}/**/{pag}.htm*", recursive=True)
            cache[(s, pag)] = open(a[0], encoding="cp1252", errors="ignore").read() if a else ""
        txt = cache[(s, pag)]
        mes = MES[mm - 1]
        pads = [rf"{mes}[a-z]*\.? *0?{d}\s*\?", rf"\b0?{d} *{mes}[a-z]*\.?\s*\?", rf"{mes}[a-z]*\.? *0?{d}[^\]\n]*\?", rf"\b0?{d}[/.-]0?{mm}\s*\?"]
        if any(re.search(p, txt, re.I) for p in pads):
            ok[s] += 1
        else:
            ruim[s] += 1
            print(f"NÃO ACHEI {s} {j['temporada']} {j['data']} {j['mandante']} x {j['visitante']} {j['fonte_id']} | {j['observacao'][:120]}")
print("ok", sum(ok.values()), "não achei", sum(ruim.values()), dict(ruim))
