"""BR20 (29/12): a ordem da classificação final (3º em diante) contra a tabela publicada da última fase de liga da página
(tabelas_publicadas.csv), na base do site (6121ddd97) e no fa589a5a9. Só edições "calculada".
Também: pares dentro da mesma tabela de 1ª fase (mesmo grupo, mesma última fase) fora da ordem da página.
Saída: ordem_x_tabela.txt."""
import csv, io, subprocess, sys
from collections import defaultdict

UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se to".split()


def show(rev, caminho):
    r = subprocess.run(["git", "show", f"{rev}:{caminho}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


def analisa(slug, rev):
    cf = defaultdict(list)
    for l in show(rev, f"data/coleta/{slug}/pacote/classificacao_final.csv"):
        cf[l["temporada"]].append(l)
    tp = defaultdict(lambda: defaultdict(list))
    for l in show(rev, f"data/coleta/{slug}/pacote/tabelas_publicadas.csv"):
        tp[l["temporada"]][(l["fase"], l["grupo"])].append(l)
    datas = defaultdict(dict)   # temporada -> fase -> última data
    ultima_fase = defaultdict(dict)   # temporada -> clube -> fase da última data
    for p in show(rev, f"data/coleta/{slug}/pacote/partidas.csv"):
        t, f, d = p["temporada"], p["fase"], p["data"] or ""
        datas[t][f] = max(datas[t].get(f, ""), d)
    res = {}
    for t, linhas in cf.items():
        if not linhas or not linhas[0]["fonte"].startswith("calculada") or t not in tp:
            continue
        pos = {l["clube"]: int(l["posicao"]) for l in linhas}
        topo = {l["clube"] for l in linhas if l["situacao"] in ("campeao", "vice")}
        tabs = [(k, v) for k, v in tp[t].items() if len(v) >= 3 and k[0] in datas[t]]
        if not tabs:
            continue
        # a última fase de liga = a de data mais tardia
        fmax = max(datas[t][k[0]] for k, _ in tabs)
        ult = [(k, v) for k, v in tabs if datas[t][k[0]] == fmax]
        erros = []
        for k, v in ult:
            v = sorted(v, key=lambda l: int(l["posicao"]))
            cl = [l["clube"] for l in v if l["clube"] in pos and l["clube"] not in topo]
            ordem = sorted(cl, key=lambda c: pos[c])
            if cl != ordem:
                erros.append(f"{k[0]}{'/' + k[1] if k[1] else ''}: página {cl} x pacote {ordem}")
        res[t] = erros
    return res


out = open("revisao/RC6/BR20/ordem_x_tabela.txt", "w", encoding="utf-8")
tot = {"6121ddd97": 0, "fa589a5a9": 0}
n_ed = 0
for uf in UFS:
    slug = f"bra-{uf}-1"
    a = analisa(slug, "6121ddd97")
    b = analisa(slug, "fa589a5a9")
    n_ed += len(b)
    ea = sum(1 for e in a.values() if e)
    eb = sum(1 for e in b.values() if e)
    tot["6121ddd97"] += ea
    tot["fa589a5a9"] += eb
    out.write(f"{slug}: {len(b)} edições calculadas com tabela da última fase; fora da ordem da página: base {ea}, novo {eb}\n")
    for t in sorted(b):
        if b[t] and not a.get(t):
            out.write(f"  PIOROU {t}: {b[t]}\n")
        elif a.get(t) and not b[t]:
            out.write(f"  melhorou {t}\n")
        elif b[t]:
            out.write(f"  igual {t}: {b[t]}\n")
out.write(f"TOTAL: {n_ed} edições; fora da ordem: base {tot['6121ddd97']}, novo {tot['fa589a5a9']}\n")
out.close()
