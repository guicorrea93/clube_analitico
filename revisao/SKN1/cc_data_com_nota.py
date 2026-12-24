"""Revisão SKN1/BER1/BRB1 (24/12/2026): linhas da página em que o cabeçalho de data ("[Dec 11]") divide a linha com o fim de
uma nota da coluna da direita; mostra a data que o pacote deu aos jogos logo abaixo. Só leitura.
Uso (raiz): python -X utf8 -I revisao/SKN1/cc_data_com_nota.py <slug>"""
import csv, glob, os, re, sys
S = sys.argv[1]
sys.argv = ['x', S]
exec(open('revisao/SKN1/cc_notas.py', encoding='utf-8').read().split('AUT = ')[0])
por_linha = {}
for j in csv.DictReader(open(f'data/coleta/{S}/pacote/partidas.csv', encoding='utf-8')):
    m = re.fullmatch(r'rsssf:([^:]+):(\d+)', j['fonte_id'])
    if m:
        por_linha[(m.group(1), int(m.group(2)))] = j
for f in sorted(glob.glob(f'data/coleta/{S}/rsssf/*.html')):
    p = os.path.basename(f)[:-5]
    L = texto(f)
    for i, l in enumerate(L):
        if re.match(r'^\s*(Round \d+\s*)?\[[A-Z][a-z]{2}[a-z]* \d{1,2}(, \d{4})?\]\s{3,}\S', l):
            js = [por_linha.get((p, k)) for k in range(i + 1, i + 4)]
            js = [x for x in js if x]
            print(p, i, '|', l.strip()[:80], '| jogos abaixo:', [(x['temporada'], x['data'], x['mandante'], x['visitante']) for x in js[:2]])
