"""CL4: escudo do ogol (ogol_auto.json) cuja imagem não aparece em nenhum calendário guardado das competições do
próprio clube -> veio do calendário de OUTRA competição (homônimo) ou ficou de um nome antigo. Só leitura."""
import os, re, sys, json, sqlite3, collections
sys.stdout.reconfigure(encoding="utf-8")
CACHE = "data/cache"
MAPA = {"ogol": "bra-serie-a", "ogol_serie_a": "bra-serie-a", "ogol_serie_b": "bra-serie-b", "ogol_serie_c": "bra-serie-c",
        "ogol_serie_d": "bra-serie-d", "ogol_copa_brasil": "bra-copa-do-brasil", "ogol_mg1": "bra-mg-1", "ogol_rj1": "bra-rj-1",
        "ogol_sp1": "bra-sp-1", "ogol_sp2": "bra-sp-2"}
RX = re.compile(r'src="/img_icon/\d+x\d+/(logos/equipas/[^"]+)"')
imgs = collections.defaultdict(set)   # slug -> imagens
onde = collections.defaultdict(set)   # imagem -> slugs
for d in os.listdir(CACHE):
    if not d.startswith("ogol") or d == "ogol_equipes" or not os.path.isdir(os.path.join(CACHE, d)):
        continue
    slug = MAPA.get(d) or d[5:]
    for f in os.listdir(os.path.join(CACHE, d)):
        if f.startswith("calendario_"):
            for im in RX.findall(open(os.path.join(CACHE, d, f), encoding="utf-8", errors="replace").read()):
                imgs[slug].add(im); onde[im].add(slug)
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
comps = collections.defaultdict(set)
for n, slug in c.execute("""select distinct cl.nome, k.slug from (select edicao_id, mandante_id cid from partida union select edicao_id, visitante_id from partida
   union select edicao_id, clube_id from classificacao_final) x join clube cl on cl.clube_id=x.cid join edicao using(edicao_id) join competicao k using(competicao_id)"""):
    comps[n].add(slug)
auto = json.load(open("data/escudos/ogol_auto.json", encoding="utf-8"))
t = open("painel/index.html", encoding="utf-8").read()
ESC = json.loads(re.search(r"const ESCUDOS = (\{.*?\});", t).group(1))
n = semcache = obsoleto = 0
for nome, url in sorted(auto.items()):
    im = url.split("/img/", 1)[-1]
    if nome not in comps:
        obsoleto += 1; continue
    meus = comps[nome]
    if not any(s in imgs for s in meus):
        semcache += 1; continue
    if not any(im in imgs[s] for s in meus):
        n += 1
        print(f"{nome} [{'/'.join(sorted(meus))}] no painel: {'sim' if nome in ESC else 'não'} | imagem {im.rsplit('/',1)[-1]} aparece em: {'/'.join(sorted(onde.get(im, []))) or 'nenhum calendário'}")
print(f"suspeitos: {n} | sem calendário da própria competição: {semcache} | nomes do ogol_auto que não existem mais no banco: {obsoleto} de {len(auto)}")
