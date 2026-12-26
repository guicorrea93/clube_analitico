"""Revisão ARM1/AZE1/MDA1 (25/12/2026): compara a classificação final do PACOTE com as tabelas das páginas de temporada
da Wikipédia russa (fonte que a coleta não usou; cache data/cache/revisao/<P>/ru_s_*.txt).
Lê os três formatos do ru: {{ФТ-команда|...}}, {{#invoke:Sports table}} e wikitable. Casa as linhas pelos números
(V, E, D, GP, GC), nunca pelo nome. Marca de rebaixado no ru: cor vermelha da linha ou "Вылет/выбыв" na nota.
Uso (raiz): python -I revisao/ARM1/comparar_ru.py <slug> <PREFIXO>"""
import csv, os, re, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
SLUG, P = sys.argv[1], sys.argv[2]
D = f'data/cache/revisao/{P}/'
VERM = re.compile(r'(?<![0-9a-f])(f4d4d4|ffcccc|ff6666|ffbbbb|fcc|f99|ff9999|ffdddd|fdd|f88|ff8888|ffaaaa|faa|ffc0c0|ffcfcf|ff7777|f77|f66)\b', re.I)
REB = re.compile(r'вылет|выбыв|выбыл|понижени|relegat|исключ|снят', re.I)


def limpa(t):
    t = re.sub(r'<ref[^>]*/>|<ref.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t)
    t = re.sub(r"'''?|<[^>]+>|\{\{[^{}]*\}\}", '', t)
    return t.strip()


def alvo(t):
    m = re.search(r'\[\[([^|\]]+)', t)
    return m.group(1).strip() if m else limpa(t)


def num(x):
    x = limpa(x).replace('−', '-').replace('–', '-').strip().strip('()').strip()
    m = re.fullmatch(r'[+]?(-?\d+)', x)
    return int(m.group(1)) if m else None


def linhas_ru(txt):
    out = []
    # 1) ФТ-команда
    for m in re.finditer(r'\{\{ФТ-команда\|((?:[^{}]|\{\{[^{}]*\}\})*?)\}\}', txt):
        corpo = m.group(1)
        corpo2 = re.sub(r'\[\[[^\]]*\]\]', lambda k: k.group(0).replace('|', '¦'), corpo)
        ps = [x.replace('¦', '|') for x in corpo2.split('|')]
        pos = [x for x in ps if '=' not in x]
        kw = dict(x.split('=', 1) for x in ps if '=' in x and not x.startswith('[['))
        try:
            p, time = num(pos[0]), limpa(pos[1])
            v, e, d, gp, gc = (num(x) for x in pos[2:7])
        except Exception:
            continue
        nota = ' '.join(pos[7:])
        reb = bool(VERM.search(kw.get('цвет', '')) or REB.search(nota))
        out.append(dict(pos=p, time=time, alvo=alvo(pos[1]), v=v, e=e, d=d, gp=gp, gc=gc, reb=reb, fmt='ФТ'))
    # 2) Sports table
    for bloco in re.findall(r'\{\{#invoke:Sports table(.*?)(?=\n==|\{\{#invoke|\Z)', txt, re.S):
        ordem = dict(re.findall(r'\|\s*team(\d+)\s*=\s*([^|\s<]+)', bloco))
        mo = re.search(r'team_order\s*=\s*([^\n|]+)', bloco)
        if mo:
            ordem = {str(i + 1): c.strip() for i, c in enumerate(mo.group(1).split(',')) if c.strip()}
        res = dict(re.findall(r'\|\s*result(\d+)\s*=\s*([^|\s<]+)', bloco))
        for i, code in ordem.items():
            g = lambda k: re.search(r'\b' + k + '_' + re.escape(code) + r'\s*=\s*(-?\d+)', bloco)
            try:
                v, e, d, gp, gc = (int(g(k).group(1)) for k in ('win', 'draw', 'loss', 'gf', 'ga'))
            except Exception:
                continue
            nm = re.search(r'name_' + re.escape(code) + r'\s*=\s*([^\n]*)', bloco)
            st = re.search(r'status_' + re.escape(code) + r'\s*=\s*([A-Z]+)', bloco)
            reb = bool(re.match(r'(?i)rel', res.get(i, ''))) or bool(st and 'R' in st.group(1))
            out.append(dict(pos=int(i), time=limpa(nm.group(1)) if nm else code, alvo=alvo(nm.group(1)) if nm else code, v=v, e=e, d=d, gp=gp, gc=gc,
                            reb=reb, fmt='ST'))
    # 3) wikitable: linhas com pelo menos 6 números seguidos
    for tab in re.findall(r'\{\|(.*?)\n\|\}', txt, re.S):
        for lin in re.split(r'\n\|-', tab):
            estilo = lin.split('\n', 1)[0]
            cel = [c for c in re.split(r'\n\||\|\|', '\n' + lin.split('\n', 1)[-1]) if c.strip()]
            cel = [re.sub(r'^\s*(style|bgcolor|align|width)=[^|]*\|', '', c.strip().lstrip('|')) for c in cel]
            # "Мячи" numa célula só ("44-11", "44:11"): vira duas
            exp = []
            for c in cel:
                mm = re.fullmatch(r"\s*(\d+)\s*[-–:]\s*(\d+)\s*", limpa(c))
                exp.extend([mm.group(1), mm.group(2)] if mm else [c])
            cel = exp
            nums = [num(c) for c in cel]
            # procura: pos, time, J, V, E, D, GP, GC
            for k in range(len(cel) - 7):
                if nums[k] is not None and nums[k + 1] is None and all(n is not None for n in nums[k + 2:k + 8]):
                    j, v, e, d, gp, gc = nums[k + 2:k + 8]
                    if v + e + d == j and j > 0:
                        reb = bool(VERM.search(estilo) or REB.search(' '.join(cel[k + 8:])))
                        out.append(dict(pos=nums[k], time=limpa(cel[k + 1]), alvo=alvo(cel[k + 1]), v=v, e=e, d=d, gp=gp, gc=gc, reb=reb, fmt='WT'))
                    break
    return out


def ler(n):
    return list(csv.DictReader(open(f'data/coleta/{SLUG}/pacote/{n}', encoding='utf-8')))


cf = defaultdict(list)
for r in ler('classificacao_final.csv'):
    cf[r['temporada']].append(r)
tot = dict(temporadas=0, linhas=0, casadas=0, pos_ok=0)
saida = []
for t in cf:
    a = t.split('/')
    suf = a[0] if len(a) == 1 else f'{a[0]}-{a[0][:2]}{a[1]}'
    f = D + f'ru_s_{suf}.txt'
    if not os.path.exists(f):
        saida.append(f'{t}\tSEM PÁGINA RU')
        continue
    ru = linhas_ru(open(f, encoding='utf-8').read())
    tot['temporadas'] += 1
    usados = set()
    for r in sorted(cf[t], key=lambda r: int(r['posicao'])):
        tot['linhas'] += 1
        if r['jogos'] in ('', '0'):
            saida.append(f"{t}\tsem números no pacote\t{r['posicao']}º {r['clube']} ({r['situacao']})")
            continue
        chave = tuple(int(r[k]) for k in ('vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra'))
        cand = [i for i, x in enumerate(ru) if (x['v'], x['e'], x['d'], x['gp'], x['gc']) == chave and i not in usados]
        if not cand:
            saida.append(f"{t}\tSEM PAR no ru\t{r['posicao']}º {r['clube']} {chave} ({r['situacao']})")
            continue
        # prefere a mesma posição
        i = next((i for i in cand if ru[i]['pos'] == int(r['posicao'])), cand[0])
        usados.add(i)
        x = ru[i]
        tot['casadas'] += 1
        if x['pos'] == int(r['posicao']):
            tot['pos_ok'] += 1
        else:
            saida.append(f"{t}\tPOSIÇÃO\t{r['clube']}: pacote {r['posicao']}º, ru {x['pos']}º ({x['time']}, {x['fmt']})")
        rp = 'rebaix' in r['situacao']
        if rp != x['reb']:
            saida.append(f"{t}\tREBAIXADO\t{r['posicao']}º {r['clube']}: pacote {'sim' if rp else 'não'}, ru {'sim' if x['reb'] else 'não'} ({x['time']})")
for l in saida:
    print(SLUG + '\t' + l)
print(tot, file=sys.stderr)
