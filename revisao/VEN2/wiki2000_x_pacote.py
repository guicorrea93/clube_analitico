"""Revisão VEN2: placares das tabelas de confrontos (matriz) e das listas "Jornada n: A x-y B" das páginas da Wikipédia em
espanhol de 2000/01 a 2009/10 (a coleta usou a RSSSF nesses anos; a Wikipédia só como ficha) x pacote ven-2.
A matriz: colunas na mesma ordem das linhas. Casamento por temporada + mandante + visitante (+ placar, quando há dois jogos
do mesmo par). Uso (raiz): python -I revisao/VEN2/wiki2000_x_pacote.py > revisao/VEN2/wiki2000_x_pacote.txt"""
import csv, re, sys, difflib, unicodedata, pathlib
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
W = pathlib.Path("data/coleta/ven-2/wikipedia")
s = lambda x: "".join(c for c in unicodedata.normalize("NFD", x.lower()) if unicodedata.category(c) != "Mn")
P = defaultdict(list); clubes = defaultdict(set)
for r in csv.DictReader(open("data/coleta/ven-2/pacote/partidas.csv", encoding="utf-8")):
    P[(r["temporada"], r["mandante"], r["visitante"])].append(r); clubes[r["temporada"]] |= {r["mandante"], r["visitante"]}
EXTRA = {"caracas fc b": "Caracas FC (reservas)", "ucv fc": "Universidad Central", "ucv": "Universidad Central",
         "ua maracaibo b": "Unión Atlético Maracaibo (reservas)", "ula fc": "Universidad de Los Andes", "upel andina": "UPEL Andina", "aragua f. c.": "Aragua FC"}
def nome(t, x):
    x = re.sub(r"\[\[([^|\]]*\|)?([^\]]*)\]\]", r"\2", x).replace("'''", "").replace("(*)", "").strip()
    if s(x) in EXTRA and EXTRA[s(x)] in clubes[t]: return EXTRA[s(x)]
    c = {s(k): k for k in clubes[t]}
    sub = [k for k in clubes[t] if s(x) in s(k) or s(k) in s(x)]
    if len(sub) == 1: return sub[0]
    m = difflib.get_close_matches(s(x), list(c), n=1, cutoff=0.6)
    return c[m[0]] if m else "?" + x
res = Counter(); dif = []
for f in sorted(W.glob("es_200*.txt")) + [W / "es_2010-11.txt"]:
    t = f.name[3:-4].replace("-", "/"); txt = f.read_text(encoding="utf-8")
    jogos = []
    for tab in re.findall(r"\{\|[^\n]*\n(.*?)\n\|\}", txt, re.S):
        linhas = tab.split("\n|-")
        cab = [l for l in linhas[0].split("\n") if l.startswith("!")]
        if len(cab) < 3 or not all(len(re.sub(r"\[\[[^|\]]*\||\]\]|!", "", c).strip()) <= 5 for c in cab): continue
        rows = []
        for l in linhas[1:]:
            cel = [c for c in l.split("\n") if c.startswith("|")]
            if len(cel) < 3: continue
            time = cel[0].split("|")[-1]
            sc = [c.split("|")[-1].strip() for c in cel[1:]]
            rows.append((time, sc))
        for i, (time, sc) in enumerate(rows):
            for j, v in enumerate(sc):
                if j == i or j >= len(rows): continue
                for m in re.finditer(r"(\d+)\s*[-–]\s*(\d+)", v):
                    jogos.append((rows[i][0], rows[j][0], int(m.group(1)), int(m.group(2)), "matriz"))
    for m in re.finditer(r"Jornada \d+: (.+?) (\d+)-(\d+) (.+)", txt):
        jogos.append((m.group(1), m.group(4), int(m.group(2)), int(m.group(3)), "lista"))
    for m in re.finditer(r"\|\s*local\s*=\s*([^\n]+)\n\|\s*resultado\s*=\s*(\d+)\s*[:–-]\s*(\d+)\s*\n\|\s*visita\s*=\s*([^\n]+)", txt):
        jogos.append((m.group(1), m.group(4), int(m.group(2)), int(m.group(3)), "partido"))
    for a, b, ga, gb, tipo in jogos:
        ma, mb = nome(t, a), nome(t, b)
        rs = P.get((t, ma, mb), [])
        if not rs:
            res[(t, "sem par")] += 1; dif.append((t, "SEM PAR", tipo, ma, mb, ga, gb)); continue
        res[(t, "casados")] += 1
        if any((r["gols_mandante"], r["gols_visitante"]) == (str(ga), str(gb)) for r in rs): res[(t, "placar igual")] += 1
        else: dif.append((t, "PLACAR", tipo, ma, mb, f"wiki {ga}-{gb}", "pacote", [(r["fase"], r["data"], r["gols_mandante"] + "-" + r["gols_visitante"], r["resultado_especial"]) for r in rs]))
for d in dif: print(*d)
for t in sorted({k[0] for k in res}): print("RESUMO", t, {k[1]: v for k, v in res.items() if k[0] == t})
