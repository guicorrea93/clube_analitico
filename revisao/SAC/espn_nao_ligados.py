"""Jogos das copas NÃO ligados à ESPN: procura na ESPN (cache da coleta) o jogo dos mesmos clubes em até 4 dias e compara o placar. Só leitura."""
import sqlite3, sys, json, glob, re, unicodedata, datetime as dt
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
STOP = {"club","de","del","la","el","los","las","fc","cf","sc","cd","ca","ac","cs","y","atletico","deportivo","deportes","sport","sporting","social","union","real","municipal","a","d","s"}
def toks(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode().lower()
    return {x for x in re.split(r"[^a-z0-9]+", s) if x and x not in STOP}
alias = defaultdict(set)
for cid, n in c.execute("select clube_id,nome from clube"): alias[cid] |= toks(n)
nomes = defaultdict(list)
for cid, n in c.execute("select clube_id,nome from clube"): nomes[cid].append(toks(n))
for cid, n in c.execute("select clube_id,nome from clube_nome"): nomes[cid].append(toks(n))
def casa(espn_nome, cid):
    te = toks(espn_nome)
    return any(t and (t <= te or te <= t) for t in nomes[cid])
evs = defaultdict(list)
for f in glob.glob("data/coleta/*-copa/espn/*.json"):
    slug = f.replace("\\","/").split("/")[2]
    for e in json.load(open(f, encoding="utf-8")):
        evs[slug].append(e)
cont = defaultdict(lambda: [0,0,0])
for slug in evs:
    for temp, fn, d, m, gm, gv, v, pm, pv, mn, vn, obs in c.execute("""select e.temporada,f.nome,p.data,p.mandante_id,p.gols_mandante,p.gols_visitante,p.visitante_id,p.penaltis_mandante,p.penaltis_visitante,mm.nome,vv.nome,coalesce(p.observacao,'')
          from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f using(fase_id) join clube mm on mm.clube_id=p.mandante_id join clube vv on vv.clube_id=p.visitante_id
          where co.slug=? and coalesce(p.fonte_id,'') not like '%espn:%' and p.data is not null and p.gols_mandante is not null""", (slug,)):
        d0 = dt.date.fromisoformat(d)
        achou = None
        for e in evs[slug]:
            ed = dt.date.fromisoformat(e["data_hora"][:10])
            if abs((ed - d0).days) > 4: continue
            if casa(e["mandante"], m) and casa(e["visitante"], v): achou = (e, False); break
            if casa(e["mandante"], v) and casa(e["visitante"], m): achou = (e, True); break
        if not achou: cont[slug][2] += 1; continue
        e, inv = achou
        try: em, ev_ = int(e["gols_mandante"]), int(e["gols_visitante"])
        except Exception: cont[slug][2] += 1; continue
        if inv: em, ev_ = ev_, em
        if (em, ev_) == (gm, gv): cont[slug][0] += 1
        else:
            cont[slug][1] += 1
            print(f"{slug}\t{temp}\t{fn}\t{d}\t{mn} {gm}-{gv} {vn} (pen {pm}-{pv})\tESPN {e['data_hora'][:10]} {e['mandante']} {e['gols_mandante']}-{e['gols_visitante']} {e['visitante']} (id {e['id']}){' [mando invertido]' if inv else ''}\t{obs[:50]}")
print({k: dict(iguais=a, diferentes=b, sem_par=s_) for k, (a, b, s_) in cont.items()})
