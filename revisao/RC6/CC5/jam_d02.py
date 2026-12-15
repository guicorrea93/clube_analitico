# RC6/CC5: jam-1 2000/01-2012/13: J da classificação x jogos do pacote (com e sem as fases "Desempate"), e fontes "+ jogos"
import csv, io, subprocess, collections
def ler(arq, rev=None):
    p = f"data/coleta/jam-1/pacote/{arq}.csv"
    t = subprocess.run(["git", "show", f"{rev}:{p}"], capture_output=True).stdout.decode("utf-8") if rev else open(p, encoding="utf-8").read()
    return list(csv.DictReader(io.StringIO(t)))
for rev in ("773deb0b", None):
    print("=====", rev or "atual")
    cl = ler("classificacao_final", rev); ps = ler("partidas", rev)
    j_all = collections.Counter(); j_sem = collections.Counter()
    for p in ps:
        for c in (p["mandante"], p["visitante"]):
            j_all[(p["temporada"], c)] += 1
            if not p["fase"].startswith("Desempate"):
                j_sem[(p["temporada"], c)] += 1
    for c in cl:
        k = (c["temporada"], c["clube"])
        if "+ jogos" in c["fonte"] or (c["jogos"] and int(c["jogos"]) > j_sem[k]):
            print(c["temporada"], c["posicao"], c["clube"], "J", c["jogos"], "P", c["pontos"], "| jogos no pacote", j_all[k], "sem Desempate", j_sem[k], "|", c["fonte"])
