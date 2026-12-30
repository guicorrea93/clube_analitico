"""BR27: nas edições em que a ordem vem da classificação final da página (RC5-490, fonte "do 3º para baixo"), os clubes que
caíram 4 ou mais lugares contra o f0a64d701 (o que a revisão viu) e o alcance de cada um (fase de maior ORDEM jogada).
Saída: pagina_empurrou.txt."""
import ast, csv, io, re, subprocess
from collections import defaultdict
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
def git(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else ""
def tab(rev, c): return list(csv.DictReader(io.StringIO(git(rev, c))))
def literal(src, nome):
    m = re.search(rf"^{nome}\s*(?::[^=]*)?=\s*", src, re.M)
    i = m.end(); depth = 0
    for j in range(i, len(src)):
        if src[j] in "{[(": depth += 1
        elif src[j] in "}])":
            depth -= 1
            if depth == 0: break
    return ast.literal_eval(re.sub(r"#[^\n]*", "", src[i:j + 1]))
out = open("revisao/RC6/BR27/pagina_empurrou.txt", "w", encoding="utf-8")
tot = 0
for uf in UFS:
    s = f"bra-{uf}-1"
    src = git("8e11eb4a8", f"coleta/{s}/importar.py")
    ORDEM, TURNO, FORA = literal(src, "ORDEM"), literal(src, "TURNO_ALCANCE"), literal(src, "FORA_DO_ALCANCE")
    def of(f): return 0 if f in FORA else TURNO.get(f, ORDEM.get(f, 0))
    alc = defaultdict(lambda: defaultdict(float))
    for p in tab("8e11eb4a8", f"data/coleta/{s}/pacote/partidas.csv"):
        for c in (p["mandante"], p["visitante"]):
            alc[p["temporada"]][c] = max(alc[p["temporada"]][c], of(p["fase"]))
    n, f = defaultdict(list), defaultdict(list)
    for l in tab("8e11eb4a8", f"data/coleta/{s}/pacote/classificacao_final.csv"): n[l["temporada"]].append(l)
    for l in tab("f0a64d701", f"data/coleta/{s}/pacote/classificacao_final.csv"): f[l["temporada"]].append(l)
    for t, ls in n.items():
        if not any("do 3º para baixo" in l["fonte"] for l in ls): continue
        pf = {l["clube"]: int(l["posicao"]) for l in f.get(t, [])}
        for l in ls:
            p = int(l["posicao"]); q = pf.get(l["clube"])
            if q and p - q >= 4:
                tot += 1
                # quem está acima dele com alcance menor
                menores = [x["clube"] for x in ls if int(x["posicao"]) < p and alc[t][x["clube"]] < alc[t][l["clube"]]]
                out.write(f"{s} {t}: {l['clube']} {q}º -> {p}º (de {len(ls)}; alcance {alc[t][l['clube']]}){' ACIMA COM ALCANCE MENOR: ' + ', '.join(menores[:6]) if menores else ''}\n")
out.write(f"TOTAL {tot}\n")
out.close()
print(tot)
