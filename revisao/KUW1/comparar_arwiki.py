"""Revisão KUW1 (30/12/2026): compara a ordem da classificação final do pacote (extraído do commit 38c81fa11) com a
tabela (ou a lista "ترتيب الفرق") dos artigos de temporada da Wikipédia em árabe (fonte que a coleta não usou), e o
campeão e o vice. Cache: data/cache/revisao/KUW1/ar_<ano>.json. Só leitura.
Uso (raiz): python -I revisao/KUW1/comparar_arwiki.py <pasta do pacote>"""
import csv, glob, json, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
AR = {'النادي العربي (الكويت)': 'Al-Arabi de Kuwait City', 'نادي العربي (الكويت)': 'Al-Arabi de Kuwait City', 'النادي العربي': 'Al-Arabi de Kuwait City',
      'نادي القادسية (الكويت)': 'Al-Qadsia de Kuwait City', 'نادي الكويت': 'Al-Kuwait', 'نادي كاظمة': 'Kazma',
      'نادي السالمية': 'Al-Salmiya', 'نادي الفحيحيل': 'Al-Fahaheel', 'نادي اليرموك (الكويت)': 'Al-Yarmouk de Mishref',
      'نادي التضامن (الكويت)': 'Al-Tadamon de Farwaniya', 'نادي النصر (الكويت)': 'Al-Nasr de Jleeb Al-Shuyoukh',
      'نادي الشباب (الكويت)': 'Al-Shabab de Ahmadi', 'نادي خيطان': 'Khaitan', 'نادي الساحل (الكويت)': 'Al-Sahel de Abu Halifa',
      'نادي الجهراء': 'Al-Jahra', 'نادي الصليبخات': 'Al-Sulaibikhat', 'نادي برقان': 'Burgan', 'نادي برقان (الكويت)': 'Burgan'}
cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
ed = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
tot = defaultdict(int)
for f in sorted(glob.glob('data/cache/revisao/KUW1/ar_[0-9]*.json')):
    a = int(re.search(r'ar_(\d{4})', f).group(1)); tp = f'{a}/{str(a + 1)[2:]}'
    t = json.load(open(f, encoding='utf-8'))['parse']['wikitext']['*']
    ordem = []
    if 'team_order' in t:
        m = re.search(r'team_order\s*=\s*([^\n|]+)', t)
        cods = [c.strip() for c in m.group(1).split(',')]
        for c in cods:
            mm = re.search(r'name_' + c + r'\s*=\s*\[\[([^|\]]+)', t)
            ordem.append(AR.get(mm.group(1).strip(), '?' + mm.group(1)) if mm else '?' + c)
    else:
        i = t.find('ترتيب'); i = i if i >= 0 else t.find('{| class="wikitable"')
        for lk in re.findall(r'\[\[([^|\]]+)', t[i:]):
            lk = lk.strip()
            if lk in AR and AR[lk] not in ordem:
                ordem.append(AR[lk])
            if len(ordem) >= len(cf.get(tp, [])):
                break
    pac = [r['clube'] for r in sorted(cf.get(tp, []), key=lambda r: int(r['posicao']))]
    n = min(len(ordem), len(pac))
    iguais = sum(1 for x, y in zip(ordem, pac) if x == y)
    e = ed.get(tp, {})
    vice_ar = ordem[1] if len(ordem) > 1 else ''
    st = 'ok' if iguais == n else 'DIF'
    print(f'{tp}: {iguais}/{n} posições iguais; 1º ar {ordem[:1]} pacote {e.get("campeao")}; 2º ar {vice_ar} pacote vice {e.get("vice")} [{st}]')
    if iguais != n:
        print('    ar     :', ordem); print('    pacote :', pac)
    tot['linhas'] += n; tot['iguais'] += iguais; tot['temporadas'] += 1
    tot['vice igual'] += vice_ar == e.get('vice'); tot['campeao igual'] += bool(ordem) and ordem[0] == e.get('campeao')
print(dict(tot))
