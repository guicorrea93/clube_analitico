"""IR2: linhas 'falta' da CONMEBOL (fora BRA) x edições dos pacotes do país com nome parecido e ano no intervalo."""
import csv, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carregar import ordem, comp, REPO
O = ordem("e7eb66540"); B = comp("e7eb66540")
def norm(s): return unicodedata.normalize("NFKD", s.lower()).encode("ascii","ignore").decode()
STOP = set("de la del el los las y fútbol futbol football liga division primera segunda tercera copa torneo campeonato nacional asociacion a b c of the en".split())
pac = {}
for s in os.listdir(os.path.join(REPO,"data","coleta")):
    p = os.path.join(REPO,"data","coleta",s,"pacote","edicoes.csv")
    if os.path.exists(p) and s.split("-")[0] in {"arg","bol","chi","col","ecu","par","per","uru","ven","conmebol"}:
        with open(p, encoding="utf-8") as f: pac[s] = list(csv.DictReader(f))
def anos(r):
    try: a = int(r["inicio"])
    except: return None
    b = 2026 if r["fim"] in ("atual","") else int(r["fim"]) if r["fim"].isdigit() else a
    return a, b
for i, o in O.items():
    if o["conf"]!="CONMEBOL" or o["pais"]=="BRA" or o["coleta"]!="falta": continue
    if o["marca"]=="conjunto": continue
    iv = anos(o)
    toks = [t for t in re.findall(r"[a-z]{4,}", norm(o["nome"])) if t not in STOP]
    for s, eds in pac.items():
        if not s.startswith(o["pais"].lower()) : continue
        hits = []
        for e in eds:
            try: y = int(e["ano_inicio"])
            except: continue
            if iv and not (iv[0] <= y <= iv[1]): continue
            txt = norm(e["nome_oficial"] + " " + e.get("observacao",""))
            if toks and any(t in txt for t in toks): hits.append(e["temporada"])
        if hits: print(i, "|", o["nome"], o["inicio"], o["fim"], "->", s, len(hits), hits[:8])
