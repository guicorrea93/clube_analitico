"""Revisão KUW1/OMA1 (30/12/2026): compara os jogos do pacote (extraído do commit por git show) com uma fonte que a coleta
NÃO usou naquela temporada: o feed "results" do Soccerway (leitor copiado de coleta/kuw-1/soccerway.py) ou o calendário
"gesamtspielplan" do transfermarkt (leitor copiado de coleta/comum-asia/transfermarkt.py). Os nomes da fonte são ligados
aos do pacote por votos (mesmo placar e data a 1 dia). Só leitura.
Uso (raiz): python -I revisao/KUW1/comparar_jogos.py <pasta do pacote> <fuso> <temporada>=<arquivo do cache> [...]"""
import collections, csv, datetime as dt, html, re, sys
from zoneinfo import ZoneInfo
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
FUSO = ZoneInfo(sys.argv[2])
pac = collections.defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)


def soccerway(arq):
    t = open(arq, encoding='utf-8', errors='replace').read()
    m = re.search(r"initialFeeds\[['\"]results['\"]\]\s*=\s*\{\s*data:\s*`([^`]*)`", t)
    out, vistos, fase = [], set(), ''
    for parte in re.split(r"~(?=ZA÷|AA÷)", m.group(1) if m else ''):
        if parte.startswith('ZA÷'):
            fase = parte[3:].split('¬', 1)[0]; continue
        if not parte.startswith('AA÷'):
            continue
        jid = parte[3:].split('¬', 1)[0]
        if jid in vistos:
            continue
        vistos.add(jid)
        c = dict(x.split('÷', 1) for x in parte.split('¬') if '÷' in x)
        if 'AE' not in c:
            continue
        ts = int(c.get('AD') or 0)
        d = dt.datetime.fromtimestamp(ts, dt.timezone.utc).astimezone(FUSO).date().isoformat() if ts else None
        gm, gv = c.get('AG', ''), c.get('AH', '')
        out.append({'data': d, 'm': c['AE'], 'v': c['AF'], 'rodada': c.get('ER', ''), 'fase': fase,
                    'gm': int(gm) if gm.isdigit() else None, 'gv': int(gv) if gv.isdigit() else None})
    return out


def transfermarkt(arq):
    s = open(arq, encoding='utf-8', errors='replace').read()
    out = []
    for bloco in re.split(r'<div class="content-box-headline">', s)[1:]:
        m = re.match(r"\s*([^<]+)</div>", bloco)
        rot = m.group(1).strip() if m else ''
        data = None
        for tr in re.findall(r"<tr>(.*?)</tr>", bloco, re.S):
            md = re.search(r"datum/(\d{4}-\d{2}-\d{2})", tr)
            if md:
                data = md.group(1)
            casa = re.findall(r'class="text-right no-border-rechts hauptlink">.*?title="([^"]+)"', tr, re.S)
            fora = re.findall(r'class="no-border-links hauptlink">.*?title="([^"]+)"', tr, re.S)
            res = re.search(r'class="ergebnis-link"[^>]*>([^<]+)</a>', tr)
            if casa and fora and res:
                mm = re.match(r"(\d+):(\d+)", res.group(1).strip())
                out.append({'data': data, 'm': html.unescape(casa[0]), 'v': html.unescape(fora[0]), 'rodada': rot, 'fase': '',
                            'gm': int(mm.group(1)) if mm else None, 'gv': int(mm.group(2)) if mm else None})
    return out


def perto(a, b, n):
    return bool(a and b) and abs((dt.date.fromisoformat(a) - dt.date.fromisoformat(b)).days) <= n


tot = collections.Counter()
for arg in sys.argv[3:]:
    tp, arq = arg.split('=', 1)
    src = transfermarkt(arq) if 'tm_' in arq else soccerway(arq)
    src = [s for s in src if s['gm'] is not None]
    js = pac[tp]
    votos = collections.defaultdict(collections.Counter)
    for s in src:
        for j in js:
            if j['gols_mandante'] == '' or not j['data']:
                continue
            g = (int(j['gols_mandante']), int(j['gols_visitante']))
            if perto(s['data'], j['data'], 1):
                if (s['gm'], s['gv']) == g:
                    votos[s['m']][j['mandante']] += 1; votos[s['v']][j['visitante']] += 1
                if (s['gv'], s['gm']) == g:
                    votos[s['m']][j['visitante']] += 1; votos[s['v']][j['mandante']] += 1
    mapa = {k: v.most_common(1)[0][0] for k, v in votos.items() if v.most_common(1)[0][1] >= 3}
    c = collections.Counter(); dif = []
    usados = set()
    for s in src:
        m, v = mapa.get(s['m']), mapa.get(s['v'])
        if not m or not v:
            c['sem nome'] += 1; dif.append(('sem nome', s, None)); continue
        cand = [j for j in js if {j['mandante'], j['visitante']} == {m, v} and id(j) not in usados]
        def chave(j):
            mesmo = (j['mandante'] == m and (j['gols_mandante'], j['gols_visitante']) == (str(s['gm']), str(s['gv']))) or                     (j['mandante'] == v and (j['gols_mandante'], j['gols_visitante']) == (str(s['gv']), str(s['gm'])))
            dias = abs((dt.date.fromisoformat(j['data']) - dt.date.fromisoformat(s['data'])).days) if j['data'] and s['data'] else 999
            return (not mesmo or dias > 400, dias)   # o jogo com o mesmo placar primeiro (o par joga 2 ou 3 vezes)
        cand.sort(key=chave)
        if not cand:
            c['sem par no pacote'] += 1; dif.append(('sem par no pacote', s, None)); continue
        j = cand[0]
        if j['data'] and s['data'] and not perto(j['data'], s['data'], 20) and len(cand) > 1:
            pass
        usados.add(id(j))
        c['casados'] += 1
        inv = j['mandante'] != m
        gj = (j['gols_mandante'], j['gols_visitante'])
        gs = (str(s['gv']), str(s['gm'])) if inv else (str(s['gm']), str(s['gv']))
        if gj != gs:
            c['placar diferente'] += 1; dif.append(('placar', s, j))
        else:
            c['placar igual'] += 1
        if inv:
            c['mando invertido'] += 1; dif.append(('mando', s, j))
        if not j['data']:
            c['pacote sem data'] += 1; dif.append(('pacote sem data', s, j))
        elif j['data'] != s['data']:
            c['data diferente'] += 1; dif.append(('data', s, j))
        else:
            c['data igual'] += 1
    print(f'== {tp} ({arq.split("/")[-1]}): fonte {len(src)} jogos; pacote {len(js)}; {dict(c)}')
    for tipo, s, j in dif:
        jt = f"pacote {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} [{j['id']}] obs: {j['observacao'][:120]}" if j else ''
        print(f"   {tipo}: fonte {s['data']} r{s['rodada']} {s['m']} {s['gm']}-{s['gv']} {s['v']} | {jt}")
    tot.update(c)
print('TOTAL', dict(tot))
