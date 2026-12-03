"""Visão geral das 7 copas: pacote x banco x painel. Só leitura."""
import sqlite3, csv, json, sys
from collections import Counter
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
SL = sys.argv[1:] or ["arg-copa","chi-copa","col-copa","ecu-copa","par-copa","uru-copa","ven-copa"]
nome = dict(c.execute("select clube_id,nome from clube"))
for s in SL:
    p = f"data/coleta/{s}/pacote/"
    ed = list(csv.DictReader(open(p+"edicoes.csv", encoding="utf-8")))
    pj = list(csv.DictReader(open(p+"partidas.csv", encoding="utf-8")))
    pjc = Counter(r["temporada"] for r in pj)
    js = open(f"painel/dados/{s}.js", encoding="utf-8").read()
    d = json.loads(js[js.index("=")+1:].strip().rstrip(";"))
    eds = {str(e["id"]): e for e in d["EDS"]}
    print("=====", s, "edicoes pacote", len(ed), "jogos pacote", len(pj), "painel EDS", len(d["EDS"]))
    rows = c.execute("""select e.edicao_id,e.temporada,e.campeao_id,e.vice_id,e.co_campeao_id,e.oficial,e.formato,
        (select count(*) from partida p where p.edicao_id=e.edicao_id),
        (select count(*) from classificacao_final f where f.edicao_id=e.edicao_id),
        (select group_concat(nome,' > ') from (select nome from fase f where f.edicao_id=e.edicao_id order by ordem))
        from edicao e join competicao co using(competicao_id) where slug=? order by ano_inicio,temporada""",(s,)).fetchall()
    pe = {r["temporada"]: r for r in ed}
    for eid,t,cp,vc,co,of,fm,nj,ncf,fases in rows:
        r = pe.get(t, {})
        flag = ""
        if r and (r.get("campeao","") != (nome.get(cp) or "") or r.get("vice","") != (nome.get(vc) or "")): flag += f" [PACOTE camp/vice {r.get('campeao')}/{r.get('vice')}]"
        if pjc.get(t,0) != nj: flag += f" [PACOTE jogos {pjc.get(t,0)}]"
        e = eds.get(t) or next((x for x in d["EDS"] if str(x.get("ano"))==t.split("/")[0]), None)
        pj_ = e.get("j") if e else None
        print(f"{t:9} {nome.get(cp)!s:28} vice {nome.get(vc)!s:28} co {nome.get(co)} of={of} jogos={nj} cf={ncf} painel_j={pj_}{flag}\n     fases: {fases}\n     formato: {fm}")
    faltam = set(pe) - {r[1] for r in rows}
    if faltam: print("NO PACOTE E NAO NO BANCO:", faltam)
