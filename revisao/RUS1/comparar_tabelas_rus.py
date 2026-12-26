"""rus-1: classificação final do pacote x Wikipédia russa. Lê o modelo {{ФТ-команда}}, o módulo "Sports table"
(Шаблон:Таблица чемпионата России по футболу AAAA/AAAA) e a wikitable (1992-1994).
Uso: python -I revisao/RUS1/comparar_tabelas_rus.py"""
import csv, json, os, re, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'URS1'))
from ruwiki import wikitext
from ru_tabelas import tabelas
sys.stdout.reconfigure(encoding='utf-8')
RL = re.compile(r"\[\[([^\]|#]+)(?:\|([^\]]+))?\]\]")
tit = json.load(open('revisao/RUS1/titulos_ruwiki.json', encoding='utf-8'))
ed = {e['temporada']: e for e in csv.DictReader(open('data/coleta/rus-1/pacote/edicoes.csv', encoding='utf-8'))}
cf = collections.defaultdict(list)
for r in csv.DictReader(open('data/coleta/rus-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)


def ft_blocos(w):
    blocos, atual = [], None
    for l in w.split('\n'):
        if re.match(r"\{\{ФутболТаблица(?!Конец)", l):
            atual = []
            blocos.append(atual)
            continue
        m = re.match(r"\{\{ФТ-команда(?:-2О)?\|(.*)\}\}\s*$", l.strip())
        if m and atual is not None:
            ps = re.split(r"\|(?![^\[]*\]\])(?![^{]*\}\})", m.group(1))
            lk = RL.search(ps[1])
            nums = []
            for p in ps[2:7]:
                mm = re.match(r"\s*(\d+)", p)
                nums.append(int(mm.group(1)) if mm else None)
            pts = None
            for p in ps:
                mo = re.match(r"\s*очки\s*=\s*(-?\d+)", p)
                if mo:
                    pts = int(mo.group(1))
            atual.append(dict(pos=int(re.match(r"\d+", ps[0]).group()), artigo=lk.group(1).strip() if lk else ps[1].strip(),
                              nome=(lk.group(2) or lk.group(1)) if lk else ps[1], v=nums[0], e=nums[1], d=nums[2], gp=nums[3],
                              gc=nums[4], pts=pts, aj=0))
    return [b for b in blocos if b]


def sports_table(wt):
    ordem = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", wt)
    if ordem:
        ids = [x.strip() for x in ordem.group(1).split(',') if x.strip()]
    else:
        ids = [m.group(2).strip() for m in sorted(re.finditer(r"\|\s*team(\d+)\s*=\s*([^\n|<]*)", wt), key=lambda m: int(m.group(1)))]
    g = lambda k, i: (re.search(r"\|\s*" + k + "_" + re.escape(i) + r"\s*=\s*([^|\n<]*)", wt) or [None, ''])[1].strip()
    out = []
    for pos, i in enumerate(ids, 1):
        lk = RL.search(g('name', i))
        try:
            v, e, d, gp, gc = [int(g(k, i)) for k in ('win', 'draw', 'loss', 'gf', 'ga')]
        except ValueError:
            continue
        aj = g('adjust_points', i)
        out.append(dict(pos=pos, artigo=lk.group(1).strip() if lk else i, nome=i, v=v, e=e, d=d, gp=gp, gc=gc, pts=None,
                        aj=int(aj) if re.match(r"^-?\d+$", aj) else 0))
    return [out] if out else []


def chave(r):
    return (int(r['vitorias']), int(r['empates']), int(r['derrotas']), int(r['gols_pro']), int(r['gols_contra']))


tot = ok = 0
saida = []
for temp, tt in tit:
    w = wikitext('RUS1', tt) or ''
    m = re.search(r"\{\{(Таблица чемпионата России[^}|]*)[}|]", w)
    fonte = tt
    if m:
        w = wikitext('RUS1', 'Шаблон:' + m.group(1).strip()) or ''
        fonte = 'Шаблон:' + m.group(1).strip()
    blocos = ft_blocos(w) or sports_table(w) or [[dict(x, aj=x['ajuste']) for x in rows] for sec, rows in tabelas(w)]
    ks = {chave(r) for r in cf[temp]}
    nok = lambda b: sum((x['v'], x['e'], x['d'], x['gp'], x['gc']) in ks for x in b)
    if temp == '2011/12' and len(blocos) >= 3:
        rows = blocos[1] + blocos[2]
    elif blocos:
        rows = max(blocos, key=nok)
    else:
        rows = []
    difs = []
    usados = set()
    for x in rows:
        r = next((r for r in cf[temp] if chave(r) == (x['v'], x['e'], x['d'], x['gp'], x['gc']) and r['clube'] not in usados), None)
        if r is None:
            difs.append(f"  ru {x['pos']} {x['nome']} {x['v']}-{x['e']}-{x['d']} {x['gp']}-{x['gc']}: sem linha igual no pacote")
            continue
        usados.add(r['clube'])
        tot += 1
        p = []
        if temp != '2011/12' and str(x['pos']) != r['posicao']:
            p.append(f"pos ru {x['pos']} pac {r['posicao']} ({r['pontos']} pts)")
        if x['aj'] and str(x['aj']) != r['ajuste_pontos']:
            p.append(f"ajuste ru {x['aj']} pac {r['ajuste_pontos']}")
        if p:
            difs.append(f"  {r['clube']}: " + '; '.join(p))
        else:
            ok += 1
    falta = [r['clube'] for r in cf[temp] if r['clube'] not in usados]
    print(f"### {temp} ({fonte}): {len(rows)} linhas ru, {len(cf[temp])} no pacote" + (' -> igual' if not difs and not falta else ''))
    for d in difs:
        print(d)
    if falta:
        print('  sem par na ru:', falta)
print(f'\nLinhas comparadas {tot}, iguais {ok}')
