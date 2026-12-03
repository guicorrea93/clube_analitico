"""CL4: escudo da ESPN (espn_auto.json) cujo logo não aparece nos placares guardados das competições do próprio clube.
Só leitura."""
import os, sys, json, sqlite3, collections, re
sys.stdout.reconfigure(encoding="utf-8")
base = "data/cache"
logos = collections.defaultdict(set); onde = collections.defaultdict(set); nome_logo = collections.defaultdict(set)
for reg in os.listdir(base):
    if not reg.startswith("espn-"):
        continue
    for liga in os.listdir(os.path.join(base, reg)):
        slug = liga.replace(".copa_chi", ".copa").replace(".", "-")
        for f in os.listdir(os.path.join(base, reg, liga)):
            if not f.endswith(".json"):
                continue
            try:
                ev = json.load(open(os.path.join(base, reg, liga, f), encoding="utf-8")).get("events", [])
            except Exception:
                continue
            for e in ev:
                for comp in e.get("competitions", []):
                    for t in comp.get("competitors", []):
                        lg = t.get("team", {}).get("logo")
                        if lg:
                            logos[slug].add(lg); onde[lg].add(slug); nome_logo[lg].add(t["team"].get("displayName", ""))
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
comps = collections.defaultdict(set)
for n, slug in c.execute("""select distinct cl.nome, k.slug from (select edicao_id, mandante_id cid from partida union select edicao_id, visitante_id from partida
   union select edicao_id, clube_id from classificacao_final) x join clube cl on cl.clube_id=x.cid join edicao using(edicao_id) join competicao k using(competicao_id)"""):
    comps[n].add(slug)
auto = json.load(open("data/escudos/espn_auto.json", encoding="utf-8"))
ogol = json.load(open("data/escudos/ogol_auto.json", encoding="utf-8"))
n = 0
for nome, lg in sorted(auto.items()):
    if nome in ogol:
        continue   # o do ogol vale mais (baixar_escudos: {**espn, **ogol})
    meus = comps.get(nome, set())
    if not any(lg in logos[s] for s in meus):
        n += 1
        print(f"{nome} [{'/'.join(sorted(meus))}] | logo {lg.rsplit('/',1)[-1]} aparece em {'/'.join(sorted(onde[lg]))} como {sorted(nome_logo[lg])}")
print("suspeitos:", n, "de", len(auto))
