"""Jogos repetidos no banco (só leitura): mesma edição, mesma data e os mesmos dois clubes (em qualquer ordem).
Uso: python -I revisao/BRA/duplicados.py > revisao/BRA/duplicados_saida.txt"""
import sqlite3, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
for s in ["bra-rj-1", "bra-mg-1", "bra-rs-1", "bra-pr-1"]:
    tot = 0
    por = defaultdict(list)
    for t, d, m, v, gm, gv, f in c.execute("""select temporada, data, mandante_id, visitante_id, gols_mandante, gols_visitante, fa.nome from partida p
            join fase fa using(fase_id) join edicao e on e.edicao_id=p.edicao_id join competicao k using(competicao_id) where slug=? and data is not null and data not like '0000%'""", (s,)):
        por[(t, d, frozenset((m, v)))].append((nome[m], gm, gv, nome[v], f))
    anos = defaultdict(list)
    for (t, d, _), js in por.items():
        if len(js) > 1:
            anos[t].append(f"{d}: " + " / ".join(f"{a} {b}-{cc} {e} [{f}]" for a, b, cc, e, f in js))
            tot += len(js) - 1
    print(f"== {s}: {tot} jogos a mais em {len(anos)} edições")
    for t, l in sorted(anos.items()):
        print(f"  {t} ({len(l)}): " + " | ".join(l[:3]))
