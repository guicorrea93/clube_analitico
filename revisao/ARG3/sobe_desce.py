"""Revisão ARG3: acesso e queda pelo banco (só leitura): quem da arg-3 de uma temporada está na arg-2 da temporada seguinte
(subiu), quem da arg-2 caiu para a arg-3, e clube na arg-2 e na arg-3 na mesma temporada. Compara com os "ascendidos" da
ficha da Wikipédia es (ficha_es_saida.txt). Uso (na raiz): python -I revisao/ARG3/sobe_desce.py > revisao/ARG3/sobe_desce_saida.txt"""
import sqlite3, sys, re
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
ed = defaultdict(dict)
for slug, temp, ai, af in db.execute("select k.slug, e.temporada, e.ano_inicio, e.ano_fim from edicao e join competicao k using(competicao_id) "
                                     "where k.slug in ('arg-2','arg-3') and e.ano_inicio >= 1985"):
    ed[slug][temp] = (ai, af or ai)
part = defaultdict(set)
for slug, temp, nome in db.execute(
        "select k.slug, e.temporada, c.nome from edicao e join competicao k using(competicao_id) join partida p using(edicao_id) "
        "join clube c on c.clube_id in (p.mandante_id, p.visitante_id) where k.slug in ('arg-2','arg-3') and e.ano_inicio >= 1985 "
        "and (select nome from fase where fase_id=p.fase_id) not like 'Desempate da promo%' "
        "and (select nome from fase where fase_id=p.fase_id) not like 'Desempate do 3%'"):
    part[(slug, temp)].add(nome)
es = {}
for ln in open("revisao/ARG3/ficha_es_saida.txt", encoding="utf-8"):
    p = ln.rstrip("\n").split("\t")
    es.setdefault(p[0], p[1])


def seguinte(slug, temp):
    ai, af = ed[slug][temp]
    cand = sorted((v, t) for t, v in ed["arg-2"].items() if v[0] >= af and t != temp)
    return [t for v, t in cand if v[0] == cand[0][0][0]] if cand else []


t3 = sorted(ed["arg-3"], key=lambda t: ed["arg-3"][t])
for t in t3:
    if not part[("arg-3", t)]:
        continue
    prox2 = seguinte("arg-3", t)
    sub = sorted(part[("arg-3", t)] & set().union(*[part[("arg-2", x)] for x in prox2])) if prox2 else []
    mesmo = [x for x, v in ed["arg-2"].items() if v[0] == ed["arg-3"][t][0] and (v[1] == ed["arg-3"][t][1])]
    dup = sorted(part[("arg-3", t)] & set().union(*[part[("arg-2", x)] for x in mesmo])) if mesmo else []
    print(f"{t}\tna arg-2 seguinte ({','.join(prox2)}): {sub}\t{es.get(t, '')}\tna arg-2 da mesma temporada: {dup}")
