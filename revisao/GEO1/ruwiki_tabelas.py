"""Revisão GEO1 (cópia de revisao/KAZ1): lê as tabelas de classificação das páginas de temporada da Wikipédia em russo (modelo
ФТ-команда e wikitable com И/В/Н/П/Мячи/О) e compara com a classificacao_final do pacote.
Uso (raiz): python -I revisao/KAZ1/ruwiki_tabelas.py kaz-1|geo-1"""
import csv, json, re, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding='utf-8')


def limpa(c):
    c = re.sub(r'<ref[^>]*/>', '', c)
    c = re.sub(r'<ref[^>]*>.*?</ref>', '', c, flags=re.S)
    c = re.sub(r'\{\{(?:comment|Comment|abbr|Comment2)\|([^|}]*)\|[^}]*\}\}', r'\1', c)
    c = re.sub(r"'''?", '', c)
    c = re.sub(r'<[^>]+>', '', c)
    return c.strip()


def link(c):
    for m in re.finditer(r'\[\[([^|\]]+)(?:\|([^\]]+))?\]\]', c):
        if not m.group(1).startswith(('Файл', 'File', 'Изображение')):
            return m.group(1).strip(), (m.group(2) or m.group(1)).strip()
    return None, limpa(c)


def separa(corpo):
    partes, prof, cur = [], 0, ''
    for ch in corpo:
        if ch in '[{':
            prof += 1
        if ch in ']}':
            prof -= 1
        if ch == '|' and prof == 0:
            partes.append(cur)
            cur = ''
        else:
            cur += ch
    partes.append(cur)
    return partes


def num(s):
    s = re.sub(r'[^\d-]', '', s or '')
    s = s.lstrip('-') if s.count('-') > 1 else s
    return int(s) if re.fullmatch(r'-?\d+', s) else None


def tabelas(w):
    out = []
    bloco = []
    for m in re.finditer(r'\{\{ФутболТаблица(?:Конец)?[^}]*\}\}|\{\{ФТ-команда\|((?:[^{}]|\{\{[^{}]*\}\})*)\}\}', w):
        s = m.group(0)
        if s.startswith('{{ФутболТаблицаКонец') or (s.startswith('{{ФутболТаблица') and not s.startswith('{{ФТ')):
            if bloco:
                out.append(bloco)
            bloco = []
            continue
        partes = separa(m.group(1))
        pos = num(partes[0])
        alvo, rot = link(partes[1])
        nums = [num(p) for p in partes[2:] if '=' not in p]
        nums = [n for n in nums if n is not None]
        pts = [p for p in partes if p.strip().startswith('очки=')]
        if len(nums) >= 5 and alvo:
            v, e, d, gp, gc = nums[:5]
            pt = num(pts[0].split('=', 1)[1]) if pts else v * 3 + e
            bloco.append(dict(pos=pos, alvo=alvo, rot=rot, j=v + e + d, v=v, e=e, d=d, gp=gp, gc=gc, pts=pt))
    if bloco:
        out.append(bloco)
    NORM = {'O': 'О', 'Очки': 'О', 'ГЗ': 'Заб', 'ГП': 'Проп', 'Команда': 'Клуб', 'Игры': 'И', 'Р/М': 'Мячи', 'Мячи': 'Мячи'}
    for tb in re.findall(r'\{\|(.*?)\n\|\}', w, re.S):
        linhas = tb.split('\n')
        heads = []
        for l in linhas:
            if l.startswith('!'):
                for x in re.split(r'!!|\|\|', l[1:]):
                    x = x.replace("'''", '')
                    if '|' in x and '[[' not in x and '{{' not in x:
                        x = x.split('|')[-1]
                    x = limpa(x)
                    heads.append(NORM.get(x, x))
            elif l.startswith('|-') and heads:
                break
        if 'И' not in heads or 'О' not in heads or 'Клуб' not in heads:
            continue
        iC = heads.index('Клуб')
        rows = []
        for lin in re.split(r'\n\|-[^\n]*', tb)[1:]:
            lin = lin.strip()
            if not lin.startswith('|'):
                continue
            cel = re.split(r'\|\||\n\|', lin[1:])
            cel = [re.sub(r'^\s*(?:(?:style|align|bgcolor|class|width|rowspan|colspan)\s*=\s*"?[^|"]*"?\s*)+\|(?!\|)', '', c) for c in cel]
            if len(cel) < heads.index('О') + 1:
                continue
            d = {h: limpa(cel[k]) for k, h in enumerate(heads) if k < len(cel)}
            try:
                if 'Мячи' in d:
                    gp, gc = re.split(r'[-–:—]', re.sub(r'\s', '', d['Мячи']))[:2]
                else:
                    gp, gc = d.get('ЗМ') or d.get('Заб'), d.get('ПМ') or d.get('Проп')
                r = dict(j=num(d['И']), v=num(d['В']), e=num(d['Н']), d=num(d['П']), gp=num(gp), gc=num(gc), pts=num(d['О']))
                if None in (r['j'], r['v'], r['e'], r['d'], r['gp'], r['gc']):
                    continue
            except Exception:
                continue
            alvo, rot = link(cel[iC])
            if not alvo:
                continue
            pos = None
            for k, v in {'Gold': 1, 'Silver': 2, 'Bronze': 3}.items():
                if k in cel[0] and ('Файл' in cel[0] or 'File' in cel[0]):
                    pos = v
            if pos is None:
                pos = num(limpa(cel[0]).split('|')[-1])
            r.update(pos=pos, alvo=alvo, rot=rot)
            rows.append(r)
        if rows:
            out.append(rows)
    return out


