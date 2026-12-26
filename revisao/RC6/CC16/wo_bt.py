"""RC6 / CC16: 'wo' que sobraram nas 41 ligas da CONCACAF cuja linha da página é 'bt'/'lt' sem marca de W.O.
(w/o, dns, awd, award, forfeit, walk) na página nem na nota. Uso: python -I revisao/RC6/CC16/wo_bt.py (da raiz)."""
import csv, os, re
src = open("revisao/RC6/CC16/vit_wo.py", encoding="utf-8").read().split("tot = Counter()")[0]
exec(src)
for s in sorted(os.listdir("coleta")):
    p = f"data/coleta/{s}/pacote/partidas.csv"
    lr = f"coleta/{s}/ler_rsssf.py"
    if not (os.path.exists(lr) and os.path.exists(p) and os.path.isdir(f"data/coleta/{s}/rsssf")):
        continue
    if "comum-concacaf" not in open(lr, encoding="utf-8").read():
        continue
    for r in csv.DictReader(open(p, encoding="utf-8")):
        if r["resultado_especial"] != "wo":
            continue
        lp = linha_pagina(s, r["fonte_id"]) or ""
        nota = re.sub(r"^W\.O\.: vitória d.+? \(a tabela conta a vitória sem gols\);?\s*", "", r["observacao"])
        if BT.search(lp) and not WO.search(lp) and not WO.search(nota):
            print(s, r["temporada"], r["data"] or "-", r["mandante"], "x", r["visitante"], r["fonte_id"], repr(lp[:90]), "| obs:", r["observacao"][:110])
