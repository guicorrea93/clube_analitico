"""Revisão IRQ1/JOR1 (30/12/2026): artilheiro da RSSSF ("Topscorers", 1º da lista) x o "top_goalscorer" da Wikipédia en
(textos da coleta em data/coleta/<slug>/wikipedia/temporadas/) x o artilheiros.csv do pacote. Uso:
python -I revisao/IRQ1/artilheiros.py <pasta> <slug>"""
import csv, glob, html, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P, SLUG = sys.argv[1].rstrip('/') + '/', sys.argv[2]
pag = json.load(open(f'data/coleta/{SLUG}/rsssf/paginas.json', encoding='utf-8'))
art = {}
for r in csv.DictReader(open(P + 'artilheiros.csv', encoding='utf-8')): art.setdefault(r['temporada'], []).append(f"{r['jogador']} {r['gols']}")
for arq, tit in pag.items():
    t = tit.split()[-1]
    try: tx = html.unescape(re.sub(r'<[^>]+>', '', open(f'data/coleta/{SLUG}/rsssf/{arq}', encoding='latin-1').read()))
    except FileNotFoundError: continue
    i = tx.find('Topscorer')
    rs = re.sub(r'\s+', ' ', tx[i + 11:i + 90]).strip() if i >= 0 else ''
    wf = f"data/coleta/{SLUG}/wikipedia/temporadas/{t.replace('/', '-')}.txt"
    alt = glob.glob(f"data/coleta/{SLUG}/wikipedia/temporadas/{t[:4]}*.txt")
    wf = wf if glob.glob(wf) else (alt[0] if alt else None)
    wk = ''
    if wf:
        w = open(wf, encoding='utf-8').read()
        m = re.search(r'top_goalscorer\s*=\s*(.*?)\n\|', w, re.S)
        if m: wk = re.sub(r'\s+', ' ', re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', m.group(1))).replace('<br/>', ' ').replace('<br>', ' ').strip()[:80]
    if rs or wk or t in art:
        print(f"{t} | pacote: {'; '.join(art.get(t, [])) or '—'} | RSSSF: {rs or '—'} | Wikipédia: {wk or '—'}")
