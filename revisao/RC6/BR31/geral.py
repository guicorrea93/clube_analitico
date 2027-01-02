"""BR31: as edições com a fonte "RSSSF (classificação geral publicada)" no 596e7d9d7 que NÃO a tinham no site: qual tabela
o ramo da classificação geral usa (a última com todos os clubes), a linha dela contra a do último jogo, se é marcada como
classificação final e quantos clubes têm os números iguais aos da campanha (bate). Tabela de fase (antes do último jogo,
números que não batem) tomada como geral é o caso do RC5-517 por outro caminho.
Uso: python -B geral.py <marcadas.jsonl>   (saída: geral.txt)"""
import csv, io, json, re, subprocess, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
NOVO = "596e7d9d7"
sys.path.insert(0, "revisao/RC6/BR31")
from filtro_comum import norm, liga  # noqa


def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


fontes = {(x["uf"], x["ano"]): x for x in csv.DictReader(open("revisao/RC6/BR31/fontes.tsv", encoding="utf-8"), delimiter="\t")}
cache = {}
o = open("revisao/RC6/BR31/geral.txt", "w", encoding="utf-8")
tot = defaultdict(int)
for linha in open(sys.argv[1], encoding="utf-8"):
    d = json.loads(linha)
    uf, t = d["uf"], d["t"]
    f = fontes.get((uf, t))
    if not f or f["f_novo"] != "GER" or f["f_site"] == "GER":
        continue
    if uf not in cache:
        cf, nf = defaultdict(list), defaultdict(dict)
        for l in show(NOVO, f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv"):
            cf[l["temporada"]].append(l)
        for l in show(NOVO, f"data/coleta/bra-{uf}-1/pacote/tabelas_publicadas.csv"):
            nf[l["temporada"]][norm(l.get("nome_fonte", ""))] = l["clube"]
        cache[uf] = (cf, nf)
    cf, nf = cache[uf]
    ls = sorted(cf[t], key=lambda l: int(l["posicao"]))
    clubes = [l["clube"] for l in ls]
    camp = {l["clube"]: [int(l[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")] for l in ls}
    cands = []
    for tb in d["tabs"]:
        if tb["n"] < len(clubes):
            continue
        lig = [liga(n, clubes, nf.get(t, {})) for n in tb["nomes"]]
        if lig[:2] != clubes[:2]:
            continue
        bate = sum(1 for c, num in zip(lig, tb["num"]) if c and camp.get(c) == num[:6])
        cands.append((tb, lig, bate))
    tot["edições"] += 1
    if not cands:
        o.write(f"?? {uf.upper()} {t}: nenhuma tabela com todos os clubes e o topo do pacote (ligação aproximada)\n")
        continue
    tb, lig, bate = cands[-1]
    antes = tb["linha"] < d["ultimo_jogo"]
    suspeita = antes and bate < 0.9 * len(clubes)
    tot["tabela antes do último jogo"] += antes
    tot["antes e números não batem (suspeita de fase)"] += suspeita
    m3 = f["terc_site"] != f["terc_novo"]
    o.write(f"{'FASE? ' if suspeita else ''}{'3º! ' if m3 else ''}{uf.upper()} {t}: linha {tb['linha']} (último jogo {d['ultimo_jogo']}) "
            f"fase={tb['fase'][:60]!r} cf={tb['cf']} bate {bate}/{len(clubes)}; 3º site {f['terc_site']} -> {f['terc_novo']}\n"
            f"   página: {tb['nomes']}\n")
o.write(f"TOTAL {dict(tot)}\n")
print(dict(tot))
