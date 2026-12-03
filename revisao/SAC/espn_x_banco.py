"""Placar do banco x placar da ESPN nos jogos que a coleta ligou à ESPN (fonte_id 'espn:<id>'). Só leitura."""
import sqlite3, sys, json, glob, re
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
ev = {}
for f in glob.glob("data/coleta/*-copa/espn/*.json"):
    for e in json.load(open(f, encoding="utf-8")):
        ev[str(e["id"])] = e
tot = {}
for slug, temp, fn, d, m, gm, gv, v, pm, pv, fid, obs in c.execute("""select co.slug,e.temporada,f.nome,p.data,mm.nome,p.gols_mandante,p.gols_visitante,vv.nome,p.penaltis_mandante,p.penaltis_visitante,p.fonte_id,coalesce(p.observacao,'')
      from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f using(fase_id) join clube mm on mm.clube_id=p.mandante_id join clube vv on vv.clube_id=p.visitante_id
      where p.fonte_id like '%espn:%' and co.slug like '%-copa'"""):
    i = re.search(r"espn:(\d+)", fid).group(1)
    e = ev.get(i)
    t = tot.setdefault(slug, [0, 0, 0])
    if not e: t[2] += 1; continue
    try: em, evv = int(e["gols_mandante"]), int(e["gols_visitante"])
    except Exception: t[2] += 1; continue
    # a ESPN pode ter o mando invertido em relação ao banco
    from unicodedata import normalize
    def n(s): return normalize("NFKD", s).encode("ascii","ignore").decode().lower()
    inv = n(e["mandante"])[:5] in n(v) and not n(e["mandante"])[:5] in n(m)
    if inv: em, evv = evv, em
    if (em, evv) == (gm, gv): t[0] += 1
    else:
        t[1] += 1
        print(f"{slug}\t{temp}\t{fn}\t{d}\t{m} {gm}-{gv} {v} (pen {pm}-{pv})\tESPN {e['data_hora'][:10]} {e['mandante']} {e['gols_mandante']}-{e['gols_visitante']} {e['visitante']}\t{obs[:60]}")
print({k: dict(iguais=a, diferentes=b, sem_evento=s_) for k, (a, b, s_) in tot.items()})
