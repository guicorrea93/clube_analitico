"""Revisão VIE1 (30/12/2026): campeão, vice e 3º de cada edição do pacote (extraído do commit) contra a predefinição da
Wikipédia vi "Các đội đoạt huy chương Giải bóng đá Vô địch Quốc gia Việt Nam" (data/cache/revisao/VIE1/vi_huychuong.json).
Só leitura. Uso (raiz): python -I revisao/VIE1/campeoes_vi.py <pasta do pacote>"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
w = json.load(open('data/cache/revisao/VIE1/vi_huychuong.json', encoding='utf-8'))['parse']['wikitext']['*']
def nomes(c):
    c = re.sub(r'<sup>.*?</sup>|<small>.*?</small>|\'\'\'?|\{\{[^}]*\}\}', '', c)
    return [re.sub(r'.*\|', '', x) for x in re.findall(r'\[\[([^\]]*)\]\]', c)] or [c.strip()]
vi = {}
for row in w.split('|-')[1:]:
    cel = [x.strip() for x in row.split('\n|')[1:]]
    if len(cel) >= 3:
        m = re.search(r'\|(\d{4}(?:–\d{2})?)\]\]', cel[0])
        if m: vi[m.group(1).replace('–', '/')] = [nomes(x) for x in cel[1:4]]
EQ = {'Hà Nội (1956)': ['Tổng cục Đường sắt', 'Hà Nội ACB'], 'Công An Hà Nội (1956)': ['Công an Hà Nội'], 'Thể Công-Viettel': ['Quân đội', 'Thể Công', 'Viettel'],
      'Hải Quan': ['Hải Quan'], 'Nam Định': ['Hà Nam Ninh', 'Nam Định'], 'Sở Công nghiệp TP Hồ Chí Minh': ['Sở Công nghiệp'], 'Thành phố Hồ Chí Minh': ['Cảng Sài Gòn', 'Thành phố Hồ Chí Minh'],
      'Đà Nẵng': ['Đà Nẵng'], 'Đồng Tháp': ['Đồng Tháp'], 'Hải Phòng': ['Hải Phòng'], 'Công An TP Hồ Chí Minh (1979)': ['Công an Thành phố Hồ Chí Minh'],
      'Huế': ['Huế'], 'Sông Lam Nghệ An': ['Sông Lam'], 'Bình Dương': ['Bình Dương'], 'Long An': ['Long An'], 'Hoàng Anh Gia Lai': ['Hoàng Anh'],
      'Hà Nội': ['Hà Nội (2006)', 'Hà Nội T&T', 'T&T'], 'Quảng Nam': ['Quảng Nam'], 'Thanh Hóa': ['Thanh Hóa'], 'Công An Hà Nội': ['Công an Hà Nội'],
      'Bình Định': ['Bình Định'], 'Quân Khu Thủ Đô': ['Quân khu Thủ đô'], 'An Giang': ['An Giang']}
def bate(p, lst):
    if not p: return True
    return any(any(e.lower() in x.lower() for e in EQ.get(p, [p])) for x in lst)
cf = {}
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    if r['posicao'] == '3': cf[r['temporada']] = r['clube']
for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')):
    s = e['temporada']; k = s if s in vi else (s[:5] + s[-2:] if '/' in s else s)
    v = vi.get(k) or vi.get(s.split('/')[0][:4] + '/' + s.split('/')[1][-2:] if '/' in s else s)
    if not v: print(s, 'sem linha'); continue
    ok = [bate(e['campeao'], v[0]), bate(e['vice'], v[1]), bate(cf.get(s), v[2]) if len(v) > 2 else True]
    print(s, ' '.join('ok' if x else 'DIF' for x in ok), '| pacote:', e['campeao'] or '—', '/', e['vice'] or '—', '/', cf.get(s), '| vi:', v)
