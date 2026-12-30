"""Revisão OMA1 (30/12/2026): compara a ordem da classificação final do pacote (extraído do commit db3f88213) com a tabela
dos artigos de temporada da Wikipédia em árabe (fonte que a coleta não usou), e o campeão e o vice. Os clubes da ar são
ligados ao pacote por palavras do título do artigo do clube. Cache: data/cache/revisao/OMA1/ar_<ano>.json. Só leitura.
Uso (raiz): python -I revisao/OMA1/comparar_arwiki.py <pasta do pacote>"""
import csv, glob, json, re, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
KW = [('أهلي سداب', 'Ahli Sidab'), ('الأهلي', 'Ahli Sidab'), ('سداب', 'Sidab'), ('ظفار', 'Dhofar'), ('فنجاء', 'Fanja'),
      ('النصر', 'Al-Nasr de Salalah'), ('السيب', 'Al-Seeb'), ('العروبة', 'Al-Oruba de Sur'), ('النهضة', 'Al-Nahda de Buraimi'),
      ('السويق', 'Al-Suwaiq'), ('مسقط', 'Muscat'), ('روي', 'Muscat'), ('صور', 'Sur'), ('نادي عمان', 'Oman Club'), ('عمان (عمان)', 'Oman Club'),
      ('الشباب', 'Al-Shabab de Barka'), ('صحار', 'Sohar'), ('صحم', 'Saham'), ('الخابورة', 'Al-Khaburah'), ('الرستاق', 'Al-Rustaq'),
      ('بهلا', 'Bahla'), ('عبري', 'Ibri'), ('مجيس', 'Majees'), ('مرباط', 'Mirbat'), ('الطليعة', "Al-Tali'aa"), ('صلالة', 'Salalah'),
      ('الاتحاد', 'Al-Ittihad de Salalah'), ('المصنعة', 'Al-Musannah'), ('السلام', 'Al-Salam de Sohar'), ('الوحدة', 'Al-Wahda de Sur'),
      ('جعلان', "Ja'lan"), ('بوشر', 'Bosher'), ('نزوى', 'Nizwa'), ('البشائر', 'Al-Bashaer de Omã'), ('المضيبي', 'Al-Mudhaibi'),
      ('سمائل', 'Samail'), ('البريمي', 'Buraimi'), ('قريات', 'Quriyat'), ('البستان', 'Al-Bustan'), ('الهلال', 'Salalah')]


def clube(lk):
    for k, v in KW:
        if k in lk:
            return v
    return None


cf = defaultdict(list)
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
ed = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
tot = defaultdict(int)
for f in sorted(glob.glob('data/cache/revisao/OMA1/ar_[0-9]*.json')):
    a = int(re.search(r'ar_(\d{4})', f).group(1)); tp = f'{a}/{str(a + 1)[2:]}'
    t = json.load(open(f, encoding='utf-8'))['parse']['wikitext']['*']
    ordem = []
    m = re.search(r'team_order\s*=\s*([^\n|]+)', t) or None
    cods = [c.strip() for c in m.group(1).split(',')] if m else [x for _, x in sorted((int(n), c) for n, c in re.findall(r'\|\s*team(\d+)\s*=\s*([A-Za-z]+)', t))]
    if cods:
        for c in cods:
            mm = re.search(r'name_' + c + r'\s*=\s*\[\[([^|\]]+)', t)
            ordem.append((clube(mm.group(1)) or '?' + mm.group(1)) if mm else '?' + c)
    else:
        i = t.find('wikitable')
        for b in re.findall(r'\{\|[^\n]*wikitable(.*?)\n\|\}', t, re.S):
            if re.search(r'نقا|النقاط', b):
                for lk in re.findall(r'\[\[([^|\]]+)', b):
                    c = clube(lk)
                    if c and c not in ordem:
                        ordem.append(c)
                break
    pac = [r['clube'] for r in sorted(cf.get(tp, []), key=lambda r: int(r['posicao']))]
    n = min(len(ordem), len(pac))
    iguais = sum(1 for x, y in zip(ordem, pac) if x == y)
    e = ed.get(tp, {})
    vice_ar = ordem[1] if len(ordem) > 1 else ''
    print(f'{tp}: {iguais}/{n} iguais; 1º ar {ordem[:1]} pacote {e.get("campeao")}; 2º ar {vice_ar} vice pacote {e.get("vice")} [{"ok" if iguais == n and n else "DIF"}]')
    if iguais != n or not n:
        print('    ar     :', ordem); print('    pacote :', pac)
    tot['temporadas'] += 1; tot['linhas'] += n; tot['iguais'] += iguais
    tot['vice igual'] += vice_ar == e.get('vice'); tot['campeao igual'] += bool(ordem) and ordem[0] == e.get('campeao')
print(dict(tot))
