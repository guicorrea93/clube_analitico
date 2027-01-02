"""BR31: as edições que saíram da tabela da página (8e11eb4a8 -> 596e7d9d7): a ordem de 8e11 (a da página) contra a de
596e (e a do site), e a que id do parecer cada uma pertence. Saída: saidas_pag.txt"""
import csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
BASE = {uf: "f0a64d701" for uf in "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()}
for uf in "am ba ma mg pa rs sc se".split():
    BASE[uf] = "6121ddd97"
BASE["rn"] = "dfd9b513"
IDS = {"RC5-517": "ac1996 al1987 al1997 am1996 go1997 go2000 ma2002 mg1954 pe2003 pr1938 pr1941 pr1992 pr1998 rj1996 rj2002 rs1988 rs1990 sc1997 se1987 se2004 pa2021 rn1974 rj2022",
       "RC5-518": "go1996 go2004 go2007 mg1984 ms2009 rj2007 ro1992 sc1973",
       "RC5-519": "ms1980 ma1986 mg1980 mg1987 mg1993",
       "D-296": "ba2011 ba2013 ce2013 ma2013 pa2010 pa2011 pe2013",
       "RC5-490 (as 11 de 8e11)": "ce1994 ro1975 pi1961 ce2004 go1959 ma1986 mg1952 pa2008 al2007 am2006 rj2012",
       "RC5-437/482": "se1945 se1953 se1956 se1958 se1954"}
dono = {}
for k, v in IDS.items():
    for e in v.split():
        dono.setdefault(e, []).append(k)


def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


def ordem(rev, uf):
    d = defaultdict(list)
    for l in show(rev, f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv"):
        d[l["temporada"]].append((int(l["posicao"]), l["clube"], l["situacao"]))
    return {t: [c for _, c, _ in sorted(v)] for t, v in d.items()}, {t: {c: s for _, c, s in v} for t, v in d.items()}


r = list(csv.DictReader(open("revisao/RC6/BR31/fontes.tsv", encoding="utf-8"), delimiter="\t"))
sai = [x for x in r if x["f_viu"] == "PAG" and x["f_novo"] != "PAG"]
fica = [x for x in r if x["f_viu"] == "PAG" and x["f_novo"] == "PAG"]
o = open("revisao/RC6/BR31/saidas_pag.txt", "w", encoding="utf-8")
cache = {}
for titulo, grupo in (("SAÍRAM da tabela da página", sai), ("FICARAM na tabela da página", fica)):
    o.write(f"##### {titulo}: {len(grupo)}\n")
    for x in grupo:
        uf, t = x["uf"], x["ano"]
        for rev in ("8e11eb4a8", "596e7d9d7", BASE[uf]):
            if (rev, uf) not in cache:
                cache[(rev, uf)] = ordem(rev, uf)
        ov, on, ob = cache[("8e11eb4a8", uf)][0][t], cache[("596e7d9d7", uf)][0][t], cache[(BASE[uf], uf)][0].get(t, [])
        tag = ",".join(dono.get(f"{uf}{t}", ["-"]))
        rel = "novo=8e11" if on == ov else ("novo=site" if on == ob else "novo≠8e11≠site")
        o.write(f"{uf.upper()} {t} [{tag}] {x['f_novo']} {rel}; 3º site {x['terc_site']} 8e11 {x['terc_viu']} novo {x['terc_novo']}\n")
        if on != ov:
            o.write(f"   8e11: {ov}\n   novo: {on}\n")
        if on != ob and on != ov:
            o.write(f"   site: {ob}\n")
o.close()
