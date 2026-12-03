"""den-1: tabela final do pacote contra a tabela do haslund.info (1. division), temporadas amostradas."""
import re, html, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import pegar
from base import pacote
from casar import casar
import antigos  # aliases do den-1
sys.stdout.reconfigure(encoding="utf-8")
ed, porj, porc = pacote("den-1")
tot = [0, 0]
for t in sys.argv[1:]:
    ano = t if "/" not in t else f"{t[:4]}_{int(t[:4]) + 1}"
    u = f"https://www.haslund.info/10_danmark/30_danmarksturneringen/{ano}/division_1.asp"
    tx = pegar(u)
    tx = re.sub(r"<style.*?</style>", "", tx, flags=re.S)
    x = html.unescape(re.sub(r"<[^>]+>", "|", tx)); x = re.sub(r"\|[\s|]*\|", "|", x)
    seg = x[x.find("|SAMLET|"):x.find("|OVERSIGT|")]
    linhas = re.findall(r"(\d+)\.\|([^|]+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|(\d+)\|[^|]*\|(-?\d+)\|", seg)
    clubes = [c["clube"] for c in porc[t]]
    nomes = [re.sub(r"\s*\((M|O|P)\)", "", l[1]).strip() for l in linhas]
    mp = casar("den-1", set(nomes), clubes)
    cf = {c["clube"]: c for c in porc[t]}
    for l, n in zip(linhas, nomes):
        c = mp.get(n); p = cf.get(c)
        tot[0] += 1
        b = [int(l[0])] + [int(v) for v in l[2:8]] + [int(l[8])]
        a = [int(p["posicao"]), int(p["jogos"]), int(p["vitorias"]), int(p["empates"]), int(p["derrotas"]), int(p["gols_pro"]), int(p["gols_contra"]), int(p["pontos"])] if p else None
        if a != b:
            tot[1] += 1
            print(f"{t} {n} -> {c}: pacote {a} | haslund {b}")
    print(t, len(linhas), "linhas", u)
print("linhas", tot[0], "diferentes", tot[1])