def carregar(slug, pref):
    eds = [e['temporada'] for e in csv.DictReader(open(f'data/coleta/{slug}/pacote/edicoes.csv', encoding='utf-8'))]
    todas = {}
    for t in eds:
        try:
            w = json.load(open(f"data/cache/revisao/{pref}/ruwiki_{t.replace('/', '-')}.json", encoding='utf-8'))['parse']['wikitext']
        except Exception:
            continue
        todas[t] = tabelas(w)
    return eds, todas


if __name__ == '__main__':
    slug = sys.argv[1]
    pref = {'kaz-1': 'KAZ1', 'geo-1': 'GEO1'}[slug]
    cf = defaultdict(list)
    for r in csv.DictReader(open(f'data/coleta/{slug}/pacote/classificacao_final.csv', encoding='utf-8')):
        cf[r['temporada']].append(r)
    eds, todas = carregar(slug, pref)
    voto = defaultdict(Counter)
    for t, tbs in todas.items():
        for tb in tbs:
            for r in tb:
                for p in cf[t]:
                    if (int(p['vitorias']), int(p['empates']), int(p['derrotas']), int(p['gols_pro']), int(p['gols_contra'])) == (r['v'], r['e'], r['d'], r['gp'], r['gc']):
                        voto[(t, r['alvo'])][p['clube']] += 1
    # mapa global pelo alvo, com o voto de todas as temporadas
    glob = defaultdict(Counter)
    for (t, a), c in voto.items():
        glob[a].update(c)
    mapa = {a: c.most_common(1)[0][0] for a, c in glob.items()}
    def mt(t, a):
        c = voto.get((t, a))
        return c.most_common(1)[0][0] if c else mapa.get(a, a)
    print('# mapa ru -> chave (votos):')
    for a, c in sorted(glob.items()):
        print(f'#   {a} -> {dict(c.most_common(3))}')
    tot = Counter()
    for t in eds:
        if t not in todas:
            print(f'## {t}: sem página ru')
            tot['sem página'] += 1
            continue
        fin = sorted(cf[t], key=lambda r: int(r['posicao']))
        fin_j = list(fin)
        tbs = todas[t]
        clubes_fin = {p['clube'] for p in fin_j}
        melhor = None
        for i in range(len(tbs)):
            for k in range(i + 1, min(i + 3, len(tbs)) + 1):
                junta = [r for tb in tbs[i:k] for r in tb]
                cl = {mt(t, r['alvo']) for r in junta}
                if len(junta) == len(fin_j) and cl == clubes_fin:
                    melhor = junta
        if melhor is None:
            print(f'## {t}: nenhuma tabela ru com os {len(fin_j)} clubes; tabelas: {[len(x) for x in tbs]}')
            for tb in tbs:
                print('   ', [(r['pos'], mt(t, r['alvo']), r['pts']) for r in tb])
            tot['sem tabela casada'] += 1
            continue
        dif = []
        for p, r in zip(fin_j, melhor):
            ck = mt(t, r['alvo'])
            pn = (int(p['jogos']), int(p['vitorias']), int(p['empates']), int(p['derrotas']), int(p['gols_pro']), int(p['gols_contra']), int(p['pontos']))
            rn = (r['j'], r['v'], r['e'], r['d'], r['gp'], r['gc'], r['pts'])
            if ck != p['clube']:
                dif.append(f"  {p['posicao']}º pacote {p['clube']} {pn} | ru {r['rot']} ({ck}) {rn}")
            elif pn != rn:
                dif.append(f"  {p['posicao']}º {p['clube']}: pacote {pn} | ru {rn}")
        tot['iguais' if not dif else 'diferentes'] += 1
        print(f"## {t}: {len(fin_j)} clubes; {'IGUAL' if not dif else str(len(dif)) + ' linhas diferentes'}")
        for d in dif:
            print(d)
    print('TOTAL', dict(tot))
