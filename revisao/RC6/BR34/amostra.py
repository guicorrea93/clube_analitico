"""BR34: as edições com a ordem da tabela da página no 518a58421 (fonte PAG "do 3º para baixo" ou GER "classificação
geral publicada"): a tabela marcada que a regra nova aceita (campeão em 1º; sem soma; depois do último jogo ou com os
jogos da campanha em 80% das linhas; PAG com >= metade dos clubes, GER com todos) contra a ordem do pacote do 3º para
baixo (os que faltam na página vão depois). Marca também a tabela aceita que vem ANTES do último jogo (pela regra dos
80%) e a que não é marcada como final (GER pelo "bate"). Uso: python -B amostra.py <marcadas.jsonl> (saída: amostra.txt)"""
import csv, io, json, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "revisao/RC6/BR31")
from filtro_comum import norm, liga  # noqa
NOVO = "518a58421"
PAG, GER = "RSSSF (classificação final publicada, do 3º para baixo)", "RSSSF (classificação geral publicada)"


def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


cache, tot = {}, defaultdict(int)
o = open("revisao/RC6/BR34/amostra.txt", "w", encoding="utf-8")
for linha in open(sys.argv[1], encoding="utf-8"):
    d = json.loads(linha)
    if "erro" in d:
        continue
    uf, t = d["uf"], d["t"]
    if uf not in cache:
        cf, nf = defaultdict(list), defaultdict(dict)
        for l in show(NOVO, f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv"):
            cf[l["temporada"]].append(l)
        for l in show(NOVO, f"data/coleta/bra-{uf}-1/pacote/tabelas_publicadas.csv"):
            nf[l["temporada"]][norm(l.get("nome_fonte", ""))] = l["clube"]
        cache[uf] = (cf, nf)
    cf, nf = cache[uf]
    ls = sorted(cf.get(t, []), key=lambda l: int(l["posicao"]))
    if not ls or ls[0]["fonte"] not in (PAG, GER):
        continue
    f = "PAG" if ls[0]["fonte"] == PAG else "GER"
    clubes = [l["clube"] for l in ls]
    J = {l["clube"]: int(l["jogos"]) for l in ls}
    top = [l["clube"] for l in ls if l["situacao"] in ("campeao", "vice", "co-campeao", "cocampeao")]
    camp = next((l["clube"] for l in ls if l["situacao"] == "campeao"), None)
    boas = []
    for tb in d["tabs"]:
        if tb["soma"] or tb["n"] < (0.5 if f == "PAG" else 1) * len(clubes):
            continue
        lig = [liga(n, clubes, nf.get(t, {})) for n in tb["nomes"]]
        if lig[:1] != [camp]:
            continue
        jogos = sum(1 for c, num in zip(lig, tb["num"]) if c and J.get(c) == num[0])
        depois = tb["linha"] > d["ultimo_jogo"]
        if f == "PAG" and not tb["cf"]:
            continue
        if tb["cf"] and not (depois or jogos >= 0.8 * tb["n"]):
            continue
        boas.append((tb, lig, depois, jogos))
    tot[f"edições {f}"] += 1
    if not boas:
        o.write(f"?? {uf.upper()} {t} ({f}): nenhuma tabela passa (ligação aproximada)\n"); continue
    tb, lig, depois, jogos = boas[-1]
    pag = [c for c in lig if c and c not in top]
    resto = [c for c in clubes if c not in top]
    ok = resto[:len(pag)] == pag
    tot[f"{f} ordem = página: {ok}"] += 1
    if not depois:
        tot[f"{f} tabela antes do último jogo"] += 1
    o.write(f"{'' if ok else 'DIFERE '}{'ANTES ' if not depois else ''}{uf.upper()} {t} ({f}): linha {tb['linha']} "
            f"(último jogo {d['ultimo_jogo']}; {tb['n']} de {len(clubes)} clubes; jogos iguais {jogos}) cf={tb['cf']} "
            f"fase={tb['fase'][:40]!r} título={tb['titulo'][:30]!r}\n")
    if not ok:
        o.write(f"   página do 3º: {[n for n, c in zip(tb['nomes'], lig) if c not in top]}\n   pacote do 3º: {resto}\n")
o.write(f"TOTAL {dict(tot)}\n")
print(dict(tot))
