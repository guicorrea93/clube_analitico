"""Compara campeão, vice, 3º e 4º do pacote ecu-3 com o "Historial" da Wikipédia es (artigo principal
"Segunda Categoría de Ecuador", que a coleta não usou) e com a lista da en ("Segunda Categoría", List of champions).
Uso: python -I revisao/ECU3/podio_es.py"""
import csv, re, sys, glob, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
P = "data/coleta/ecu-3/pacote/"
ed = {r["temporada"]: r for r in csv.DictReader(open(P + "edicoes.csv", encoding="utf-8"))}
cf = {}
for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")): cf.setdefault(r["temporada"], {})[int(r["posicao"])] = r["clube"]
es = open(glob.glob("data/cache/revisao/ECU3/wiki_es_Segunda_*.txt")[0], encoding="utf-8").read()
hist = es[es.index("== Historial =="):es.index("== Palmarés ==")]
linhas = [re.sub(r"\[\[Archivo:[^\]]*\]\]", "", l) for l in hist.split("\n") if l.startswith("|") and not l.startswith("|-")]
es_pod = {}; ano = None
for l in linhas:
    m = re.search(r"'''\[\[[^\]|]*\|(\d{4}(?:-[CS])?)\]\]'''|'''(\d{4})'''", l)
    if m and "align" in l: ano = m.group(1) or m.group(2); es_pod[ano] = []; continue
    if ano is None: continue
    m = re.search(r"\[\[([^\]|]*)(?:\|([^\]]*))?\]\]", l)
    es_pod[ano].append((m.group(2) or m.group(1), m.group(1)) if m else (l.strip("| '"), ""))
en = open(glob.glob("data/cache/revisao/ECU3/wiki_en_*.txt")[0], encoding="utf-8").read()
en_pod = {}
for m in re.finditer(r"^\|(\d{4}) \|\|(.*?)\|\|(.*)$", en, re.M):
    f = lambda s: re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s).replace("(1)", "").strip()
    en_pod[m.group(1)] = (re.sub(r"\(\d+\)", "", f(m.group(2))).strip(), f(m.group(3)))
for t in sorted(ed):
    e = ed[t]; c = cf.get(t, {})
    p = es_pod.get(t, [])
    nm = [x[0] for x in p]
    print(f"{t} | pacote: {e['campeao']} / {e['vice'] or '-'} / {c.get(3,'-')} / {c.get(4,'-')}")
    print(f"     | es:     {' / '.join(nm) if nm else '(nada: 1968-1974 só provinciais)' if t < '1975' else '-'}")
    print(f"     | en:     {' / '.join(en_pod.get(t, ('-','-')))}")
