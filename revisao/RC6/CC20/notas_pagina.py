"""RC6 / CC20: confere na página da RSSSF (data/coleta/<slug>/rsssf/) a nota dos 79 vit_m/vit_v "com a nota" (RC5-227/231).
Uso: python -I revisao/RC6/CC20/notas_pagina.py > revisao/RC6/CC20/notas_pagina_saida.txt"""
import csv, io, subprocess, sys, re, glob, os
sys.stdout.reconfigure(encoding="utf-8")
SL = [s + "-1" for s in "aia aru atg bah ber blz bon brb can cay crc cub cuw dma dom glp grn gua guf guy hai hon jam lca mex msr mtq nca pan pur skn slv smn sur sxm tca tri usa vgb vin vir".split()]
ok = ruim = 0
for s in SL:
    t = subprocess.run(["git", "show", f"origin/main:data/coleta/{s}/pacote/partidas.csv"], capture_output=True).stdout.decode("utf-8")
    for j in csv.DictReader(io.StringIO(t)):
        m = re.search(r'com a nota "(.*?)"\)', j["observacao"])
        if not m:
            continue
        nota = m.group(1)
        _, pag, lin = j["fonte_id"].split(":")
        arqs = glob.glob(f"data/coleta/{s}/rsssf/{pag}.htm*") + glob.glob(f"data/coleta/{s}/**/{pag}.htm*", recursive=True)
        if not arqs:
            print("sem página", s, pag); continue
        L = open(arqs[0], encoding="cp1252", errors="ignore").read().splitlines()
        n = int(lin)
        # a numeração do fonte_id não é a do arquivo em todas as páginas: procura na página inteira
        janela = L[max(0, n - 6): n + 4]
        if not any(nota in x for x in janela):
            janela = [x for x in L if nota in x and re.search(r"(bt|lt|beat|lost to|beats)", x)]
        achou = [x for x in janela if nota in x and re.search(r"\b(bt|lt|beat|lost to)\b", x)]
        achou2 = [x for x in janela if nota in x]
        if achou or achou2:
            ok += 1
        else:
            ruim += 1
            print(f"NÃO ACHEI {s} {j['temporada']} {j['mandante']} x {j['visitante']} {j['fonte_id']} nota={nota!r}")
            for x in janela: print("     |", x)
print("ok", ok, "não achei", ruim)
