"""RC5/CC1 - CAN1-007: datas da CPL 2026 no pacote x páginas de temporada dos clubes na Wikipédia en (3ª fonte, data local).
Cache: data/cache/revisao/RC5/CC1/en_2026_*.wikitext. Só leitura."""
import re, sys, glob, os, csv, datetime
sys.stdout.reconfigure(encoding="utf-8")
MES = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September",
                                    "October", "November", "December"], 1)}
NOMES = {"HFX Wanderers FC": "HFX Wanderers", "FC Supra": "FC Supra du Québec"}
pa = [p for p in csv.DictReader(open("data/coleta/can-1/pacote/partidas.csv", encoding="utf-8")) if p["temporada"] == "2026"]
vistos = set(); igual = 0; dif = []
for f in glob.glob("data/cache/revisao/RC5/CC1/en_2026_*.wikitext"):
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"\{\{\s*[Ff]ootball ?box(?:\s+collapsible)?(.*?)\n\}\}", t, re.S):
        b = m.group(1)
        g = lambda k: (re.search(r"\|\s*" + k + r"\s*=\s*([^\n]*)", b) or [None, ""])[1].strip()
        lim = lambda s: NOMES.get(re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s).strip(), re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s).strip())
        d = g("date"); a, b2 = lim(g("team1")), lim(g("team2"))
        mm = re.search(r"(\d{1,2}) ([A-Z][a-z]+)|([A-Z][a-z]+) (\d{1,2})", d)
        if not mm: continue
        dia, mes = (mm.group(1), mm.group(2)) if mm.group(1) else (mm.group(4), mm.group(3))
        if mes not in MES: continue
        dw = datetime.date(2026, MES[mes], int(dia))
        c = [p for p in pa if p["mandante"] == a and p["visitante"] == b2 and p["data"] and abs((datetime.date.fromisoformat(p["data"]) - dw).days) <= 3]
        if not c: continue
        p = c[0]
        if p["id"] in vistos: continue
        vistos.add(p["id"])
        if p["data"] == dw.isoformat(): igual += 1
        else: dif.append((p["id"], a, b2, "pacote", p["data"], "wiki", dw.isoformat()))
print(f"CPL 2026: jogos casados com as páginas de clube {len(vistos)}; data igual {igual}; diferente {len(dif)}")
for x in sorted(dif): print("  ", x)
