"""Revisão PER2/PER3: calendário do transfermarkt (fonte que a coleta não usou) x pacote. saison_id N = temporada N+1.
O transfermarkt grava a hora da Europa: jogo da noite no Peru cai no dia seguinte (+1 dia = mesma data local).
Casa os clubes pelo nome normalizado (o mapa automático sai no relatório para conferir).
Uso (na raiz): python -I revisao/PER2/tm_x_pacote.py per-2 2015 data/cache/revisao/PER2/tm_PER2_2014.html"""
import csv, datetime as dt, html, re, sys, unicodedata
from difflib import SequenceMatcher
sys.stdout.reconfigure(encoding="utf-8")
slug, ANO, ARQ = sys.argv[1], sys.argv[2], sys.argv[3]
t = open(ARQ, encoding="utf-8", errors="replace").read()
linhas, data = [], None
for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
    d = re.search(r"datum/(\d{4}-\d\d-\d\d)", tr)
    if d: data = d.group(1)
    m = re.search(r'hauptlink">(?:<span[^>]*>[^<]*</span>(?:&nbsp;)*)?<a title="([^"]+)".*?class="ergebnis-link"[^>]*>([^<]+)</a>.*?<a title="([^"]+)"', tr, re.S)
    if m:
        g = re.match(r"(\d+):(\d+)", m.group(2).strip())
        linhas.append((data, html.unescape(m.group(1)), html.unescape(m.group(3)), (int(g.group(1)), int(g.group(2))) if g else m.group(2).strip()))
P = [r for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")) if r["temporada"] == ANO]
clubes = sorted({x for r in P for x in (r["mandante"], r["visitante"])})
EXTRA = {"Universidad Técnica de Cajamarca": "UTC", "Club Deportivo Coopsol": "Deportivo Coopsol", "Cultural Santa Rosa": "Los Chankas",
         "Club Sport Victoria": "Sport Victoria", "Universidad San Martín de Porres": "Universidad San Martín",
         "UCV Moquegua": "UCV Moquegua", "Club Deportivo Moquegua": "Deportivo Moquegua", "Club Deportivo Serrato Pacasmayo": "Willy Serrato", "Club IDUNSA Arequipa": "IDUNSA"}


def ch(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(club|cd|fc|fbc|sc|de|la|el|deportivo|dep|asociacion|social|cultural|y)\b|[^a-z ]", " ", s)
    return " ".join(s.split())


mapa = {}
for n in sorted({x for l in linhas for x in (l[1], l[2])}):
    if n in EXTRA and EXTRA[n] in clubes: mapa[n] = EXTRA[n]; continue
    best = max(clubes, key=lambda c: SequenceMatcher(None, ch(n), ch(c)).ratio())
    mapa[n] = best if SequenceMatcher(None, ch(n), ch(best)).ratio() >= 0.6 else None
print("mapa tm -> pacote:", {k: v for k, v in mapa.items() if k != v})
idx = {}
for r in P: idx.setdefault((r["mandante"], r["visitante"]), []).append(r)
n = pl = d0 = d1 = sem = 0
for data, m, v, res in linhas:
    cm, cv = mapa.get(m), mapa.get(v)
    rs = idx.get((cm, cv), [])
    if not rs:
        sem += 1; print("  sem par no pacote:", data, m, "x", v, res); continue
    # o mesmo confronto pode ter 2+ jogos (fases): o de data mais próxima
    if data:
        rs = sorted(rs, key=lambda r: abs((dt.date.fromisoformat(data) - dt.date.fromisoformat(r["data"])).days) if r["data"] else 999)
    r = rs[0]; n += 1
    gp = (int(r["gols_mandante"]), int(r["gols_visitante"])) if r["gols_mandante"] else None
    if gp == res: pl += 1
    else: print(f"  PLACAR {cm} x {cv}: pacote {gp} {r['data']} {r['resultado_especial']} {r['observacao'][:40]!r} | tm {res} {data}")
    if r["data"] and data:
        dd = (dt.date.fromisoformat(data) - dt.date.fromisoformat(r["data"])).days
        if dd == 0: d0 += 1
        elif dd == 1: d1 += 1
        else: print(f"  DATA {cm} x {cv}: pacote {r['data']} | tm {data} ({dd:+d} dias)")
print(f"{slug} {ANO}: tm {len(linhas)} jogos; casados {n}; sem par {sem}; placar igual {pl}; data igual {d0}; +1 dia (fuso) {d1}; pacote {len(P)}")
