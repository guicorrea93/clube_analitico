"""Revisão TAHC/NCLC/FIJC/SOLC (23/12/2026): para cada jogo do pacote com fonte_id "rsssf:<página>:<linha>", acha o último
cabeçalho de data entre colchetes antes da linha na página da RSSSF (cache da coleta) e compara com a data do pacote.
Aponta: cabeçalho com intervalo/texto/"?" (ex.: "[Apr 9-11]", "[dates?]", "[May 27?]") e jogo com data diferente da do
cabeçalho. Só leitura. Uso (raiz): python -I revisao/TAHC/datas_cabecalho.py <slug>"""
import csv, html, re, sys
from collections import Counter
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
MES = {m: i for i, m in enumerate(['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'], 1)}
NL = chr(10)


def texto_copa(caminho):
    """cópia de coleta/<fij|ncl|tah>-copa/ler.texto (linhas contadas a partir de 1)."""
    t = re.sub(r"<[^>]+>", "", caminho.read_bytes().decode("latin-1"))
    t = html.unescape(t).replace(chr(160), " ")
    return [''] + [l.expandtabs(8).rstrip() for l in t.replace(chr(13), "").split(NL)]


def texto(caminho):
    """cópia de coleta/comum-oceania/rsssf_oce.texto (mesma numeração de linhas da coleta)."""
    b = caminho.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("cp1252", "ignore")
    t = re.sub(r"<br\s*/?>", NL, t, flags=re.I)
    t = re.sub(r"</?(p|h\d|tr|div)\b[^>]*>", NL, t, flags=re.I)
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace(chr(160), " ").replace(chr(13), "")
    return [l.expandtabs(8).rstrip() for l in t.split(NL)]


cache = {}


def linhas(p):
    if p not in cache:
        c = Path(f'data/coleta/{SLUG}/rsssf/{p}.html')
        cache[p] = (texto(c) if SLUG == 'sol-copa' else texto_copa(c)) if c.exists() else None
    return cache[p]


cont = Counter()
for j in csv.DictReader(open(f'data/coleta/{SLUG}/pacote/partidas.csv', encoding='utf-8')):
    f = j['fonte_id'].split(':')
    if len(f) != 3 or f[0] != 'rsssf' or not f[2].isdigit():
        continue
    L = linhas(f[1])
    if not L:
        continue
    n = int(f[2])
    cab = None
    for k in range(n, max(n - 60, 0), -1):
        l = L[k] if k < len(L) else ''
        m = re.search(r'\[((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|dates?|tba|date)[^\]]*)\]\s*$', l.strip())
        if m and (l.strip().startswith('[') or not re.search(r'\d+-\d+|\bbt\b|\blt\b|awd', l.split('[')[0])):
            cab = (k, m.group(1)); break
    if not cab:
        continue
    txt = cab[1]
    mm = re.fullmatch(r'([A-Z][a-z]{2})[a-z]*\.? (\d{1,2})(?:, [^\]]*)?', txt)
    d_cab = (MES[mm.group(1).lower()], int(mm.group(2))) if mm and mm.group(1).lower() in MES else None
    d_pac = (int(j['data'][5:7]), int(j['data'][8:10])) if j['data'] else None
    base = f"{j['temporada']}\t{j['fase']}\t{j['mandante']} x {j['visitante']}\tpacote {j['data'] or 'SEM DATA'}\tcabeçalho '[{txt}]' ({f[1]} linha {cab[0]})"
    if not mm:
        cont['cabeçalho com texto/intervalo'] += 1
        print(base + f"\tTEXTO\tobs: {j['observacao'][:80]}")
    elif d_cab and d_pac and d_cab != d_pac:
        cont['data diferente do cabeçalho'] += 1
        print(base + f"\tDIFERENTE\tobs: {j['observacao'][:80]}")
    elif d_cab and not d_pac:
        cont['sem data com cabeçalho'] += 1
        print(base + f"\tSEM DATA\tobs: {j['observacao'][:80]}")
    else:
        cont['ok'] += 1
print(SLUG, cont, file=sys.stderr)
