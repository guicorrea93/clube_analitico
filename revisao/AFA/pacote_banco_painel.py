"""Pacote x banco x painel (arquivo local e site): edições, jogos, clubes, campeão e vice.
Uso: python -I revisao/AFA/pacote_banco_painel.py"""
import csv, json, os, sqlite3, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from baixar import pegar, RAIZ

c = sqlite3.connect("file:" + os.path.join(RAIZ, "db", "futebol.db") + "?mode=ro", uri=True)


def dados(txt):
    return json.loads(txt[txt.find("=") + 1:].strip().rstrip(";"))


for s in ["egy-1", "mar-1", "alg-1", "tun-1"]:
    loc = dados(open(os.path.join(RAIZ, "painel", "dados", f"{s}.js"), encoding="utf-8").read())
    site_raw = pegar(f"https://clubeanalitico.pages.dev/dados/{s}.js", f"site_{s}.js").decode("utf-8")
    site = dados(site_raw)
    pk = os.path.join(RAIZ, "data", "coleta", s, "pacote")
    eds = list(csv.DictReader(open(os.path.join(pk, "edicoes.csv"), encoding="utf-8")))
    pj = list(csv.DictReader(open(os.path.join(pk, "partidas.csv"), encoding="utf-8")))
    pc = list(csv.DictReader(open(os.path.join(pk, "clubes.csv"), encoding="utf-8")))
    q = lambda sql: c.execute(sql, (s,)).fetchone()[0]
    ne = q("select count(*) from edicao e join competicao co using(competicao_id) where slug=?")
    nj = q("select count(*) from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=?")
    njp = q("select count(*) from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where slug=? and gols_mandante is not null")
    sem = sum(1 for p in pj if p["gols_mandante"] == "")
    print(f"== {s}: edições pacote {len(eds)} / banco {ne} / painel {len(loc['ED'])} (site {len(site['ED'])}); "
          f"jogos pacote {len(pj)} (sem placar {sem}) / banco {nj} (com placar {njp}) / painel {sum(e.get('j', 0) for e in loc['EDS'])}; "
          f"clubes pacote {len(pc)}; arquivo local == site: {loc == site}")
    fora = [e["temporada"] for e in eds if e["temporada"] not in {x["t"] for x in loc["ED"]}]
    print("   edições do pacote fora do painel:", fora)
    pe = {e["temporada"]: e for e in eds}
    for x in loc["ED"]:
        e = pe.get(x["t"])
        if e and (e["campeao"] != (x.get("campeao") or "") or e["vice"] != (x.get("vice") or "")):
            print(f"   campeão/vice painel x pacote {x['t']}: painel {x.get('campeao')!r}/{x.get('vice')!r} | pacote {e['campeao']!r}/{e['vice']!r}")
    # banco: campeão/vice
    for t, camp, vice in c.execute("""select e.temporada, cc.nome, cv.nome from edicao e join competicao co using(competicao_id)
                                      left join clube cc on cc.clube_id=e.campeao_id left join clube cv on cv.clube_id=e.vice_id
                                      where slug=?""", (s,)):
        e = pe.get(t)
        if e and ((camp or "") != e["campeao"] or (vice or "") != e["vice"]):
            print(f"   campeão/vice banco x pacote {t}: banco {camp!r}/{vice!r} | pacote {e['campeao']!r}/{e['vice']!r}")
