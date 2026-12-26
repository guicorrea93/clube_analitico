"""Jogos do pacote contra as listas de jogos (data, mandante, placar, visitante) das páginas de temporada da Wikipédia russa.
Uso: python -I revisao/URS1/comparar_jogos.py urs-1|rus-1 [saida_detalhes]"""
import csv, json, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ruwiki import wikitext
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
P = 'URS1' if slug == 'urs-1' else 'RUS1'
tit = json.load(open(f'revisao/{P}/titulos_ruwiki.json', encoding='utf-8'))
ed = [e['temporada'] for e in csv.DictReader(open(f'data/coleta/{slug}/pacote/edicoes.csv', encoding='utf-8'))]
if slug == 'urs-1':
    tit = [t for t in tit if t[0] >= '1936']
tt = dict(zip(ed, [x[1] for x in tit]))
mapa = {a: max(c, key=c.get) for a, c in json.load(open(f'revisao/{P}/mapa_artigos.json', encoding='utf-8')).items()}
EXTRA = json.load(open(f'revisao/{P}/mapa_extra.json', encoding='utf-8')) if os.path.exists(f'revisao/{P}/mapa_extra.json') else {}
mapa.update(EXTRA)
RL = re.compile(r"\[\[([^\]|#]+)(?:\|([^\]]+))?\]\]")
MESES = {'января': 1, 'февраля': 2, 'марта': 3, 'апреля': 4, 'мая': 5, 'июня': 6, 'июля': 7, 'августа': 8,
         'сентября': 9, 'октября': 10, 'ноября': 11, 'декабря': 12}
pac = collections.defaultdict(list)
for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
    pac[r['temporada']].append(r)


def clube(txt):
    m = [x for x in RL.finditer(txt) if not x.group(1).startswith(('Файл', 'File'))]
    if not m:
        return None
    return mapa.get(m[0].group(1).strip())


def data_ru(txt):
    m = re.search(r"(\d{1,2})\.(\d{1,2})\.(\d{4})", txt)
    if m:
        return '%s-%02d-%02d' % (m.group(3), int(m.group(2)), int(m.group(1)))
    m = re.search(r"\[?\[?(\d{1,2}) (\w+)\]?\]?\s*\[?\[?(\d{4})", txt)
    if m and m.group(2) in MESES:
        return '%s-%02d-%02d' % (m.group(3), MESES[m.group(2)], int(m.group(1)))
    return None


def jogos_ru(w):
    out = []
    # 1) linhas de tabela: data || (tur) || clube || placar || clube
    for l in w.split('\n'):
        if not l.startswith('|') or l.startswith('|-') or l.startswith('|}'):
            continue
        d = data_ru(l)
        if not d:
            continue
        cels = l.split('||')
        links = [i for i, c in enumerate(cels) if clube(c)]
        sc = [i for i, c in enumerate(cels) if re.match(r"^\s*'*\s*(\d+)\s*[:\-–—]\s*(\d+)", re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", c).strip())]
        if len(links) >= 2 and sc:
            i1, i2 = links[0], links[1]
            s = [i for i in sc if i1 < i < i2]
            if not s:
                continue
            m = re.match(r"^\s*'*\s*(\d+)\s*[:\-–—]\s*(\d+)", re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", cels[s[0]]).strip())
            out.append((d, clube(cels[i1]), clube(cels[i2]), int(m.group(1)), int(m.group(2)), 'tabela'))
    # 2) modelos de relatório de jogo
    for m in re.finditer(r"\{\{\s*(?:Отчёт о матче|Footballbox|Футбольный матч)(.*?)\n\}\}", w, re.S):
        b = m.group(1)
        g = lambda k: (re.search(r"\|\s*" + k + r"\s*=([^\n]*)", b) or [None, ''])[1]
        d = data_ru(g('дата') or g('date'))
        c1, c2 = clube(g('команда1') or g('team1') or g('Команда1')), clube(g('команда2') or g('team2') or g('Команда2'))
        s = re.match(r"\s*(\d+)\s*[:\-–—]\s*(\d+)", re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", g('счёт') or g('score')))
        if d and c1 and c2 and s:
            out.append((d, c1, c2, int(s.group(1)), int(s.group(2)), 'modelo'))
    return out


det = open(sys.argv[2], 'w', encoding='utf-8') if len(sys.argv) > 2 else None
dec = collections.defaultdict(lambda: collections.Counter())
for t in ed:
    js = jogos_ru(wikitext(P, tt[t]) or '')
    vistos = set()
    for d, c1, c2, g1, g2, orig in js:
        if (d, c1, c2) in vistos:
            continue
        vistos.add((d, c1, c2))
        decada = t[:3] + '0s'
        cand = [r for r in pac[t] if r['mandante'] == c1 and r['visitante'] == c2]
        inv = [r for r in pac[t] if r['mandante'] == c2 and r['visitante'] == c1]
        dec[decada]['ru'] += 1
        if not cand and not inv:
            dec[decada]['sem_par'] += 1
            if det: print(f'{t} SEM PAR {d} {c1} {g1}-{g2} {c2}', file=det)
            continue
        # o do mesmo mando mais perto na data
        def dist(r):
            try:
                import datetime
                return abs((datetime.date.fromisoformat(r['data']) - datetime.date.fromisoformat(d)).days)
            except Exception:
                return 999
        r = min(cand, key=dist) if cand else None
        if r is None or dist(r) > 20:
            ri = min(inv, key=dist) if inv else None
            if ri is not None and dist(ri) <= 3:
                dec[decada]['mando_trocado'] += 1
                if det: print(f'{t} MANDO {d} ru {c1} {g1}-{g2} {c2} | pac {ri["data"]} {ri["mandante"]} {ri["gols_mandante"]}-{ri["gols_visitante"]} {ri["visitante"]} {ri["resultado_especial"]}', file=det)
                continue
            if r is None:
                dec[decada]['sem_par'] += 1
                if det: print(f'{t} SEM PAR {d} {c1} {g1}-{g2} {c2}', file=det)
                continue
        dec[decada]['casados'] += 1
        placar_p = (r['gols_mandante'], r['gols_visitante'])
        if placar_p == (str(g1), str(g2)):
            dec[decada]['placar_ok'] += 1
        else:
            dec[decada]['placar_dif'] += 1
            if det: print(f'{t} PLACAR {d} {c1} x {c2}: ru {g1}-{g2} pac {placar_p[0]}-{placar_p[1]} {r["resultado_especial"]} ({r["data"]}) {r["observacao"][:120]}', file=det)
        if r['data'] == d:
            dec[decada]['data_ok'] += 1
        else:
            dd = dist(r)
            dec[decada]['data_dif1' if dd == 1 else 'data_dif'] += 1
            if det and dd > 1: print(f'{t} DATA {c1} x {c2} {g1}-{g2}: ru {d} pac {r["data"]}', file=det)
for k in sorted(dec):
    print(k, dict(dec[k]))
tot = collections.Counter()
for k in dec: tot.update(dec[k])
print('TOTAL', dict(tot))
