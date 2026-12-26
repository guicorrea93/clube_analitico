"""OC9: lixo e grafias nos nomes dos autores da FTF (tah-1, tah-2, tah-copa) e grafias FTF x RSSSF."""
import csv, re, sys, unicodedata
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
def ch(n): return re.sub(r"[^a-z]","",unicodedata.normalize("NFKD",n).encode("ascii","ignore").decode().lower())
for slug in ["tah-1","tah-2","tah-copa"]:
    g=list(csv.DictReader(open(f"data/coleta/{slug}/pacote/gols.csv",encoding="utf-8")))
    f=[x for x in g if x["fonte"]=="FTF"]; r=[x for x in g if x["fonte"]!="FTF"]
    nomes=Counter(x["jogador"] for x in f)
    ruins=[n for n in nomes if re.search(r"[0-9()\[\]]|  |^\s|\s$| - |\s-|-\s", n) or re.search(r"\b(pen|og|csc|p)\b", n, re.I) or len(n)<4 or " " not in n or re.match(r"^[a-z]", n) or re.search(r"\b[a-z]{2,}\b", n.split(" ",1)[-1] if False else "")]
    print("==",slug,"nomes distintos",len(nomes),"gols",len(f),"suspeitos",len(ruins))
    for n in sorted(ruins): print("   ",repr(n),nomes[n])
    # partes minúsculas depois de hífen ("Jean-michel")
    hif=[n for n in nomes if re.search(r"-[a-z]", n)]
    print("   com hífen + minúscula:",len(hif),sorted(hif)[:15])
    d=defaultdict(set)
    for n in nomes: d[ch(n)].add(n)
    for k,v in d.items():
        if len(v)>1: print("   GRAFIAS (mesmas letras)",v)
    # mesmo sobrenome + 1º nome igual, nomes do meio diferentes
    por=defaultdict(set)
    for n in nomes:
        p=n.split(); por[(ch(p[0]),ch(p[-1]))].add(n)
    for k,v in por.items():
        if len(v)>1: print("   GRAFIAS (1º e último iguais)",sorted(v))
    rn=Counter(x["jogador"] for x in r)
    if rn:
        # RSSSF x FTF: mesma pessoa? pelo último sobrenome + inicial
        fk=defaultdict(set)
        for n in nomes: p=n.split(); fk[(ch(p[-1]))].add(n)
        print("   RSSSF nomes distintos",len(rn))
