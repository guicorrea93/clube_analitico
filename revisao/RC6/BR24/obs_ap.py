"""RC5-371: observação das 8 edições da D-194 no AP (f0a64d701) e gols_texto que não são gols."""
import csv, io, subprocess, sys, re
sys.stdout.reconfigure(encoding="utf-8")
def ler(slug, arq, rev="f0a64d701"):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}"], capture_output=True).stdout.decode("utf-8"))))
for r in ler("bra-ap-1", "edicoes.csv"):
    if r["temporada"] in ("1945", "1952", "1960", "1969", "1979", "1981", "1982", "1989"):
        o = r["observacao"]
        print(r["temporada"], r["vice"], "| repete:", o.count("pela Wikipédia e pelo Bola"), "|", o)
for s in ["bra-rr-1", "bra-ro-1", "bra-pi-1", "bra-ac-1", "bra-es-1", "bra-to-1", "bra-ap-1"]:
    for p in ler(s, "partidas.csv"):
        g = p["gols_texto"]
        if g and re.search(r"missing|unknown|result|date|\?\?", g, re.I):
            print(s, p["id"], p["mandante"], p["visitante"], repr(g))
