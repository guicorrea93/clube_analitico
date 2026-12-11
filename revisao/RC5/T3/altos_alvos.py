"""RC5/T3: para cada id alto (SCRATCH/RC5/altos_T3.csv), acha as edições citadas (edicao + RECONF) que existem no
pacote e no painel, e grava a lista de telas a abrir no site (historia/podio por competição; resumo e classificação por edição).
Uso: python -I revisao/RC5/T3/altos_alvos.py"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
SCR = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5"
altos = list(csv.DictReader(open(SCR + r"\altos_T3.csv", encoding="utf-8")))
def dados(slug):
    t = open(f"painel/dados/{slug}.js", encoding="utf-8").read()
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
cache = {}
alvos = {}
telas = []
for a in altos:
    slugs = [s.strip() for s in re.split(r"[;,]", a["competicao"]) if s.strip()]
    rec = a["o_que_a_fonte_diz"].split("RECONF 10/12:")[-1] if "RECONF 10/12:" in a["o_que_a_fonte_diz"] else ""
    texto = a["edicao"] + " | " + rec
    for slug in slugs:
        if slug not in cache: cache[slug] = dados(slug)
        ids = [e["id"] for e in cache[slug]["EDS"]]
        achou = []
        for i in sorted(ids, key=len, reverse=True):
            pat = r"(?<![\w/])" + re.escape(i) + r"(?![\w/])"
            if re.search(pat, texto) and not any(i in x for x in achou):
                achou.append(i)
        # rótulos curtos "2009" que no painel são "2009 Apertura": deixa de fora; ordem cronológica
        achou = [i for i in ids if i in achou]
        alvos[a["id"]] = {"slug": slug, "eds": achou}
        tl = [f"{slug}#historia/podio"] + [f"{slug}#campeonato/{s}/{e}" for e in achou[:8] for s in ("resumo", "classificacao")]
        for t in tl:
            if t not in telas: telas.append(t)
json.dump(alvos, open("revisao/RC5/T3/altos_alvos.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
open(SCR + r"\T3\telas_altos.txt", "w", encoding="utf-8").write("\n".join(telas) + "\n")
print(len(telas), "telas")
for k, v in alvos.items():
    if not v["eds"]: print("SEM EDIÇÃO:", k, v["slug"])
