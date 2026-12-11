"""RC5/T3: para cada linha de datas_repetidas (banco atual), lista os jogos do mesmo clube na mesma data
e os ids do achados.csv (abertos e fechados) da mesma competição que citam o ano e falam de datas/jogos repetidos.
Só leitura. Uso: python -I revisao/RC5/T3/classificar_datas.py > revisao/RC5/T3/classificar_datas.txt"""
import csv, re, sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
ach = list(csv.DictReader(open("docs/revisao/achados.csv", encoding="utf-8")))
KW = re.compile(r"data|mesmo dia|repetid|duplic|dobro|sumid|ano errado|ano seguinte|a mais", re.I)

def anos(ed):
    s = set()
    for a, b in re.findall(r"(1[89]\d\d|20\d\d)\s*(?:-|a|até)\s*(1[89]\d\d|20\d\d)", ed):
        s.update(range(int(a), int(b) + 1))
    for a in re.findall(r"(1[89]\d\d|20\d\d)", ed):
        s.add(int(a))
    return s

q = """with x as (select p.partida_id, p.edicao_id, p.data, p.mandante_id cl from partida p where data is not null
               union all select p.partida_id, p.edicao_id, p.data, p.visitante_id from partida p where data is not null),
     d as (select edicao_id, data, cl from x group by 1,2,3 having count(*)>1)
select distinct co.slug, e.temporada, e.edicao_id, x.data, x.cl
from x join d using(edicao_id, data, cl) join edicao e using(edicao_id) join competicao co using(competicao_id)
where co.slug like 'bra-%' order by 1,2,4"""
nome = dict(c.execute("select clube_id, nome from clube"))
from collections import defaultdict
grp = defaultdict(list)
for slug, temp, eid, data, cl in c.execute(q):
    grp[(slug, temp, eid)].append((data, cl))
for (slug, temp, eid), lst in grp.items():
    ano = int(re.match(r"\d{4}", temp).group())
    cand = []
    for a in ach:
        if a["competicao"] != slug: continue
        if ano not in anos(a["edicao"]): continue
        if not KW.search(a["item"] + " " + a["o_que_esta_no_painel"]): continue
        cand.append(f"{a['id']}({a['situacao']})")
    print(f"== {slug}\t{temp}\tcandidatos: {', '.join(cand) or '-'}")
    vistos = set()
    for data, cl in lst:
        for pid, fn, gr, m, v, gm, gv, rod in c.execute("""select p.partida_id, f.nome, coalesce(p.grupo,''), p.mandante_id, p.visitante_id,
                 p.gols_mandante, p.gols_visitante, coalesce(p.rodada,'') from partida p join fase f using(fase_id)
                 where p.edicao_id=? and p.data=? and (p.mandante_id=? or p.visitante_id=?)""", (eid, data, cl, cl)):
            if pid in vistos: continue
            vistos.add(pid)
            print(f"   {data} [{nome[cl]}] {fn}/{gr}/r{rod}: {nome[m]} {gm}-{gv} {nome[v]}")
