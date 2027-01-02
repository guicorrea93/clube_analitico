"""BR34: a regra nova (campeão em 1º) deixa de fora a tabela marcada como final em que o campeão é o 2º (campeão por
final, ou a tabela de soma). Lista, nas edições com a ordem calculada no 518a58421, as tabelas marcadas (cf), sem o
modelo PTS/AVG, depois do último jogo ou com os jogos da campanha, com >= metade dos clubes e o campeão em 2º; e compara
a ordem do 3º para baixo da página com a do pacote. Uso: python -B campeao_2o.py <marcadas.jsonl> (saída: campeao_2o.txt)"""
import csv, io, json, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "revisao/RC6/BR31")
from filtro_comum import norm, liga  # noqa


def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


cache = {}
o = open("revisao/RC6/BR34/campeao_2o.txt", "w", encoding="utf-8")
n = 0
for linha in open(sys.argv[1], encoding="utf-8"):
    d = json.loads(linha)
    if "erro" in d:
        continue
    uf, t = d["uf"], d["t"]
    if uf not in cache:
        cf, nf = defaultdict(list), defaultdict(dict)
        for l in show("518a58421", f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv"):
            cf[l["temporada"]].append(l)
        for l in show("518a58421", f"data/coleta/bra-{uf}-1/pacote/tabelas_publicadas.csv"):
            nf[l["temporada"]][norm(l.get("nome_fonte", ""))] = l["clube"]
        cache[uf] = (cf, nf)
    cf, nf = cache[uf]
    ls = sorted(cf.get(t, []), key=lambda l: int(l["posicao"]))
    if not ls or not ls[0]["fonte"].startswith("calculada"):
        continue
    clubes = [l["clube"] for l in ls]
    J = {l["clube"]: int(l["jogos"]) for l in ls}
    top = [l["clube"] for l in ls if l["situacao"] in ("campeao", "vice", "co-campeao", "cocampeao")]
    camp = next((l["clube"] for l in ls if l["situacao"] == "campeao"), None)
    for tb in d["tabs"]:
        if not tb["cf"] or tb["soma"] or tb["n"] < 0.5 * len(clubes):
            continue
        lig = [liga(x, clubes, nf.get(t, {})) for x in tb["nomes"]]
        jogos = sum(1 for c, num in zip(lig, tb["num"]) if c and J.get(c) == num[0])
        if not (tb["linha"] > d["ultimo_jogo"] or jogos >= 0.8 * tb["n"]) or lig[1:2] != [camp]:
            continue
        pag = [c for c in lig if c and c not in top]
        resto = [c for c in clubes if c not in top]
        ok = resto[:len(pag)] == pag
        n += 1
        o.write(f"{'' if ok else 'DIFERE '}{uf.upper()} {t}: linha {tb['linha']} (último jogo {d['ultimo_jogo']}) {tb['n']} de {len(clubes)}; "
                f"página {tb['nomes'][:6]}\n" + ("" if ok else f"   página do 3º: {pag}\n   pacote do 3º: {resto}\n"))
o.write(f"TOTAL {n}\n")
print(n)
