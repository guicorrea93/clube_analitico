"""Revisão BHR1 (30/12/2026): campeões do pacote (pasta dada, commit 8e36434a8) contra a lista "قائمة الأبطال" da Wikipédia
ar (data/cache/revisao/BHR1/arwiki_liga.json). Uso (raiz): python -I revisao/BHR1/campeoes_ar.py <pasta do pacote>"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
t = json.load(open('data/cache/revisao/BHR1/arwiki_liga.json', encoding='utf-8'))['parse']['wikitext']['*']
t = t[t.find('== قائمة الأبطال =='):t.find('== الأبطال ==')]
AR = {'المحرق': 'Al-Muharraq', 'النصر': 'Al-Nasr (Bahrein)', 'البحرين': 'Bahrain Club', 'الأهلي': 'Al-Ahli de Manama',
      'نادي الأهلي': 'Al-Ahli de Manama', 'العربي': 'Al-Najma de Manama', 'الحالة': 'Al-Hala', 'الرفاع الغربي': 'Al-Riffa',
      'الرفاع': 'Al-Riffa', 'الرفاع الشرقي': 'East Riffa', 'البسيتين': 'Busaiteen', 'الحد': 'Al-Hidd', 'المالكية': 'Malkiya',
      'الخالدية': 'Al-Khaldiya'}
eds = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
ok = 0
for m in re.finditer(r'\*\s*\[\[[^|]*\|(\d{4})[-–](\d{4})\]\]:\s*\[\[[^|]*\|([^\]]+)\]\]', t):
    temp = f"{m.group(1)}/{m.group(2)[2:]}"
    ar = AR.get(m.group(3).strip(), '?' + m.group(3))
    pk = eds.get(temp, {}).get('campeao', 'SEM EDIÇÃO')
    if ar == pk:
        ok += 1
    else:
        print('DIF', temp, 'pacote:', pk, '| ar:', ar)
print('iguais:', ok)
