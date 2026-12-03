"""Placar e data da ESPN (arquivos baixados pela coleta, data/coleta/<slug>/espn/*.json) x banco, nos jogos ligados (fonte_id com espn:).
A coleta usa o placar da RSSSF; a ESPN é uma segunda opinião independente do placar. Uso: python -I revisao/SAA/espn_x_banco.py <slug>"""
import json, glob, re, sqlite3, sys
from collections import Counter, defaultdict
slug = sys.argv[1]
ev = {}
for f in glob.glob(f"data/coleta/{slug}/espn/*.json"):
    d = json.load(open(f, encoding="utf-8"))
    for e in (d if isinstance(d, list) else d.get("eventos", d.get("jogos", []))):
        ev[str(e["id"])] = e
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
res = defaultdict(Counter); ex = []
for temp, data, fid, m, v, gm, gv, ano in c.execute("""select e.temporada, p.data, p.fonte_id, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, e.ano_inicio
        from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where co.slug=? and p.fonte_id like '%espn:%'""", (slug,)):
    i = re.search(r"espn:(\d+)", fid).group(1)
    e = ev.get(i)
    dec = f"{ano // 10 * 10}s"
    if not e: res[dec]["sem evento no arquivo"] += 1; continue
    try: eg = (int(e["gols_mandante"]), int(e["gols_visitante"]))
    except Exception: res[dec]["espn sem placar"] += 1; continue
    if (gm, gv) == eg: res[dec]["placar igual"] += 1
    elif (gv, gm) == eg: res[dec]["placar igual (mando invertido)"] += 1
    else:
        res[dec]["placar diferente"] += 1; ex.append(f"{temp} {data} {nome[m]} {gm}-{gv} {nome[v]} | ESPN {e['mandante']} {eg[0]}-{eg[1]} {e['visitante']} ({i})")
    ed = e.get("data_hora", "")[:10]
    res[dec]["data igual" if ed == data else ("data a 1 dia (fuso)" if ed and abs(int(ed[8:10]) - int((data or '0000-00-00')[8:10])) == 1 else "data diferente")] += 1
for d in sorted(res): print(d, dict(res[d]))
print(len(ex), "placares diferentes:"); [print("  ", x) for x in ex[:40]]
