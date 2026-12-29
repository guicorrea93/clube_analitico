"""SA9: campeão, vice e 3º do site (data/cache/revisao/RC6/SA9/site_<slug>.js) x pacote do commit (<dir>/novo/<slug>).
Uso: python -I revisao/RC6/SA9/site_x_pacote.py <dir_scratch_SA9>"""
import json, csv, sys, re
sys.stdout.reconfigure(encoding="utf-8")
D = sys.argv[1]
for slug in ("ven-1", "ven-copa"):
    t = open(f"data/cache/revisao/RC6/SA9/site_{slug}.js", encoding="utf-8").read()
    js = json.loads(t[t.index("{"):t.rindex("}") + 1])
    site = {}
    for e in js["ED"]:
        site.setdefault(str(e.get("t") or e["ano"]), e)
    ed = {r["temporada"]: r for r in csv.DictReader(open(f"{D}/novo/{slug}/edicoes.csv", encoding="utf-8"))}
    cl = {}
    for r in csv.DictReader(open(f"{D}/novo/{slug}/classificacao_final.csv", encoding="utf-8")):
        if r["posicao"] == "3": cl[r["temporada"]] = r["clube"]
    nd = 0
    for t_, r in ed.items():
        k = t_ if t_ in site else (t_.split("/")[0] if t_.split("/")[0] in site else None)
        if k is None:
            print(slug, t_, "NÃO ESTÁ NO SITE"); continue
        s = site[k]
        for a, b, nome in ((s.get("campeao") or "", r["campeao"], "campeão"), (s.get("vice") or "", r["vice"], "vice"), (s.get("terceiro") or "", cl.get(t_, ""), "3º")):
            if a != b and not (nome == "3º" and not a):
                nd += 1; print(f"{slug} {t_} {nome}: site {a!r} x pacote {b!r}")
    print(slug, "edições pacote", len(ed), "site", len(site), "diferenças", nd)
