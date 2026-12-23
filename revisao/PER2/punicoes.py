"""Revisão PER2/PER3: linhas das tabelas publicadas com pontos != pv*V+E (punição ou bônus) nas edições de classificação
'calculada', e o ajuste_pontos que a classificação final do pacote tem. Uso (na raiz): python -I revisao/PER2/punicoes.py"""
import csv, sys
sys.stdout.reconfigure(encoding="utf-8")
for s in ("per-2", "per-3"):
    cf, fonte = {}, {}
    for r in csv.DictReader(open(f"data/coleta/{s}/pacote/classificacao_final.csv", encoding="utf-8")):
        cf[(r["temporada"], r["clube"])] = r; fonte[r["temporada"]] = r["fonte"]
    ed = {r["temporada"]: r for r in csv.DictReader(open(f"data/coleta/{s}/pacote/edicoes.csv", encoding="utf-8"))}
    print("=====", s)
    for r in csv.DictReader(open(f"data/coleta/{s}/pacote/tabelas_publicadas.csv", encoding="utf-8")):
        t = r["temporada"]
        if not fonte.get(t, "").startswith("calculada"): continue
        pv = int(ed[t]["pontos_vitoria"])
        try: V, E, P = int(r["vitorias"]), int(r["empates"]), int(r["pontos"])
        except ValueError: continue
        d = P - (pv * V + E)
        if d:
            c = cf.get((t, r["clube"]))
            print(f"  {t} {r['fase']}/{r['grupo']}: {r['clube']} tabela {P} pts (= {pv}x{V}+{E} {d:+d}) | classificação ajuste {c['ajuste_pontos'] if c else '-'} pos {c['posicao'] if c else '-'}")
