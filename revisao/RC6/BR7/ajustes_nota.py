"""BR7: para cada ajuste_pontos do pacote, as linhas da página da RSSSF que falam de pontos (nota que explica o ajuste)."""
import csv, re, sys, os
sys.stdout.reconfigure(encoding="utf-8")
PAG = {"df": "df{}.htm", "ms": "ms{}.htm", "rr": "rr{}.htm", "ro": "ro{}.htm"}
KW = re.compile(r"(?i)bonus|bônus|b[oô]nus|point|ponto|deduct|descont|perd|punid|puni[çc]|deducted|lost \d|forfeit|extra", re.I)
for uf in PAG:
    slug = f"bra-{uf}-1"
    for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/classificacao_final.csv", encoding="utf-8")):
        if r["ajuste_pontos"] in ("", "0"):
            continue
        p = f"data/coleta/{slug}/rsssfbrasil/" + PAG[uf].format(r["temporada"])
        notas = []
        if os.path.exists(p):
            t = re.sub(r"<[^>]+>", "", open(p, "rb").read().decode("utf-8", "replace"))
            nome = r["clube"].split("-")[0].split(" (")[0][:6]
            for l in t.splitlines():
                if KW.search(l) and not l.lower().startswith(("prepared", "author", "last updated")):
                    notas.append(l.strip()[:160])
        print(f"{slug} {r['temporada']} {r['clube']} ajuste {r['ajuste_pontos']} pts {r['pontos']} | notas da página: {notas[:6]}")
