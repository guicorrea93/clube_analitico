"""Revisão ZAM1: tabelas ("sports table") e infobox (campeão, vice, rebaixados, artilheiro) dos artigos de temporada da
Wikipédia en (data/cache/revisao/ZAM1/en_<temporada>.json, 2014 a 2025/26) x classificacao_final.csv do pacote zam-1.
Só leitura. Uso (raiz): python -I revisao/ZAM1/en_x_pacote.py > revisao/ZAM1/en_x_pacote.txt"""
import csv, json, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/zam-1/pacote/'
TEMPS = ['2014', '2015', '2016', '2017', '2018', '2019', '2019/20', '2020/21', '2021/22', '2022/23', '2023/24', '2024/25', '2025/26']
# nome da en -> nome do pacote (quando difere)
NOME = {'ZESCO United': 'Zesco United', 'Napsa Stars': 'NAPSA Stars', 'Nkana FC': 'Nkana', 'Muza': 'FC MUZA',
        'Maestro United Zambia': 'FC MUZA', 'Maestro United': 'FC MUZA', 'MUZA': 'FC MUZA', 'Kabwe Youth Soccer Academy': 'Kabwe Youth Academy',
        'Kabwe YSA': 'Kabwe Youth Academy', 'Nkwazi FC': 'Nkwazi', 'Young Green Eagles': 'Young Green Eagles',
        'Prison Leopards FC': 'Prison Leopards', 'Buildcon FC': 'Buildcon', 'Lusaka Dynamos FC': 'Lusaka Dynamos',
        'Konkola Mine Police': 'Konkola Mine Police', 'Kitwe United FC': 'Kitwe United', 'Forest Rangers FC': 'Forest Rangers',
        'Mufulira Wanderers FC': 'Mufulira Wanderers', 'Leopards': 'FC Leopards', 'FC Leopards': 'FC Leopards', 'City Of Lusaka': 'City of Lusaka', 'FC Muza': 'FC MUZA'}


def limpa(s):
    s = re.sub(r'<ref[^>]*/>', '', s)
    s = re.sub(r'<ref.*?</ref>', '', s, flags=re.S)
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    s = re.sub(r"'''?|\{\{[^{}]*\}\}|<[^>]+>", '', s)
    s = s.strip()
    return NOME.get(s, s)


def tabelas(w):
    out = []
    for m in re.finditer(r'\{\{#invoke:\s*sports table\|main(.*?)\n\}\}', w, re.S | re.I):
        b = m.group(1)
        kv = {}
        for p in re.split(r'\|(?=[a-zA-Z_]+\d*_?[A-Za-z0-9]*\s*=)', b):
            if '=' in p:
                k, v = p.split('=', 1)
                kv[k.strip()] = v.strip()
        ordem = []
        i = 1
        while f'team{i}' in kv:
            ordem.append(re.sub(r'<!--.*?-->', '', kv[f'team{i}'], flags=re.S).strip())
            i += 1
        if not ordem and 'team_order' in kv:  # formato novo (2023/24 em diante)
            ordem = [x.strip() for x in re.sub(r'<!--.*?-->', '', kv['team_order'], flags=re.S).split(',') if x.strip()]
        linhas = []
        for pos, c in enumerate(ordem, 1):
            g = lambda x: re.sub(r'<!--.*?-->', '', kv.get(f'{x}_{c}', ''), flags=re.S).strip()
            linhas.append(dict(pos=pos, clube=limpa(g('name') or c), v=g('win'), e=g('draw'), d=g('loss'), gp=g('gf'), gc=g('ga'),
                               adj=g('adjust_points'), res=kv.get(f'result{pos}', ''), cod=c))
        out.append((kv.get('title', ''), linhas, b))
    return out


def infobox(w, campo):
    m = re.search(r'\|\s*' + campo + r'\s*=\s*(.*?)\n\s*\|', w, re.S)
    return m.group(1).strip() if m else ''


cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
eds = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
art = defaultdict(list)
for a in csv.DictReader(open(P + 'artilheiros.csv', encoding='utf-8')):
    art[a['temporada']].append(f"{a['jogador']} ({a['clube']}) {a['gols']}")
tot = defaultdict(int)
for t in TEMPS:
    w = json.load(open(f"data/cache/revisao/ZAM1/en_{t.replace('/', '-')}.json", encoding='utf-8'))['parse']['wikitext']['*']
    print(f'===== {t}')
    print('  infobox: campeão', limpa(infobox(w, 'champions')), '| vice', limpa(infobox(w, 'runner_up') or infobox(w, 'runners_up')),
          '| pacote', eds[t]['campeao'], '/', eds[t]['vice'])
    print('  infobox rebaixados:', [limpa(x) for x in re.split(r'<br\s*/?>', infobox(w, 'relegated')) if limpa(x)])
    print('  pacote rebaixados:', [r['clube'] for r in cf[t] if r['situacao'] == 'rebaixado'])
    print('  infobox artilheiro:', re.sub(r'\s+', ' ', limpa(re.sub(r'<br\s*/?>', '; ', infobox(w, 'top_goalscorer'))))[:160], '| pacote:', art.get(t))
    tabs = tabelas(w)
    pac = sorted(cf[t], key=lambda r: int(r['posicao']))
    for tit, ls, _ in tabs:
        print(f'  tabela en "{tit}" {len(ls)} clubes')
        pk = {r['clube']: r for r in pac}
        for l in ls:
            r = pk.get(l['clube'])
            tot['linhas'] += 1
            if not r:
                print('    SEM CLUBE NO PACOTE', l); tot['sem'] += 1; continue
            ent = (str(l['pos']), l['v'], l['e'], l['d'], l['gp'], l['gc'])
            pa = (r['posicao'], r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'])
            if ent == pa:
                tot['iguais'] += 1
            else:
                tot['dif'] += 1
                print(f"    DIF {l['clube']}: en pos/V/E/D/GP/GC {ent} adj {l['adj']} res {l['res']} | pacote {pa} aj {r['ajuste_pontos']} {r['situacao']}")
print(dict(tot))
