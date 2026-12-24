# RC6/OC6: RC5-139 (notas de 2 linhas), as varreduras do OC2 no pacote atual x 80eeaa61 e os jogos citados. Só leitura.
import re, sys
sys.path.insert(0, "revisao/RC6/OC6"); sys.stdout.reconfigure(encoding="utf-8")
from lib import ler, acha, fmt, REV
LIGAS = ["nzl-1", "tah-1", "ncl-1", "fij-1", "png-1", "sol-1", "van-1", "cok-1", "sam-1"]
def suspeito(p):
    o, g = p["observacao"], p["gols_texto"]
    m = []
    if o.count("]") > o.count("[") or o.count("[") > o.count("]"): m.append("obs com colchete sem par")
    if re.search(r"[,;]\s*$|\b(because|fielded|due|after|to|of|and|used|but)\s*$", o): m.append("obs truncada")
    if re.search(r"originally|awarded|fielded|ineligible|postpon|abandon|\]", g): m.append("texto de nota em gols_texto")
    if re.search(r"^(of|ineligible|player|an |the |Southern|result stood)", o.split("; ")[0] if o else ""): m.append("obs começa no meio")
    return m
for rev in (REV, None):
    tot = 0
    for s in LIGAS:
        for p in ler(s, rev=rev):
            m = suspeito(p)
            if m:
                tot += 1
                if rev is None: print(f"  {s} {p['temporada']} {fmt(p)} | {', '.join(m)}")
    print("TOTAL suspeitos", rev or "atual", tot)
J = [("nzl-1","2017/18","Canterbury","Hawke"),("nzl-1","2018/19","Wellington Phoenix","Hawke"),("nzl-1","2019/20","Hawke","Auckland City"),
     ("fij-1","2003","Nadroga","Tavua"),("fij-1","2006","Nasinu","Nadi"),("ncl-1","2011","Mont-Dore","Magenta"),("ncl-1","2023","Tiga","Horizon"),
     ("fij-1","2010","Ba","Nasinu"),("fij-1","2010","Rewa","Nadi")]
for s,t,m,v in J:
    print(f"== {s} {t} {m} x {v}")
    for p in acha(ler(s, rev=REV),t,m,v): print("  ANTES", fmt(p))
    for p in acha(ler(s),t,m,v): print("  AGORA", fmt(p))
