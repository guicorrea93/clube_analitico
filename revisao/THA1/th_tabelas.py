"""Revisão THA1: tabela final de cada temporada na Wikipédia em tailandês (fonte que a coleta não usou) x
classificacao_final.csv do pacote tha-1. Casa as linhas pelos números (V-E-D e gols), sem depender dos nomes em
tailandês; diz as linhas sem par, a posição diferente, os pontos diferentes e os rebaixados (status R / fundo vermelho).
Só leitura. Uso (raiz): python -I revisao/THA1/th_tabelas.py > revisao/THA1/th_tabelas.txt"""
import csv, re, sys
from collections import defaultdict
sys.path.insert(0, 'revisao/THA1')
from baixar_thwiki import wikitext
from temporadas_th import artigos
sys.stdout.reconfigure(encoding='utf-8')


def nome_link(s):
    m = re.search(r'\[\[([^|\]]+)(?:\|([^\]]+))?\]\]', s)
    return (m.group(2) or m.group(1)).strip() if m else re.sub(r'<[^>]+>|\{\{[^}]*\}\}', '', s).strip()


def modulo(w):
    """{{#invoke:sports table ...}}: linhas na ordem team1..teamN."""
    i = w.find('#invoke:sports table')
    if i < 0:
        i = w.find('#invoke:Sports table')
    if i < 0:
        return None
    b = w[i:w.find('\n}}', i)]
    times = dict(re.findall(r'\|team(\d+)\s*=\s*([^|\n]+)', b))
    out = []
    for n in sorted(times, key=int):
        c = times[n].strip()
        g = lambda k: (re.search(rf'\|{k}_{re.escape(c)}\s*=\s*(-?\d+)', b) or [None, None])[1]
        nm = re.search(rf'\|name_{re.escape(c)}\s*=\s*([^\n]*?)(?=\|[a-z_]+\w*\s*=|\n)', b)
        res = re.search(rf'\|result{n}\s*=\s*(\w+)', b)
        st = re.search(rf'\|status_{re.escape(c)}\s*=\s*(\w+)', b)
        out.append(dict(pos=int(n), nome=nome_link(nm.group(1)) if nm else c, v=g('win'), e=g('draw'), d=g('loss'),
                        gp=g('gf'), gc=g('ga'), aj=g('adjust_points'), pts=None,
                        reb=bool((res and res.group(1).upper().startswith('R')) or (st and 'R' in st.group(1)))))
    return out


def wikitabela(w):
    """Tabela wikitable com linhas "| 1 || [[...]] || 30 || 19 || 8 || 3 || 48 || 20 || +28 || 65"."""
    out = []
    linhas = w.split('\n')
    for k, l in enumerate(linhas):
        m = re.match(r'^\|\s*(\d{1,2})\s*\|\|(.*)$', l)
        if not m:
            continue
        cel = [c.strip() for c in m.group(2).split('||')]
        nums = []
        for c in cel[1:]:
            c2 = re.sub(r'<[^>]+>|\'\'\'?', '', c).replace('−', '-').strip()
            if re.fullmatch(r'[+-]?\d+', c2):
                nums.append(int(c2))
            else:
                break
        if len(nums) < 7:
            continue
        ant = linhas[k - 1] if k else ''
        reb = 'ffcccc' in ant.lower() or 'ตกชั้น' in l
        j, v, e, d, gp, gc = nums[:6]
        pts = nums[7] if len(nums) >= 8 else nums[6]
        out.append(dict(pos=int(m.group(1)), nome=nome_link(cel[0].split('|', 1)[-1]), v=v, e=e, d=d, gp=gp, gc=gc, aj=None,
                        pts=pts, reb=reb))
    # fica só o primeiro bloco contínuo de 1..N
    res, esperado = [], 1
    for r in out:
        if r['pos'] == esperado:
            res.append(r); esperado += 1
        elif res and r['pos'] == 1:
            break
    return res


def tabela(w, profundidade=0):
    t = modulo(w)
    if t:
        return t, 'módulo'
    t = wikitabela(w)
    if len(t) >= 8:
        return t, 'wikitable'
    m = re.search(r'\{\{(ตารางคะแนน[^}|]*)\}\}', w)
    if m and profundidade == 0:
        _, w2 = wikitext('แม่แบบ:' + m.group(1).strip())
        if w2:
            t, tipo = tabela(w2, 1)
            return t, 'predefinição ' + m.group(1).strip() + ' / ' + tipo
    return [], 'sem tabela'


pac = defaultdict(list)
for r in csv.DictReader(open('data/coleta/tha-1/pacote/classificacao_final.csv', encoding='utf-8')):
    pac[r['temporada']].append(r)
tot = defaultdict(int)
for tp, pg in artigos().items():
    t, w = wikitext(pg)
    if not w:
        print(tp, 'SEM ARTIGO', pg); continue
    linhas, tipo = tabela(w)
    if not linhas:
        print(tp, 'sem tabela no artigo', pg); continue
    P = pac[tp]
    usados = set()
    dif = []
    for r in linhas:
        try:
            chave = tuple(int(r[k]) for k in ('v', 'e', 'd', 'gp', 'gc'))
        except (TypeError, ValueError):
            dif.append(f"linha th sem números: {r}"); continue
        cands = [p for p in P if (int(p['vitorias']), int(p['empates']), int(p['derrotas']), int(p['gols_pro']), int(p['gols_contra'])) == chave
                 and id(p) not in usados]
        if not cands:
            # par só por V-E-D
            c2 = [p for p in P if (int(p['vitorias']), int(p['empates']), int(p['derrotas'])) == chave[:3] and id(p) not in usados]
            dif.append(f"{r['pos']}º {r['nome']} {chave[0]}-{chave[1]}-{chave[2]} {chave[3]}-{chave[4]} sem par no pacote"
                       + (f" (mesmo V-E-D: {c2[0]['posicao']}º {c2[0]['clube']} {c2[0]['gols_pro']}-{c2[0]['gols_contra']})" if c2 else ''))
            tot['linha sem par'] += 1
            continue
        p = cands[0]
        usados.add(id(p))
        tot['linhas casadas'] += 1
        if int(p['posicao']) != r['pos']:
            dif.append(f"posição: th {r['pos']}º {r['nome']} x pacote {p['posicao']}º {p['clube']}")
            tot['posição diferente'] += 1
        if r['pts'] is not None and str(r['pts']) != p['pontos']:
            dif.append(f"pontos: th {r['pos']}º {r['nome']} {r['pts']} x pacote {p['clube']} {p['pontos']}")
            tot['pontos diferentes'] += 1
        if r['aj'] and str(r['aj']) != (p['ajuste_pontos'] or '0'):
            dif.append(f"ajuste: th {r['nome']} {r['aj']} x pacote {p['clube']} {p['ajuste_pontos']}")
        rp = 'rebaix' in p['situacao']
        if r['reb'] != rp:
            dif.append(f"rebaixado: th {'sim' if r['reb'] else 'não'} {r['pos']}º {r['nome']} x pacote {'sim' if rp else 'não'} {p['clube']}")
            tot['rebaixado diferente'] += 1
    print(f"{tp} ({tipo}; {len(linhas)} linhas th, {len(P)} no pacote): {'ok' if not dif else ''}")
    for d in dif:
        print('   ', d)
print(dict(tot))
