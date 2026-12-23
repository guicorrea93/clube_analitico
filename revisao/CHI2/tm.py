"""Transfermarkt (gesamtspielplan de uma temporada) x pacote chi-2: placar e data. Cópia adaptada de revisao/AFB/tm.py
(casa o jogo pelo par mandante x visitante e, havendo mais de um, pela data mais próxima). Só leitura.
Uso (na raiz): python -I revisao/CHI2/tm.py <codigo_tm> <saison_id> <temporada_pacote> [<codigo_tm> <saison_id> <temporada> ...]"""
import re, sys, csv, html, difflib, datetime, collections, unicodedata
sys.path.insert(0, 'revisao/CHI2')
from baixar import baixar
sys.stdout.reconfigure(encoding='utf-8')

def jogos_tm(cod, sid):
    p = baixar(f'tm_{cod}_{sid}.html', f'https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/{cod}/saison_id/{sid}')
    s = open(p, encoding='utf-8', errors='ignore').read()
    out = []; data = None; md = None
    for bloco in re.split(r'(?=<div class="content-box-headline">)', s):
        m = re.match(r'<div class="content-box-headline">\s*([^<]*)', bloco)
        if m: md = m.group(1).strip()
        for tr in re.findall(r'<tr>(.*?)</tr>', bloco, re.S):
            d = re.search(r'datum/(\d{4}-\d{2}-\d{2})', tr)
            if d: data = d.group(1)
            r = re.search(r'class="ergebnis-link"[^>]*>([^<]*)</a>', tr)
            nomes = re.findall(r'<a title="([^"]+)" href="/[^"]*/spielplan/verein', tr)
            if not r or len(nomes) < 2: continue
            res = html.unescape(r.group(1)).strip()
            mm = re.match(r'(\d+):(\d+)', res)
            out.append(dict(data=data, m=html.unescape(nomes[0]), v=html.unescape(nomes[-1]), gm=int(mm.group(1)) if mm else None,
                            gv=int(mm.group(2)) if mm else None, res=res, md=md))
    return out

def k(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\b(cd|cs|club|de|deportes|deportivo|fc|sadp|social|y|union)\b', '', s)
    return re.sub(r'[^a-z0-9]', '', s)

TOT = collections.Counter()
PLAYOFF = ('Semifinal', 'Final', 'Quartas de final', 'Desempate')
def comparar(cod, sid, temporada):
    tm = jogos_tm(cod, sid)
    # CL2B: só a fase de liga; CL2P (liguilla): só os mata-matas e desempates
    pac = [j for j in csv.DictReader(open('data/coleta/chi-2/pacote/partidas.csv', encoding='utf-8')) if j['temporada'] == temporada
           and (j['fase'].startswith(PLAYOFF) == (cod == 'CL2P'))]
    clubes_p = sorted({j['mandante'] for j in pac} | {j['visitante'] for j in pac})
    clubes_t = sorted({j['m'] for j in tm} | {j['v'] for j in tm})
    def nota(c, t):
        a, b = k(c), k(t)
        return difflib.SequenceMatcher(None, a, b).ratio() + (1 if a and b and (a in b or b in a) else 0)
    pares = sorted(((nota(c, t), c, t) for c in clubes_p for t in clubes_t), reverse=True)
    mapa = {}; usados = set()
    for n, c, t in pares:
        if c in mapa or t in usados: continue
        mapa[c] = t; usados.add(t)
    for c in clubes_p: mapa.setdefault(c, '?')
    idx = collections.defaultdict(list)
    for t in tm: idx[(t['m'], t['v'])].append(t)
    res = collections.Counter(); difs = []
    for j in pac:
        if not j['gols_mandante'] or j['resultado_especial']: continue
        cand = idx.get((mapa[j['mandante']], mapa[j['visitante']]))
        if not cand: res['sem par no TM'] += 1; continue
        if j['data']:
            t = min(cand, key=lambda x: abs((datetime.date.fromisoformat(x['data']) - datetime.date.fromisoformat(j['data'])).days) if x['data'] else 9999)
        else: t = cand[0]
        if t['gm'] is None: res['TM sem placar'] += 1; continue
        ok_p = (int(j['gols_mandante']), int(j['gols_visitante'])) == (t['gm'], t['gv'])
        dd = None
        if j['data'] and t['data']:
            dd = (datetime.date.fromisoformat(t['data']) - datetime.date.fromisoformat(j['data'])).days
        res['placar igual' if ok_p else 'placar diferente'] += 1
        res['sem data no pacote' if not j['data'] else 'data igual' if dd == 0 else ('data ±1' if dd in (1, -1) else 'data diferente')] += 1
        if not ok_p or (dd is not None and abs(dd) > 1):
            difs.append(f"{temporada}\t{j['fase']}\t{j['data']}\t{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}\tTM: {t['data']} {t['m']} {t['res']} {t['v']} [{t['md']}]\t{'PLACAR' if not ok_p else ''} {'DATA' if dd and abs(dd)>1 else ''}")
    TOT.update(res)
    print(f'chi-2 {temporada} (TM {cod} {sid}): {len(pac)} jogos no pacote, {len(tm)} no TM; {dict(res)}')
    mal = [c for c in clubes_p if nota(c, mapa[c]) < 0.6]
    if mal: print('   casamento duvidoso:', {c: mapa[c] for c in mal})
    for d in difs: print('   ', d)

if __name__ == '__main__':
    a = sys.argv[1:]
    for i in range(0, len(a), 3): comparar(*a[i:i + 3])
    print('TOTAL', dict(TOT))
