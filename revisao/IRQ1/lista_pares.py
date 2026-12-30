"""Revisão IRQ1 (30/12/2026): lê, com um leitor próprio, a lista da RSSSF de 1979/80 e 1989/90 (os dois jogos do par numa
linha: "[d1, d2] A s1 s2 B") e compara com o pacote do commit 163fa383c (extraído numa pasta): data, mando, placar.
Calcula também a tabela nas duas leituras possíveis do 2º placar (do ponto de vista do 1º clube ou do mandante do 2º
jogo) contra a tabela final da RSSSF. Uso (raiz): python -I revisao/IRQ1/lista_pares.py <pasta do pacote>"""
import csv, re, sys, html
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
MES = {m: i for i, m in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(), 1)}
APEL = {  # nome curto da lista -> nome do pacote
 'Zawraa': 'Al-Zawraa', 'Shurta': 'Al-Shorta', 'Minaa': 'Al-Minaa', 'Talaba': 'Al-Talaba', 'Shabab': 'Al-Shabab de Baghdad',
 'Tijara': 'Al-Tijara', 'Amana': 'Amanat Baghdad', 'Bahri': 'Al-Bahri', 'Jaish': 'Al-Jaish', 'Tayaran': 'Al-Quwa Al-Jawiya',
 'Sinaa': 'Al-Sinaa', 'Salah Aldeen': 'Salahaddin', 'Rasheed': 'Al-Rasheed', 'Silaikh': 'Al-Sulaikh', 'Samaraa': 'Samarra',
 'Arbeel': 'Erbil', 'Naft': 'Al-Naft', 'Najaf': 'Al-Najaf'}
pac = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)
for temp, arq, a0 in (('1979/80', 'iraq80', 1979), ('1989/90', 'iraq90', 1989)):
    t = html.unescape(re.sub(r'<[^>]+>', '', open(f'data/coleta/irq-1/rsssf/{arq}.html', encoding='latin-1').read()))
    t = t.split('Iraqi Cup')[0]
    lin = re.findall(r'^\[([^\]]*)\][ \t]+(.+?)[ \t]+(\d+)-(\d+)[ \t]+(\d+)-(\d+)[ \t]+(\S.*?)[ \t]*(\[.*)?$', t, re.M)
    def dt(s, ano0):
        s = s.strip()
        m = re.match(r'([A-Z][a-z]{2})\s+(\d+)', s)
        if not m: return ''
        mm = MES[m.group(1)]
        return f"{ano0 + (1 if mm < 7 else 0)}-{mm:02d}-{int(m.group(2)):02d}"
    nossos = []
    for d, a, g1, g2, h1, h2, b, nota in lin:
        b = re.sub(r'\s+\[.*', '', b).strip()
        A, B = APEL[a.strip()], APEL[b.strip()]
        d1, d2 = (d.split(',') + [''])[:2]
        nossos.append((dt(d1, a0), A, B, int(g1), int(g2), nota))
        nossos.append((dt(d2, a0), B, A, int(h2), int(h1), nota))  # leitura "do 1º clube": h1 = gols de A
    js = pac[temp]
    print(f'== {temp}: lista {len(lin)} pares = {len(nossos)} jogos; pacote {len(js)} jogos')
    chave = {(j['mandante'], j['visitante']): j for j in js}
    dif = 0
    for d, m, v, gm, gv, nota in nossos:
        j = chave.get((m, v))
        if not j:
            print('  falta no pacote:', d, m, v, gm, gv); dif += 1; continue
        if (j['data'], int(j['gols_mandante']), int(j['gols_visitante'])) != (d, gm, gv):
            print(f"  dif: lista {d} {m} {gm}-{gv} {v} | pacote {j['data']} {j['gols_mandante']}-{j['gols_visitante']} obs={j['observacao'][:90]}")
            dif += 1
    print('  diferenças lista x pacote:', dif)
    # tabela nas duas leituras
    tab_rsssf = re.findall(r'^\s*\d+\.(.+?)\s+\(.*?\)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)', t.split('NB:')[0], re.M)
    for leitura in ('1º clube', 'mandante'):
        tb = defaultdict(lambda: [0] * 6)
        for d, a, g1, g2, h1, h2, b, nota in lin:
            b = re.sub(r'\s+\[.*', '', b).strip(); A, B = APEL[a.strip()], APEL[b.strip()]
            jogos = [(A, B, int(g1), int(g2))]
            jogos.append((B, A, int(h2), int(h1)) if leitura == '1º clube' else (B, A, int(h1), int(h2)))
            for m, v, x, y in jogos:
                for c, p, q in ((m, x, y), (v, y, x)):
                    r = tb[c]; r[0] += 1; r[4] += p; r[5] += q
                    r[1 if p > q else 2 if p == q else 3] += 1
        bate = 0
        for nome, *num in tab_rsssf:
            n = nome.strip().replace('Al-', '')
            c = APEL.get(n) or APEL.get({'Shurta': 'Shurta', 'Salahaddin': 'Salah Aldeen', 'Amana': 'Amana', 'Silaikh': 'Silaikh'}.get(n, n))
            num = list(map(int, num))[:6]
            ok = tb[c] == num
            bate += ok
            if not ok and leitura == '1º clube':
                print(f'  tabela ({leitura}) {c}: RSSSF {num} x lista {tb[c]}')
        print(f'  leitura {leitura}: {bate} de {len(tab_rsssf)} linhas da tabela batem')
