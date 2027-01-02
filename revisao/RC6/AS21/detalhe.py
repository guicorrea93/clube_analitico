# -*- coding: utf-8 -*-
"""RC6/AS21: detalhe das mudanças de texto (observações) e dos nomes nos gols entre dois commits.
Uso: python revisao/RC6/AS21/detalhe.py <slug> <base> <alvo>. Só leitura (git show)."""
import csv, io, subprocess, sys
from collections import Counter
slug, base, alvo = sys.argv[1:4]
def ler(c, a):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{a}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if not r.returncode else []
print(f"### {slug} {base} -> {alvo}")
eb = {e["temporada"]: e for e in ler(base, "edicoes")}; ea = {e["temporada"]: e for e in ler(alvo, "edicoes")}
print("## edições: observação mudada")
for t in ea:
    if eb.get(t, {}).get("observacao") != ea[t]["observacao"]:
        print(f"  [{t}] ANTES: {eb.get(t,{}).get('observacao','')}\n        AGORA: {ea[t]['observacao']}")
cb = {(r["temporada"], r["clube"]): r for r in ler(base, "classificacao_final")}
ca = {(r["temporada"], r["clube"]): r for r in ler(alvo, "classificacao_final")}
print("## classificação: observação ou situação mudada")
for k in sorted(ca):
    x = cb.get(k, {}); y = ca[k]
    if x.get("observacao") != y["observacao"] or x.get("situacao") != y["situacao"] or x.get("posicao") != y["posicao"]:
        print(f"  [{k[0]}] {y['posicao']} {k[1]} sit={x.get('situacao')!r}->{y['situacao']!r} | ANTES: {x.get('observacao','')} | AGORA: {y['observacao']}")
pb = {p["id"]: p for p in ler(base, "partidas")}; pa = {p["id"]: p for p in ler(alvo, "partidas")}
print("## partidas: observação mudada")
for i in sorted(pa):
    if pb.get(i, {}).get("observacao") != pa[i]["observacao"]:
        p = pa[i]
        print(f"  {i} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | ANTES: {pb.get(i,{}).get('observacao','')} | AGORA: {p['observacao']}")
gb = ler(base, "gols"); ga = ler(alvo, "gols")
print("## gols: nomes trocados (mesma linha)", len(gb), len(ga))
mud = Counter()
for x, y in zip(gb, ga):
    if x.get("partida_id") != y.get("partida_id"):
        print("  ordem diferente; parar"); break
    if x.get("jogador") != y.get("jogador"):
        mud[(pa.get(y["partida_id"], {}).get("temporada"), y.get("clube", ""), x["jogador"], y["jogador"])] += 1
for k, n in sorted(mud.items()):
    print("  ", k, n)
print("  total linhas com nome trocado:", sum(mud.values()))
