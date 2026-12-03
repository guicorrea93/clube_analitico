"""Mostra jogos do pacote (filtro por temporada e rodada/data) com a linha da RSSSF e o cabeçalho de data mais próximo acima.
python -I revisao/AFC/ver_fonte.py <slug> <temporada> [rodada|data]"""
import csv, sys, re, os, html
sys.stdout.reconfigure(encoding='utf-8')
slug, t = sys.argv[1], sys.argv[2]; f = sys.argv[3] if len(sys.argv) > 3 else None
cache = {}
def pagina(nome):
    if nome not in cache:
        p = f'data/coleta/{slug}/rsssf/{nome}.html'
        b = open(p, 'rb').read()
        try: s = b.decode('utf-8')
        except UnicodeDecodeError: s = b.decode('latin-1')
        cache[nome] = html.unescape(re.sub(r'<[^>]+>', '', s)).split('\n')
    return cache[nome]
for p in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    if p['temporada'] != t: continue
    if f and f not in (p['rodada'], p['data']): continue
    m = re.search(r'rsssf:([^:]+):(\d+)', p['fonte_id'])
    ctx = ''
    if m:
        L = pagina(m.group(1)); i = int(m.group(2))
        cab = next((L[j].strip() for j in range(min(i, len(L)-1), max(0, i-40), -1) if re.search(r'\[[A-Z][a-z]{2} \d', L[j]) or re.match(r'\s*(Round|Matchday|\d+\w* Round)', L[j])), '')
        ctx = f"  || L{i}: {L[i-1].strip()[:70] if i-1 < len(L) else ''} || cab: {cab[:50]}"
    print(p['data'], p['fase'], p['grupo'], 'r'+p['rodada'], p['mandante'], p['gols_mandante']+'-'+p['gols_visitante'], p['visitante'], p['resultado_especial'], ctx)
