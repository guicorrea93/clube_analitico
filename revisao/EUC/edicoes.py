"""Lista de edições do banco (campeão, vice, 3º, co-campeão, oficial, nº de clubes, jogos, rebaixados) e confronto com o pacote
e o painel. Uso: python -I -X utf8 revisao/EUC/edicoes.py > revisao/EUC/edicoes_saida.txt"""
import csv, json, sqlite3
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))

for slug in ["gdr-1", "tch-1", "cze-1", "pol-1"]:
    print(f"=== {slug}")
    pk = {r["temporada"]: r for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/edicoes.csv", encoding="utf-8"))}
    t = open(f"painel/dados/{slug}.js", encoding="utf-8").read()
    d = json.loads(t[t.find("=") + 1:].strip().rstrip(";"))
    ed_p = {(e.get("t") or str(e["ano"])): e for e in d["ED"]}
    eds = c.execute("""select e.edicao_id, e.temporada, e.campeao_id, e.vice_id, e.co_campeao_id, e.oficial, e.num_clubes, e.pontos_vitoria,
        (select count(*) from partida p where p.edicao_id=e.edicao_id) from edicao e join competicao co using(competicao_id)
        where co.slug=? order by e.ano_inicio, e.temporada""", (slug,)).fetchall()
    for eid, temp, ca, vi, co, of, n, pv, nj in eds:
        cf = c.execute("select posicao, clube_id, situacao from classificacao_final where edicao_id=? order by posicao", (eid,)).fetchall()
        pos = {cl: p for p, cl, s in cf}
        reb = [nome[cl] for p, cl, s in cf if s and "rebaix" in s]
        terc = [nome[cl] for p, cl, s in cf if p == 3]
        pe = ed_p.get(temp, {})
        pkr = pk.get(temp, {})
        dif = []
        if pkr and (pkr.get("campeao") or None) != (nome.get(ca)): dif.append(f"pacote campeao={pkr.get('campeao')}")
        if pe and pe.get("campeao") != nome.get(ca) and of != "não": dif.append(f"painel campeao={pe.get('campeao')}")
        print(f"{temp}\tC={nome.get(ca)}\tV={nome.get(vi)}\t3={terc}\tco={nome.get(co)}\tof={of}\tn={n}/{len(cf)}\tpv={pv}\tj={nj}"
              f"\tpainelV={pe.get('vice')}\tcampPos={pos.get(ca)}\treb={reb}\t{'; '.join(dif)}")
