"""Revisão SAB: lista de campeões e vices da Segunda División uruguaia (Wikipédia es, 'Títulos de Liga por año') x pacote uru-2."""
import json, re, sys, csv, glob
sys.stdout.reconfigure(encoding="utf-8")
f = glob.glob("data/cache/revisao/SAB/es.wikipedia.org_w_api.php_action_parse_page_Segunda_Divisi_C3_B3n_Profesional_de_Uruguay*")[0]
t = json.load(open(f, encoding="utf-8"))["parse"]["wikitext"]["*"]
t = t[t.index("=== Títulos de Liga por año"):t.index("=== Títulos de Liga por equipo")]
t = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", t, flags=re.S)
t = re.sub(r"\[\[(?:[^]|]*\|)?([^]]*)\]\]", r"\1", t)
t = re.sub(r"\{\{[^}]*\}\}|'''|''|\d+x\d+px\|[^|\n]*", "", t)
linhas = [l.strip() for l in t.split("\n")]
rows, cur = [], None
for l in linhas:
    m = re.match(r'\|\s*align="center"\s*\|\s*(\d{4}(?:[-–/]\d{2,4})?(?:\s*\w+)?)\s*$', l)
    if m and cur is None or (m and len(cur) > 2):
        if cur: rows.append(cur)
        cur = [m.group(1)]
        continue
    if cur is not None and l.startswith("|") and not l.startswith("|-") and not l.startswith("|}"):
        cel = re.sub(r'^\|\s*(align="center"\s*\|)?\s*', "", l).strip()
        cel = re.sub(r'colspan="\d+"\s*(align="center")?\s*\|', "", cel).strip()
        cur.append(cel)
if cur: rows.append(cur)
pac = {r["temporada"]: r for r in csv.DictReader(open("data/coleta/uru-2/pacote/edicoes.csv", encoding="utf-8"))}
for r in rows:
    ano = r[0]
    camp = r[2] if len(r) > 2 else ""
    vice = r[3] if len(r) > 3 else ""
    p = pac.get(ano) or pac.get(ano.replace("-", "/")) or {}
    print(f"{ano:10s} es: {camp[:30]:30s} | {vice[:28]:28s} || pacote: {p.get('campeao','?')[:28]:28s} | {p.get('vice','?')}")
