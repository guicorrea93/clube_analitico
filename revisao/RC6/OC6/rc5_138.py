# RC6/OC6: RC5-138, os 19 jogos (e 12 gols_texto) do achado, pacote atual x 80eeaa61. Só leitura.
import sys
sys.path.insert(0, "revisao/RC6/OC6"); sys.stdout.reconfigure(encoding="utf-8")
from lib import ler, acha, fmt, REV
J = [("tah-1","2001/02","Pirae","Dragon"),("tah-1","2001/02","Dragon","Manu"),("tah-1","2005/06","Temanava","Dragon"),("tah-1","2005/06","Temanava","Central"),
     ("tah-1","2006/07","Pirae","Vairao"),("tah-1","2006/07","V","Manu-Ura"),("tah-1","2006/07","Temanava","Tefana"),("tah-1","2006/07","Manu","Vairao"),
     ("tah-1","2014/15","Central","Dragon"),("ncl-1","2002/03","Koh","Ti"),("ncl-1","2002/03","Magenta","Olympique"),("ncl-1","2011","Hien","Mouli"),
     ("fij-1","2001","Lautoka","Rewa"),("fij-1","2001","Navua","Labasa"),("fij-1","2001","Nasinu","Lautoka"),("fij-1","2001","Lautoka","Navua"),("fij-1","2010","Rewa","Nadi"),("fij-1","2010","Suva","Navua"),
     ("png-1","2013","Welgris","Besta"),("png-1","2013","Oro","Besta")]
for s,t,m,v in J:
    a, d = ler(s), ler(s, rev=REV)
    print(f"== {s} {t} {m} x {v}")
    for p in acha(d,t,m,v): print("  ANTES", fmt(p))
    for p in acha(a,t,m,v): print("  AGORA", fmt(p))
# gol 'Jun' na fij-1 2001
for rev in (REV, None):
    g = [x for x in ler("fij-1","gols",rev) if x["jogador"].strip() in ("Jun","Apr","Dec","Sep","Jan","date?")]
    print("gols com nome de mês", rev or "atual", [(x["partida_id"], x["clube"], x["jogador"]) for x in g])
# gols_texto com texto de data em todo o lote
import re
for s in ["tah-1","ncl-1","fij-1","png-1","cok-1","sam-1","nzl-1","sol-1","van-1"]:
    for rev in (REV, None):
        n = [p for p in ler(s, rev=rev) if re.search(r"date\s*\?|dates unknown|\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b\s*(\]|;|$)", p["gols_texto"])]
        print(s, rev or "atual", len(n), [(p["temporada"], p["mandante"], p["visitante"], p["gols_texto"][:40]) for p in n][:6])
