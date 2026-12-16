"""Revisão ARG3: para as diferenças de tabelas_es_saida.txt (tabela da Wikipédia es x soma dos jogos do pacote), procura o
jogo entre dois clubes divergentes cujo placar trocado faz as duas linhas fecharem com a es; também os jogos que faltam
(clube com 1 jogo a menos). Também compara com a tabela da RSSSF guardada no pacote (tabelas_publicadas.csv).
Uso (na raiz): python -I revisao/ARG3/acha_jogo.py > revisao/ARG3/acha_jogo_saida.txt"""
import csv, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/arg-3/pacote/"
LIGA = re.compile(r"^(Fase única|Primeira fase|Apertura|Clausura)$")
js = defaultdict(list)
for j in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")):
    js[j["temporada"]].append(j)
tp = defaultdict(list)
for r in csv.DictReader(open(P + "tabelas_publicadas.csv", encoding="utf-8")):
    tp[r["temporada"]].append(r)
dif = defaultdict(dict)
t = None
for ln in open("revisao/ARG3/tabelas_es_saida.txt", encoding="utf-8"):
    if not ln.startswith(" "):
        t = ln.split("\t")[0]
        continue
    m = re.match(r"\s+(.+?): es (\d+) (\d+)-(\d+)-(\d+) (\d+):(\d+) \d+p x jogos (\d+) (\d+)-(\d+)-(\d+) (\d+):(\d+)", ln)
    if m and t not in ("2002/03",):
        g = [int(x) for x in m.groups()[1:]]
        dif[t][m.group(1)] = (g[:6], g[6:])
for t, d in dif.items():
    print(f"== {t}: {', '.join(d)}")
    # tabela da RSSSF (maior J) para o clube
    for c, (es, pk) in d.items():
        rs = [r for r in tp[t] if r["clube"] == c]
        if rs:
            r = max(rs, key=lambda r: int(r["jogos"] or 0))
            rss = [int(r[k] or 0) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
            print(f"   {c}: RSSSF {rss} ({'= es' if rss == es else '= jogos' if rss == pk else 'outra'}; {r['fase']} {r['fonte']})")
    liga = [j for j in js[t] if LIGA.match(j["fase"]) or (j["grupo"] and j["fase"] == "Fase única")]
    for a in d:
        for b in d:
            if a >= b:
                continue
            for j in liga:
                if {j["mandante"], j["visitante"]} != {a, b} or j["gols_mandante"] == "":
                    continue
                gm, gv = int(j["gols_mandante"]), int(j["gols_visitante"])
                for nm in range(0, 8):
                    for nv in range(0, 8):
                        if (nm, nv) == (gm, gv):
                            continue
                        ok = True
                        for c in (a, b):
                            es, pk = d[c]
                            x = list(pk)
                            ga, gb = (gm, gv) if c == j["mandante"] else (gv, gm)
                            na, nb = (nm, nv) if c == j["mandante"] else (nv, nm)
                            for (g1, g2, s) in ((ga, gb, -1), (na, nb, 1)):
                                x[1 if g1 > g2 else 2 if g1 == g2 else 3] += s
                                x[4] += s * g1; x[5] += s * g2
                            if x != es:
                                ok = False
                        if ok:
                            print(f"   CANDIDATO: {j['id']} {j['data']} {j['mandante']} {gm}-{gv} {j['visitante']} -> {nm}-{nv} ({j['fonte_id']}) {j['resultado_especial']} {j['observacao']}")
    # clube com jogo a menos
    for c, (es, pk) in d.items():
        if es[0] == pk[0] + 1:
            print(f"   FALTA 1 JOGO: {c} (es {es}, jogos {pk})")
    esp = [j for j in liga if j["resultado_especial"] or j["gols_mandante"] == ""]
    for j in esp:
        if j["mandante"] in d or j["visitante"] in d:
            print(f"   jogo especial: {j['id']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} [{j['resultado_especial']}] {j['observacao']}")
