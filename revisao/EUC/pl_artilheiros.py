"""pol-1: artilheiro de cada temporada (Wikipédia polonesa, lista de medalhistas: gols e nome) x artilheiros do pacote."""
import csv, re, unicodedata
from collections import defaultdict
w = open("revisao/EUC/pl_mp.txt", encoding="utf-8").read()
w = w[w.find("== Mistrzowie i pozostali"): w.find("== Statystyka")]
def norm(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
src = {}
for l in w.split("\n"):
    if not l.startswith("{{Rozgrywki statystyki |1 |"): continue
    l = re.sub(r"<ref[^>]*?/>|<ref[^>]*>.*?</ref>|\{\{u\|[^}]*\}\}", "", l)
    txt = l[len("{{Rozgrywki statystyki |1 |"):-2]
    campos, buf, prof = [], "", 0
    for ch in txt:
        if ch in "[{": prof += 1
        if ch in "]}": prof -= 1
        if ch == "|" and prof == 0: campos.append(buf.strip()); buf = ""
        else: buf += ch
    campos.append(buf.strip())
    if len(campos) < 10 or not campos[8].strip().isdigit(): continue
    t = re.sub(r"\[\[[^\]|]*\|([^\]]+)\]\]", r"\1", campos[0])
    if "Puchar" in campos[0]: continue
    t = t.replace("/19", "/").replace("/20", "/")
    nomes = [re.sub(r"\|.*", "", x) for x in re.findall(r"\]\]\s*\[\[([^\]]+)\]\]", campos[9])]
    src[t] = (int(campos[8]), [n.split(" (")[0] for n in nomes])
pk = defaultdict(list)
for r in csv.DictReader(open("data/coleta/pol-1/pacote/artilheiros.csv", encoding="utf-8")):
    pk[r["temporada"]].append((r["jogador"], int(r["gols"]) if r["gols"] else None))
ok = 0
for t, (g, ns) in src.items():
    p = pk.get(t, [])
    gols_ok = any(x[1] == g for x in p)
    nome_ok = all(any(norm(n).split()[-1] in norm(x[0]) for x in p) for n in ns)
    if gols_ok and nome_ok: ok += 1
    else: print("DIF", t, "pl:", g, ns, "| pacote:", p)
print("temporadas pl", len(src), "ok", ok)
