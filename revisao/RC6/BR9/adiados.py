"""BR9: jogos cuja observação diz 'adiado para DD/MM' (ou traz só uma data 'Mon DD' da página) e cuja data no pacote
é outra; compara com o pacote de cbd8bd23. Saída: adiados_saida.txt"""
import csv, io, re, subprocess, collections
MES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
out = []
for uf in ["sp", "rj", "mg", "rs", "pr", "sc", "ba", "pe", "ce", "go", "pa", "am", "al", "mt"]:
    slug = f"bra-{uf}-1"
    base = subprocess.run(["git", "show", f"cbd8bd23:data/coleta/{slug}/pacote/partidas.csv"], capture_output=True).stdout.decode()
    b = {}
    for p in csv.DictReader(io.StringIO(base)):
        b.setdefault((p["temporada"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"]), []).append(p["data"])
    n = collections.Counter()
    for p in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
        ob = p["observacao"]; d = p["data"]
        alvo = None
        m = re.search(r"adiad[oa] para (\d\d)/(\d\d)", ob)
        if m:
            alvo = (int(m.group(2)), int(m.group(1)))
        m2 = re.fullmatch(r"\s*([A-Z][a-z]{2})\s?(\d{1,2})\s*", ob)
        if m2 and m2.group(1).lower() in MES:
            alvo = (MES[m2.group(1).lower()], int(m2.group(2)))
        if not alvo or not d:
            continue
        if (int(d[5:7]), int(d[8:10])) == alvo:
            n["ok"] += 1
            continue
        velho = b.get((p["temporada"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"]), [])
        bateu_antes = any(v and (int(v[5:7]), int(v[8:10])) == alvo for v in velho)
        n["diferente" + ("_era_certo" if bateu_antes else "")] += 1
        out.append(f"{slug} {p['temporada']} [{p['fase']}] {d} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | obs {ob[:60]!r} | antes {velho}{'  <<< REGRESSÃO' if bateu_antes else ''}")
    print(slug, dict(n))
open("revisao/RC6/BR9/adiados_saida.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
