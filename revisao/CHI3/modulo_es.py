"""Revisão CHI3: tabelas da Wikipédia es no formato do módulo (nombre_XXX=, ganados_XXX=, empates_XXX=, perdidos_XXX=,
gf_XXX=, gc_XXX=, ajustar_puntos_XXX=), que o leitor da coleta (coleta/chi-3/wiki_tabelas.py) não lê, x tabelas publicadas e
classificação do pacote. Para cada página: nº de linhas do módulo, quantas têm a mesma campanha (V, E, D, GP, GC) numa
tabela publicada do pacote (RSSSF ou Wikipédia) e os ajustes de pontos do módulo. Uso: python -I revisao/CHI3/modulo_es.py"""
import csv, re, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/chi-3/pacote/"
tp = defaultdict(Counter)
for r in csv.DictReader(open(P + "tabelas_publicadas.csv", encoding="utf-8")):
    tp[r["temporada"]][tuple(r[k] for k in ("vitorias", "empates", "derrotas", "gols_pro", "gols_contra"))] += 1
cf = defaultdict(Counter)
for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")):
    cf[r["temporada"]][tuple(r[k] for k in ("vitorias", "empates", "derrotas", "gols_pro", "gols_contra"))] += 1
CH = {"1985-A": "1985 Apertura", "1985-C": "1985 Clausura", "2013-T": "2013 Transición", "2013-14": "2013/14",
      "2014-15": "2014/15", "2015-16": "2015/16", "2016-17": "2016/17", "2017-T": "2017 Transición"}
for k in ["1984", "1985-A", "1985-C", "1986"] + [str(a) for a in range(1997, 2012)] + ["2012", "2013-T", "2013-14"] + \
         ["2014-15", "2015-16", "2016-17", "2017-T"] + [str(a) for a in range(2018, 2027)]:
    t = CH.get(k, k)
    txt = open(f"data/coleta/chi-3/wikipedia/es_{k}.txt", encoding="utf-8").read()
    lin = []
    for m in re.finditer(r"ganados_(\w+)\s*=\s*(\d+)\s*\|\s*empates_\1\s*=\s*(\d+)\s*\|\s*perdidos_\1\s*=\s*(\d+)\s*\|\s*gf_\1\s*=\s*(\d+)\s*\|\s*gc_\1\s*=\s*(\d+)", txt):
        lin.append((m.group(1), m.groups()[1:]))
    aj = re.findall(r"ajustar_puntos_(\w+)\s*=\s*(-?\d+)", txt)
    if not lin and not aj: continue
    em_tp = sum(1 for _, g in lin if tp[t][g]); em_cf = sum(1 for _, g in lin if cf[t][g])
    print(f"{t}\tmódulo: {len(lin)} linhas; iguais a alguma tabela publicada do pacote: {em_tp}; a alguma linha da classificação: {em_cf}"
          f"\tajustes no módulo: {aj}")
