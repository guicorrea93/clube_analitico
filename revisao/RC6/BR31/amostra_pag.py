"""BR31: as 48 edições com a fonte "do 3º para baixo" no 596e7d9d7: a ordem da tabela que passa no filtro (a última,
depois do último jogo, campeão entre os dois primeiros) contra a do pacote do 3º para baixo; os clubes que faltam na
página vão depois. Uso: python -B amostra_pag.py <marcadas.jsonl>  (saída: amostra_pag.txt)"""
import csv, io, json, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "revisao/RC6/BR31")
from filtro_comum import norm, liga  # noqa
fontes = {(x["uf"], x["ano"]): x for x in csv.DictReader(open("revisao/RC6/BR31/fontes.tsv", encoding="utf-8"), delimiter="\t")}


def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


cache, o, tot = {}, open("revisao/RC6/BR31/amostra_pag.txt", "w", encoding="utf-8"), defaultdict(int)
for linha in open(sys.argv[1], encoding="utf-8"):
    d = json.loads(linha)
    uf, t = d["uf"], d["t"]
    f = fontes.get((uf, t))
    if not f or f["f_novo"] != "PAG":
        continue
    if uf not in cache:
        cf, nf = defaultdict(list), defaultdict(dict)
        for l in show("596e7d9d7", f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv"):
            cf[l["temporada"]].append(l)
        for l in show("596e7d9d7", f"data/coleta/bra-{uf}-1/pacote/tabelas_publicadas.csv"):
            nf[l["temporada"]][norm(l.get("nome_fonte", ""))] = l["clube"]
        cache[uf] = (cf, nf)
    cf, nf = cache[uf]
    ls = sorted(cf[t], key=lambda l: int(l["posicao"]))
    clubes = [l["clube"] for l in ls]
    top = [l["clube"] for l in ls if l["situacao"] in ("campeao", "vice", "co-campeao", "cocampeao")]
    camp = next((l["clube"] for l in ls if l["situacao"] == "campeao"), None)
    boas = []
    for tb in d["tabs"]:
        if not tb["cf"] or tb["n"] < 0.5 * len(clubes) or tb["linha"] <= d["ultimo_jogo"]:
            continue
        lig = [liga(n, clubes, nf.get(t, {})) for n in tb["nomes"]]
        if camp in lig[:2] or not camp:
            boas.append((tb, lig))
    if not boas:
        o.write(f"?? {uf.upper()} {t}: nenhuma tabela passa (ligação aproximada)\n"); continue
    tb, lig = boas[-1]
    pag = [c for c in lig if c and c not in top]
    resto = [c for c in clubes if c not in top]
    ok = resto[:len(pag)] == pag
    tot[f"ordem = página: {ok}"] += 1
    o.write(f"{'' if ok else 'DIFERE '}{uf.upper()} {t}: tabela linha {tb['linha']} ({tb['n']} de {len(clubes)} clubes; último jogo {d['ultimo_jogo']}) fase={tb['fase'][:50]!r}\n"
            f"   página do 3º: {[n for n, c in zip(tb['nomes'], lig) if c not in top]}\n   pacote do 3º: {resto}\n")
    if f["terc_site"] != f["terc_novo"]:
        o.write(f"   3º muda contra o site: {f['terc_site']} -> {f['terc_novo']}\n")
o.write(f"TOTAL {dict(tot)}\n")
print(dict(tot))
