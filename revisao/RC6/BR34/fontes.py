"""BR34 (02/01/2027; cópia do BR31/fontes.py com NOVO=518a58421, VIU=596e7d9d7): a tabela final da página (RC5-517 a 521, 490) no pacote 596e7d9d7.
Por edição dos 27 estaduais: a fonte da ordem, campeão, vice, 3º e rebaixados no site (base por liga), em 8e11eb4a8 (o
que a revisão viu) e em 596e7d9d7. Lista: as edições com a fonte "do 3º para baixo" (antes/agora), as que entraram e
saíram, e todo 3º e todo conjunto de rebaixados que muda contra o site, com a fonte da ordem.
Saída: fontes.txt e fontes.tsv"""
import csv, io, subprocess
from collections import defaultdict
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
NOVO, VIU = "518a58421", "596e7d9d7"
BASE = {uf: "f0a64d701" for uf in UFS}
for uf in "am ba ma mg pa rs sc se".split():
    BASE[uf] = "6121ddd97"
BASE["rn"] = "dfd9b513"
NAC = ["bra-sp-2", "bra-serie-c", "bra-serie-d", "bra-copa-do-brasil"]
for x in NAC:
    BASE[x] = "f0a64d701"
PAG = "RSSSF (classificação final publicada, do 3º para baixo)"
GER = "RSSSF (classificação geral publicada)"


def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


def ed(rows):
    d = defaultdict(list)
    for l in rows:
        d[l["temporada"]].append(l)
    out = {}
    for t, ls in d.items():
        ls.sort(key=lambda l: int(l["posicao"]))
        top = [l["clube"] for l in ls if l["situacao"] in ("campeao", "vice", "co-campeao", "cocampeao")]
        camp = [l["clube"] for l in ls if l["situacao"] == "campeao"]
        vice = [l["clube"] for l in ls if l["situacao"] == "vice"]
        terc = next((l["clube"] for l in ls if l["clube"] not in top), None)
        reb = sorted(l["clube"] for l in ls if "rebaix" in l["situacao"])
        out[t] = dict(fonte=ls[0]["fonte"], camp=camp, vice=vice, terc=terc, reb=reb, ordem=[l["clube"] for l in ls],
                      sit={l["clube"]: l["situacao"] for l in ls})
    return out


def curta(f):
    return "PAG" if f == PAG else "GER" if f == GER else "CALC" if f.startswith("calculada") else f[:20]


o = open("revisao/RC6/BR34/fontes.txt", "w", encoding="utf-8")
tsv = open("revisao/RC6/BR34/fontes.tsv", "w", encoding="utf-8")
tsv.write("uf\tano\tf_site\tf_viu\tf_novo\tterc_site\tterc_viu\tterc_novo\treb_site\treb_novo\tcv_ok\n")
tot = defaultdict(int)
for uf in UFS + NAC:
    s = uf if uf in NAC else f"bra-{uf}-1"
    c = f"data/coleta/{s}/pacote/classificacao_final.csv"
    b, v, n = ed(show(BASE[uf], c)), ed(show(VIU, c)), ed(show(NOVO, c))
    for t in sorted(set(b) | set(n)):
        eb, ev, en = b.get(t), v.get(t), n.get(t)
        if not en or not eb:
            o.write(f"!! {uf.upper()} {t}: edição só em {'site' if eb else 'novo'}\n"); continue
        ev = ev or eb
        cv = (eb["camp"], eb["vice"]) == (en["camp"], en["vice"])
        if not cv:
            tot["CAMPEÃO/VICE MUDA"] += 1
        fb, fv, fn = curta(eb["fonte"]), curta(ev["fonte"]), curta(en["fonte"])
        tot[f"novo {fn}"] += 1
        if fv == "PAG" and fn != "PAG":
            tot["saiu da PAG (8e11->596e)"] += 1
        if fn == "PAG" and fv != "PAG":
            tot["entrou na PAG (8e11->596e)"] += 1
        m3 = eb["terc"] != en["terc"]
        mr = eb["reb"] != en["reb"]
        if m3:
            tot["3º muda contra o site"] += 1
        if mr:
            tot["rebaixados mudam contra o site"] += 1
        ordem_m = eb["ordem"] != en["ordem"]
        if ordem_m:
            tot["ordem muda contra o site"] += 1
        if m3 or mr or not cv or fv != fn or fb != fn or (fn == "PAG" and ordem_m):
            o.write(f"{uf.upper()} {t}: fonte site/viu/novo {fb}/{fv}/{fn}; 3º {eb['terc']} | {ev['terc']} | {en['terc']}"
                    f"{' (3º MUDA)' if m3 else ''}; reb site {eb['reb']} novo {en['reb']}{' (REB MUDA)' if mr else ''}"
                    f"{'' if cv else ' CAMPEÃO/VICE MUDA ' + str((eb['camp'], eb['vice'], en['camp'], en['vice']))}"
                    f"{' ordem≠site' if ordem_m else ''}\n")
        tsv.write("\t".join(map(str, [uf, t, fb, fv, fn, eb["terc"], ev["terc"], en["terc"], ";".join(eb["reb"]),
                                       ";".join(en["reb"]), cv])) + "\n")
o.write(f"TOTAL: {dict(tot)}\n")
print(dict(tot))
