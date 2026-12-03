"""CL4: liga o id do clube no ogol (calendários guardados pelas coletas) ao clube_id do banco, pelo nome ogol do
clube_nome (fonte ogol) e pelos clubes que jogaram a competição. Saída: JSON com pares (comp, ano, ogol_id, nome_ogol,
img, clube_id). Só leitura."""
import os, re, sys, json, sqlite3, unicodedata, collections
sys.stdout.reconfigure(encoding="utf-8")
CACHE = "data/cache"
MAPA = {"ogol": "bra-serie-a", "ogol_serie_a": "bra-serie-a", "ogol_serie_b": "bra-serie-b", "ogol_serie_c": "bra-serie-c",
        "ogol_serie_d": "bra-serie-d", "ogol_copa_brasil": "bra-copa-do-brasil", "ogol_mg1": "bra-mg-1", "ogol_rj1": "bra-rj-1",
        "ogol_sp1": "bra-sp-1", "ogol_sp2": "bra-sp-2"}
RX = re.compile(r'<a href="/equip[ae]/([^/"]+)/(\d+)"><img alt="([^"]+)" title="[^"]*" src="/img_icon/\d+x\d+/(logos/equipas/[^"]+)"')
def chave(n):
    return unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower().strip()
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
slugs = {s: cid for s, cid in c.execute("select slug, competicao_id from competicao")}
pais_comp = {s: p for s, p in c.execute("select slug, pais_id from competicao")}
jogou = collections.defaultdict(set)   # slug -> clube_ids
for s, cid in c.execute("""select k.slug, x.cid from (select edicao_id, mandante_id cid from partida union select edicao_id, visitante_id from partida
      union select edicao_id, clube_id from classificacao_final) x join edicao using(edicao_id) join competicao k using(competicao_id)"""):
    jogou[s].add(cid)
nomes = collections.defaultdict(list)   # chave -> [(clube_id, a1, a2)]
for cid, nk, a1, a2 in c.execute("select clube_id, nome_chave, ano_inicio, ano_fim from clube_nome where fonte like '%ogol%'"):
    nomes[chave(nk)].append((cid, a1, a2))
pais_clube = dict(c.execute("select clube_id, pais_id from clube"))
saida, sem = [], collections.Counter()
for d in sorted(os.listdir(CACHE)):
    if not d.startswith("ogol") or d == "ogol_equipes" or not os.path.isdir(os.path.join(CACHE, d)):
        continue
    slug = MAPA.get(d) or d[5:]
    if slug not in slugs:
        print("sem competição no banco:", d); continue
    vistos = set()
    for f in os.listdir(os.path.join(CACHE, d)):
        if not f.startswith("calendario_"):
            continue
        try:
            ano = int(f.split("_")[1])
        except ValueError:
            continue
        t = open(os.path.join(CACHE, d, f), encoding="utf-8", errors="replace").read()
        for oslug, oid, onome, img in RX.findall(t):
            k = (oid, onome, ano)
            if k in vistos:
                continue
            vistos.add(k)
            cand = {cid for cid, a1, a2 in nomes.get(chave(onome), []) if (a1 is None or a1 - 1 <= ano) and (a2 is None or ano <= a2 + 1)}
            cand_c = cand & jogou[slug]
            if len(cand_c) != 1:
                cand_c = {x for x in cand if pais_clube.get(x) == pais_comp[slug]} if len(cand_c) == 0 else cand_c
            if len(cand_c) == 1:
                saida.append((slug, ano, int(oid), onome, img, cand_c.pop()))
            else:
                sem[(slug, onome, len(cand_c))] += 1
    print(d, slug, len(vistos))
json.dump({"pares": saida, "sem": [[*k, v] for k, v in sem.items()]}, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False)
print("pares", len(saida), "sem casar", len(sem))
