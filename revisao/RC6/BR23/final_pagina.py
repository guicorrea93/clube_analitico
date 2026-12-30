"""BR23: a classificação final que a página publica (D-74) contra a ordem do pacote (só leitura).
uso: python -I final_pagina.py <dir_pacote> <slug> <dir_paginas>"""
import csv, sys, re, html, os, collections, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
pac, slug, pags = sys.argv[1:4]
CAB = re.compile(r"(final standings|final table|classifica..o final|overall table|general table|final division standings|overall standings|classifica..o geral)", re.I)
def sem(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower().strip()
cl = collections.defaultdict(list)
for r in csv.DictReader(open(f"{pac}/{slug}/classificacao_final.csv", encoding="utf-8")):
    cl[r["temporada"]].append(r)
mapa = collections.defaultdict(dict)
for r in csv.DictReader(open(f"{pac}/{slug}/tabelas_publicadas.csv", encoding="utf-8")):
    mapa[r["temporada"]][sem(r["nome_fonte"])] = r["clube"]
for f in sorted(os.listdir(pags)):
    m = re.match(r"[a-z]+(\d{4})", f)
    if not m: continue
    t = m.group(1)
    if t not in cl: continue
    raw = open(os.path.join(pags, f), "rb").read()
    try: txt = raw.decode("utf-8")
    except UnicodeDecodeError: txt = raw.decode("latin-1")
    txt = html.unescape(re.sub(r"<[^>]+>", "", txt)).split("\n")
    idx = [i for i, l in enumerate(txt) if CAB.search(l)]
    if not idx: continue
    i0 = idx[-1]  # a última classificação final da página
    nomes = []
    for l in txt[i0 + 1:i0 + 60]:
        mm = re.match(r"\s*(\d+)[.)º°]?\s*([^\d\[]+?)\s+\d+\s+\d+", l)
        if mm:
            nomes.append(mm.group(2).strip())
        elif nomes and not l.strip().startswith(("-", "=")) and l.strip():
            if not re.match(r"\s*(Team|Pos|Table|Clube|Time)", l): break
    if len(nomes) < 3: continue
    ordem = [r["clube"] for r in sorted(cl[t], key=lambda r: int(r["posicao"]))]
    sem_ordem = {sem(c): c for c in ordem}
    conv = []
    for n in nomes:
        c = mapa[t].get(sem(n)) or sem_ordem.get(sem(n))
        if not c:
            cand = [o for o in ordem if sem(n) in sem(o) or sem(o) in sem(n)]
            c = cand[0] if len(cand) == 1 else f"?{n}"
        conv.append(c)
    fonte = cl[t][0]["fonte"]
    dif = [(i + 1, a, ordem.index(a) + 1 if a in ordem else "-") for i, a in enumerate(conv) if i >= len(ordem) or ordem[i] != a]
    if dif:
        print(f"{t} [{txt[i0].strip()[:40]}] fonte do pacote: {fonte[:40]}")
        print("   página:", " | ".join(f"{i+1} {c}" for i, c in enumerate(conv)))
        print("   pacote:", " | ".join(f"{i+1} {c}" for i, c in enumerate(ordem)))
