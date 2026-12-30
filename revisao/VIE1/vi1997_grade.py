"""Revisão VIE1 (30/12/2026): lê a grade de jogos (ida e volta numa linha) da Wikipédia vi de 1997 (cópia da coleta em
data/coleta/vie-1/wikipedia/vi/1997.txt) e compara com os jogos do pacote extraído do commit. Só leitura.
Uso (raiz): python -I revisao/VIE1/vi1997_grade.py <pasta do pacote>"""
import csv, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
NOME = {'Đồng Tháp': 'Đồng Tháp', 'An Giang': 'An Giang', 'Lâm Đồng': 'Lâm Đồng', 'Khánh Hòa': 'Khánh Hòa (1976)', 'Sông Lam Nghệ An': 'Sông Lam Nghệ An',
        'Câu lạc bộ Quân đội': 'Thể Công-Viettel', 'Hải Quan': 'Hải Quan', 'Cảng Sài Gòn': 'Thành phố Hồ Chí Minh', 'Vĩnh Long': 'Vĩnh Long',
        'Công an Thành phố Hồ Chí Minh': 'Công An TP Hồ Chí Minh (1979)', 'Công an Hà Nội': 'Công An Hà Nội (1956)', 'Công an Hải Phòng': 'Hải Phòng'}
def nome(s):
    m = re.findall(r'\[\[[^|\]]*\|([^\]]*)\]\]', s)
    return NOME.get((m[0] if m else s).strip(), (m[0] if m else s).strip())
vi = {}
for l in open('data/coleta/vie-1/wikipedia/vi/1997.txt', encoding='utf-8'):
    c = [x.strip() for x in l.split('||')]
    if len(c) >= 6 and c[3] == '-' and re.match(r'\d+-\d+', c[1]) and re.match(r'\d+-\d+', c[5]):
        a, b = nome(c[2]), nome(c[4])
        x, y = map(int, re.match(r'(\d+)-(\d+)', c[1]).groups()); vi[(a, b)] = (x, y)
        x2, y2 = map(int, re.match(r'(\d+)-(\d+)', c[5]).groups()); vi[(b, a)] = (y2, x2)
pk = {(j['mandante'], j['visitante']): (int(j['gols_mandante']), int(j['gols_visitante'])) for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')) if j['temporada'] == '1997'}
print('vi', len(vi), 'pacote', len(pk))
for k in sorted(set(vi) | set(pk)):
    if vi.get(k) != pk.get(k):
        print(k, 'vi', vi.get(k), 'pacote', pk.get(k))
