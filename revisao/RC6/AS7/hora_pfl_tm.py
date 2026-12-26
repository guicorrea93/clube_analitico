"""RC6/AS7: hora de início do pfl.uz (data/coleta/uzb-1/pfl/<ano>.json, UTC) x horário do calendário do transfermarkt
(data/cache/tm-uzb-1/<ano-1>.html, hora da Europa Central), 2018 a 2026. Fonte independente das páginas da Wikipédia en.
Uso: python -I revisao/RC6/AS7/hora_pfl_tm.py (da raiz)."""
import json, re, html, sys, datetime as dt
from zoneinfo import ZoneInfo
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
CET = ZoneInfo("Europe/Berlin"); UZT = dt.timezone(dt.timedelta(hours=5))
def norm(s):
    s = s.lower()
    for a, b in (("'", ""), ("ʻ", ""), ("’", ""), ("fk ", ""), ("fc ", "")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z]", "", s)[:4]
out = []; tot = Counter()
for ano in range(2018, 2027):
    try:
        t = open(f"data/cache/tm-uzb-1/{ano-1}.html", encoding="utf-8", errors="replace").read()
    except FileNotFoundError:
        out.append(f"{ano}: sem página do transfermarkt"); continue
    s = re.sub(r"<[^>]+>", " ", t); s = re.sub(r"\s+", " ", html.unescape(s))
    # linhas: [Dia dd/mm/yy] [h:mm AM|PM] [h:mm] (pos.) Casa g:g Fora (pos.)
    toks = re.finditer(r"(?:(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun) (\d\d)/(\d\d)/(\d\d) )?(?:(\d{1,2}):(\d\d) (AM|PM) )?(?:(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun) \d\d/\d\d/\d\d )?(?:\d{1,2}:\d\d (?:AM|PM) )?(?:\(\d+\.\) )?([A-Z][\w'’\.\- ]+?) (\d+):(\d+) ([A-Z][\w'’\.\- ]+?)(?= \(\d+\.\)| (?:Mon|Tue|Wed|Thu|Fri|Sat|Sun) | \d{1,2}:\d\d | \d+\.Matchday|$| [A-Z])", s)
    jogos = []; data = None; hora = None
    for m in toks:
        if m.group(1): data = dt.date(2000 + int(m.group(3)), int(m.group(2)), int(m.group(1)))
        if m.group(4):
            h = int(m.group(4)) % 12 + (12 if m.group(6) == "PM" else 0); hora = (h, int(m.group(5)))
        if data and hora:
            jogos.append((data, hora, norm(m.group(7)), norm(m.group(10)), int(m.group(8)), int(m.group(9))))
    pfl = json.load(open(f"data/coleta/uzb-1/pfl/{ano}.json", encoding="utf-8"))
    idx = {}
    for e in pfl:
        if not e.get("inicio_utc"): continue
        u = dt.datetime.fromisoformat(e["inicio_utc"].replace("Z", "+00:00"))
        idx.setdefault((u.astimezone(UZT).date(), e["gm"], e["gv"]), []).append((u, norm(e["m"]), norm(e["v"]), norm(e["m_time"] or ""), e))
    c = Counter(); difs = Counter(); ex = []
    for d, (h, mi), hm, av, gm, gv in jogos:
        cand = idx.get((d, gm, gv), [])
        if len(cand) > 1:
            cand = [x for x in cand if hm in (x[1], x[3]) or av == x[2]] or cand
        if len(cand) != 1: c["sem par"] += 1; continue
        u, *_ , e = cand[0]
        tmu = dt.datetime(d.year, d.month, d.day, h, mi, tzinfo=CET).astimezone(dt.timezone.utc)
        loc = u.astimezone(UZT)
        diff = round((u.replace(second=0) - tmu).total_seconds() / 60)
        if not (12 <= loc.hour <= 23): c["pfl fora de 12-23 (lançamento)"] += 1; continue
        if diff == 0: c["igual"] += 1
        else:
            c["diferente"] += 1; difs[diff] += 1
            if len(ex) < 8: ex.append(f"{d} {e['m']} {gm}-{gv} {e['v']}: pfl {loc:%H:%M} UZT, tm {h:02d}:{mi:02d} CET -> {tmu.astimezone(UZT):%H:%M} UZT")
    tot.update(c)
    out.append(f"{ano}: tm {len(jogos)} jogos lidos; pfl {len(pfl)}; {dict(c)}; diferenças (min): {difs.most_common(6)}")
    out += ["   " + x for x in ex]
out.append(f"TOTAL: {dict(tot)}; igual {tot['igual']/(tot['igual']+tot['diferente']):.1%} dos casados com hora válida")
open("revisao/RC6/AS7/hora_pfl_tm.txt", "w", encoding="utf-8").write("\n".join(out)); print("\n".join(out))
