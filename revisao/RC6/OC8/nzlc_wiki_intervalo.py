# RC6 / OC8: nzl-copa, data da Wikipédia com intervalo ("23/24 June", "10/11 May 2014", "8–9 May"): o pacote ficou com qual
# data? D-228: sem data + "data entre ...". Só leitura. python -I revisao/RC6/OC8/nzlc_wiki_intervalo.py
import csv, re, io, subprocess
from collections import Counter, defaultdict
W = "data/coleta/nzl-copa/wikipedia"
cache = {}
def wiki(ano):
    if ano not in cache:
        try: cache[ano] = open(f"{W}/{ano}.wiki", encoding="utf-8").read().split("\n")
        except FileNotFoundError: cache[ano] = None
    return cache[ano]
def data_box(ls, n):
    for k in range(n - 1, min(n + 25, len(ls))):
        m = re.match(r"\s*\|\s*date\s*=\s*(.*)$", ls[k])
        if m: return m.group(1).strip()
        if k > n and ls[k].strip().startswith("{{"): break
    return None
INTERV = re.compile(r"\d{1,2}\s*(?:/|–|-|&|and|or)\s*\d{1,2}\s+[A-Z][a-z]+|[A-Z][a-z]+\s+\d{1,2}\s*(?:/|–|-|&|and|or)\s*\d{1,2}|\d{1,2}\s+[A-Z][a-z]+\s*(?:/|–|-)\s*\d{1,2}\s+[A-Z][a-z]+")
def ler(rev=None):
    c = "data/coleta/nzl-copa/pacote/partidas.csv"
    t = subprocess.run(["git","show",f"{rev}:{c}"],capture_output=True).stdout.decode("utf-8-sig") if rev else open(c,encoding="utf-8-sig").read()
    return list(csv.DictReader(io.StringIO(t)))
ps = ler()
cont = Counter(); ex = defaultdict(list)
for p in ps:
    ref = next((r for r in p["fonte_id"].split("|") if r.startswith("wikipedia:")), None)
    if not ref: continue
    _, ano, n = ref.split(":")
    ls = wiki(ano)
    if not ls: continue
    d = data_box(ls, int(n))
    if not d or not INTERV.search(d): continue
    k = ("com data" if p["data"] else "sem data") + (" + 'data entre'" if "data entre" in p["observacao"] else " sem nota") + (" ('data da RSSSF')" if "data da RSSSF" in p["observacao"] else "")
    cont[k] += 1
    ex[k].append(f"{p['temporada']} {p['id']} {p['fase']}: {p['data'] or '-'} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | wiki '{d}' | obs {p['observacao'][:80]!r}")
L = [f"nzl-copa, jogos cuja caixa da Wikipédia tem intervalo de datas: {dict(cont)}"]
for k in sorted(ex):
    L.append(f"== {k}: {len(ex[k])}; por edição {dict(sorted(Counter(e[:4] for e in ex[k]).items()))}")
    L += ["   " + e for e in ex[k][:30]]
open("revisao/RC6/OC8/nzlc_wiki_intervalo_saida.txt", "w", encoding="utf-8").write("\n".join(L))
print("\n".join(L))
