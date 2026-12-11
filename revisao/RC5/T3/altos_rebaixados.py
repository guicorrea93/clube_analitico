"""RC5/T3: ids altos de rebaixamento: o site só mostra 'rebaixado' na faixa vermelha da Corrida (EDS.cor.faixas) e,
nas competições com divisão de baixo no painel, em Participantes. Confere, por edição citada, a faixa da Corrida
(posições) x as posições com situacao 'rebaixado' no pacote. Uso: python -I revisao/RC5/T3/altos_rebaixados.py"""
import csv, json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
alvos = json.load(open("revisao/RC5/T3/altos_alvos.json", encoding="utf-8"))
IDS = "CO-007 CH-010 BRAGO1-002 BRACE1-002 BRAPE1-003 TUR1-002 GRE1-003 CYP1-004 NOR1-002 SUI1-001 AUT1-001 AUT1-002 SCO1-004 BEL1-001 HON1-003 EGY1-002 EGY1-003 A2-009".split()
for aid in IDS:
    v = alvos[aid]; slug = v["slug"]
    t = open(f"painel/dados/{slug}.js", encoding="utf-8").read(); d = json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
    eds = {e["id"]: e for e in d["EDS"]}
    cf = defaultdict(list)
    for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/classificacao_final.csv", encoding="utf-8")): cf[r["temporada"]].append(r)
    res = []
    for e in v["eds"]:
        reb = sorted(int(r["posicao"]) for r in cf[e] if r["situacao"] == "rebaixado")
        cor = eds[e].get("cor")
        if not cor: res.append(f"{e}: sem Corrida (pacote rebaixados {reb or '-'})"); continue
        fx = [f for f in cor.get("faixas", []) if f[2] == "rebaixamento"]
        pos = sorted(p for a, b, _ in fx for p in range(a, b + 1))
        res.append(f"{e}: faixa {pos or '-'} x pacote {reb or '-'} {'OK' if pos == reb else 'DIFERENTE'}")
    print(aid, slug, "|", " ; ".join(res))
