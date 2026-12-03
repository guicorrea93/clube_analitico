import sqlite3, json, csv, sys, os
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
for slug in ["usa-1","mex-1","can-1"]:
    cid = db.execute("select competicao_id from competicao where slug=?", (slug,)).fetchone()[0]
    eds = db.execute("""select e.edicao_id, e.temporada, e.ano_inicio, e.pontos_vitoria, e.pontos_empate, e.oficial,
        (select nome from clube where clube_id=e.campeao_id), (select nome from clube where clube_id=e.vice_id),
        (select count(*) from partida p where p.edicao_id=e.edicao_id),
        (select count(*) from classificacao_final c where c.edicao_id=e.edicao_id),
        (select nome from clube c join classificacao_final cf on cf.clube_id=c.clube_id where cf.edicao_id=e.edicao_id and cf.posicao=1),
        e.nome_oficial
        from edicao e where competicao_id=? order by e.ano_inicio, e.edicao_id""", (cid,)).fetchall()
    # pacote
    pk = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/edicoes.csv", encoding="utf-8")))
    pj = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
    js = open(f"painel/dados/{slug}.js", encoding="utf-8").read()
    d = json.loads(js[js.index("=")+1:].strip().rstrip(";"))
    print(slug, "banco edições", len(eds), "jogos", sum(e[8] for e in eds), "| pacote edições", len(pk), "jogos", len(pj), "| painel ED", len(d["ED"]), "chaves", list(d.keys()))
    with open(f"revisao/CCA/edicoes_{slug}.txt","w",encoding="utf-8") as f:
        for e in eds:
            f.write("\t".join(str(x) for x in e)+"\n")
