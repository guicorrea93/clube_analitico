"""Revisão MAC1 (02/01/2027): datas e placares do pacote x as caixas de jogo ("Football box", com o relatório da federação,
macaufa.com) dos artigos de temporada da Wikipédia en que a coleta baixou (data/coleta/mac-1/wikipedia/temporadas/).
Casa pelo par de clubes sem ordem e pelo placar; diz quando a data difere. Os nomes da Wikipédia viram os do pacote por
uma lista curta de grafias (abaixo) e pela palavra principal.
Uso (raiz): python -I revisao/MAC1/datas_caixas.py <pasta do pacote> <ano> [...]"""
import csv, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
pac = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)
GRAFIA = {'chaopakkei': 'Must IPO', 'cpk': 'Must IPO', 'chengfung': 'Ching Fung', 'chingfung': 'Ching Fung',
          'policia': 'Polícia de Segurança Pública', 'alfandega': 'Serviços de Alfândega', 'kai': 'Ka I',
          'windsorarchkai': 'Ka I', 'benficademacau': 'Benfica de Macau', 'sportingdemacau': 'Sporting de Macau', 'sportingclubedemacau': 'Sporting de Macau',
          'macaou23': 'MFA Development', 'mfadevelopment': 'MFA Development', 'desenvolvimento': 'MFA Development'}


def k(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]', '', s)


def nome(w, clubes):
    w = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', w).strip()
    if k(w) in GRAFIA:
        return GRAFIA[k(w)]
    for c in clubes:
        if k(c) == k(w) or k(w) in k(c) or k(c) in k(w):
            return c
    return w


for ano in sys.argv[2:]:
    t = open(f'data/coleta/mac-1/wikipedia/temporadas/{ano}.txt', encoding='utf-8').read()
    J = pac[ano]
    clubes = {x for j in J for x in (j['mandante'], j['visitante'])}
    n = ig = 0
    difs = []
    for b in re.split(r'\{\{[Ff]ootball box', t)[1:]:
        d = re.search(r'Start date\|(\d+)\|(\d+)\|(\d+)', b)
        t1 = re.search(r'\|\s*team1\s*=\s*([^\n]*)', b); t2 = re.search(r'\|\s*team2\s*=\s*([^\n]*)', b)
        sc = re.search(r'\|\s*score\s*=\s*(\d+)\s*[–-]\s*(\d+)', b)
        if not (d and t1 and t2 and sc):
            continue
        data = f'{int(d.group(1)):04d}-{int(d.group(2)):02d}-{int(d.group(3)):02d}'
        a, c = nome(t1.group(1), clubes), nome(t2.group(1), clubes)
        g = (int(sc.group(1)), int(sc.group(2)))
        cand = [j for j in J if {j['mandante'], j['visitante']} == {a, c} and j['gols_mandante'] != '' and
                ((int(j['gols_mandante']), int(j['gols_visitante'])) if j['mandante'] == a else (int(j['gols_visitante']), int(j['gols_mandante']))) == g]
        if not cand:
            difs.append(f'SEM PAR {data} {a} {g[0]}-{g[1]} {c}')
            continue
        n += 1
        if any(j['data'] == data for j in cand):
            ig += 1
        else:
            j = cand[0]
            difs.append(f"DATA {j['id']} pacote {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} | caixa {data}")
    print(f'{ano}: {n} caixas casadas, data igual em {ig}')
    for x in difs:
        print('   ', x)
