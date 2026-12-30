"""Revisão JOR1 (30/12/2026): campeões do pacote (commit 99cf6ae9f) x a lista "سجل الأبطال" da Wikipédia ar (que cita a
federação, jfa.jo), cache data/cache/revisao/JOR1/ar_jpl.json. Uso: python -I revisao/JOR1/campeoes.py <pasta>"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
w = json.load(open('data/cache/revisao/JOR1/ar_jpl.json', encoding='utf-8'))['parse']['wikitext']['*']
w = w[w.find('== سجل الأبطال =='):w.find('== إحصائيات البطولة')]
AR = {'الفيصلي': 'Al-Faisaly de Amman', 'الأهلي': 'Al-Ahli de Amman', 'الجزيرة': 'Al-Jazeera de Amman', 'نادي الأردن': 'Jordan Club',
      'الوحدات': 'Al-Wehdat', 'الرمثا': 'Al-Ramtha', 'عمان': 'Amman', 'الحسين': 'Al-Hussein de Irbid', 'شباب الأردن': 'Shabab Al-Ordon',
      'الحسين إربد': 'Al-Hussein de Irbid', 'الضفتين': 'Al-Wehdat'}
lista = {}
for lin in w.split('\n|-'):
    m = re.search(r'\|\|\s*\[\[[^\]|]*\|(\d{4}(?:[-–/]\d{2,4})?)\]\]\s*\|\|(.*)', lin, re.S)
    if not m:
        m2 = re.search(r'\|\|\s*(\d{4}(?:[-–/]\d{2,4})?)\s*\|\|(.*)', lin, re.S)
        if not m2: continue
        m = m2
    temp, cel = m.group(1), m.group(2)
    nomes = re.findall(r'\[\[(?!ملف)[^\]|]*\|([^\]]+)\]\]', cel) or [re.sub(r"[\[\]']", '', cel).strip()]
    lista[temp] = nomes[0].strip()
def k(t):
    t = t.replace('–', '-').replace('/', '-')
    m = re.match(r'(\d{4})-(\d{2,4})$', t)
    return (m.group(1), m.group(2)[-2:]) if m else (t,)
L = {k(t): (t, AR.get(n, n)) for t, n in lista.items()}
ok = n = 0
for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')):
    t = e['temporada']; kk = k(t)
    if kk not in L:
        print(f"{t}: sem linha na ar (pacote {e['campeao'] or '—'})"); continue
    n += 1; t2, c = L[kk]
    if c == (e['campeao'] or '—'): ok += 1
    else: print(f"{t}: pacote {e['campeao'] or '—'} | ar ({t2}) {c}")
print(f'comparadas {n}: {ok} iguais; linhas da ar: {len(lista)}')
