"""CL4: (1) escudo vindo do ogol (data/escudos/ogol_auto.json) cujo código de clube no endereço da imagem não é nenhum
dos códigos do ogol que o clube tem nos calendários (ogol_ids.json) -> escudo de outro clube?; (2) arquivos de escudo
iguais (mesmo conteúdo) em clubes diferentes -> genérico ou trocado. Só leitura."""
import sys, json, re, sqlite3, hashlib, collections, os
sys.stdout.reconfigure(encoding="utf-8")
ids = json.load(open(sys.argv[1], encoding="utf-8"))["pares"]
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome_de = dict(c.execute("select clube_id, nome from clube"))
pais_de = dict(c.execute("select c.clube_id, p.codigo from clube c join pais p using(pais_id)"))
por_nome = collections.defaultdict(collections.Counter)   # nome do clube -> {ogol_id: nº de temporadas}
for slug, ano, oid, onome, img, cid in ids:
    por_nome[nome_de[cid]][oid] += 1
auto = json.load(open("data/escudos/ogol_auto.json", encoding="utf-8"))
t = open("painel/index.html", encoding="utf-8").read()
ESC = json.loads(re.search(r"const ESCUDOS = (\{.*?\});", t).group(1))
comps = collections.defaultdict(set)
for cid, slug in c.execute("""select distinct x.cid, k.slug from (select edicao_id, mandante_id cid from partida union select edicao_id, visitante_id from partida
   union select edicao_id, clube_id from classificacao_final) x join edicao using(edicao_id) join competicao k using(competicao_id)"""):
    comps[nome_de[cid]].add(slug)
print("== (1) escudo do ogol com código de outro clube ==")
n1 = 0; sem = 0
for nome, url in sorted(auto.items()):
    m = re.search(r"/(\d+)_", url)
    if not m or nome not in ESC:
        continue
    eid = int(m.group(1))
    meus = por_nome.get(nome)
    if not meus:
        sem += 1; continue
    if eid not in meus:
        n1 += 1
        print(f"{nome} [{'/'.join(sorted(comps[nome]))}]: escudo do código {eid} ({url.rsplit('/',1)[-1]}); códigos do clube nos calendários: {dict(meus.most_common(3))}")
print("total (1):", n1, "| sem código no calendário para comparar:", sem)
print("\n== (2) mesmo arquivo de imagem em clubes diferentes ==")
h = collections.defaultdict(list)
for nome, f in ESC.items():
    p = os.path.join("painel", f)
    if os.path.exists(p):
        h[hashlib.md5(open(p, "rb").read()).hexdigest()].append(nome)
n2 = 0
for k, ns in sorted(h.items(), key=lambda x: -len(x[1])):
    if len(ns) > 1:
        n2 += 1
        print(len(ns), "|", "; ".join(f"{n} [{'/'.join(sorted(comps[n]))}]" for n in sorted(ns)[:12]))
print("grupos (2):", n2)
