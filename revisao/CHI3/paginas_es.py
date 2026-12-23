"""Revisão CHI3: para cada página da Wikipédia es da chi-3 (data/coleta/chi-3/wikipedia/es_<chave>.txt), quantos clubes a
página diz ter (ficha "participantes"/texto "participación de N equipos"), quantas tabelas no formato do módulo
(nombre_XXX= / ganados_XXX=, que o leitor da coleta não lê) e o número de clubes e de jogos do pacote. Mostra também a ficha
(campeón, subcampeón, ascendidos, descendidos). Uso (na raiz): python -I revisao/CHI3/paginas_es.py"""
import csv, re, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/chi-3/pacote/"
ed = list(csv.DictReader(open(P + "edicoes.csv", encoding="utf-8")))
ncl = Counter(r["temporada"] for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")))
nj = Counter(r["temporada"] for r in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")))
CH = {"1985 Apertura": "1985-A", "1985 Clausura": "1985-C", "2013 Transición": "2013-T", "2013/14": "2013-14",
      "2014/15": "2014-15", "2015/16": "2015-16", "2016/17": "2016-17", "2017 Transición": "2017-T"}
limpa = lambda s: re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", re.sub(r"<.*?>|\{\{[^}]*\}\}|'''", " ", s)).strip()
for e in ed:
    t = e["temporada"]; k = CH.get(t, t)
    try:
        txt = open(f"data/coleta/chi-3/wikipedia/es_{k}.txt", encoding="utf-8").read()
    except FileNotFoundError:
        print(t, "sem página"); continue
    part = re.search(r"\|\s*participantes\s*=\s*([^\n]*)", txt)
    part2 = re.search(r"participaci[oó]n de (\d+) (?:equipos|clubes)", txt)
    mod = len(re.findall(r"\|\s*nombre_[A-Z0-9]+\s*=", txt))
    modtab = len(re.findall(r"\{\{#invoke:\s*Sports table", txt, re.I))
    ficha = {}
    for c in ("campeón", "subcampeón", "ascendidos", "descendidos"):
        m = re.search(r"\|\s*" + c + r"\s*=\s*([^\n]*)", txt, re.I)
        if m: ficha[c] = limpa(m.group(1))[:90]
    print(f"{t}\tpacote {ncl[t]} clubes, {nj[t]} jogos\tpágina: participantes={limpa(part.group(1))[:30] if part else '-'} "
          f"texto={part2.group(1) if part2 else '-'}; módulo: {modtab} tabelas, {mod} clubes\t{ficha}")
