"""RC5-270: ajustes de pontos (classificacao_final.ajuste_pontos) por estadual: antes (6121ddd97^ e dfd9b513) x agora."""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
def ler(commit, slug):
    try:
        t = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/classificacao_final.csv"],
                           capture_output=True, check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return None
    d = {}
    for r in csv.DictReader(io.StringIO(t)):
        d[(r["temporada"], r["clube"])] = r
    return d
for base in ("6121ddd97^", "dfd9b513"):
    print(f"=== {base} -> 6121ddd97 ===")
    for uf in UFS:
        slug = f"bra-{uf}-1"
        a, b = ler(base, slug), ler("6121ddd97", slug)
        if a is None or b is None: continue
        for k in sorted(set(a) | set(b)):
            ra, rb = a.get(k), b.get(k)
            aa = int(ra["ajuste_pontos"] or 0) if ra else None
            ab = int(rb["ajuste_pontos"] or 0) if rb else None
            if aa != ab and (aa or ab):
                print(f"{uf} {k[0]} {k[1]}: ajuste {aa} -> {ab}; pos {ra and ra['posicao']} -> {rb and rb['posicao']}; pts {ra and ra['pontos']} -> {rb and rb['pontos']}")
