"""Revisão GRN1 (24/12/2026): junta ao SCRATCH/RC6/achados_GRN1.csv (do revisor "cc", GRN1-001 a 017) os achados do 2º revisor
que não repetem os dele (de SCRATCH/RC6/achados_GRN1_rev2.csv), com ids novos no fim. A versão anterior fica em
SCRATCH/RC6/GRN1/achados_GRN1_antes_da_juncao.csv. Uso (raiz): python -I revisao/GRN1/juntar.py <SCRATCH>"""
import csv, re, sys
S = sys.argv[1] + '/RC6/'
base = list(csv.reader(open(S + 'GRN1/achados_GRN1_antes_da_juncao.csv', encoding='utf-8')))
cab, linhas = base[0], base[1:]
assert [l[0] for l in linhas] == [f'GRN1-{k:03d}' for k in range(1, 18)], 'o arquivo base mudou'
rev2 = {r[0]: r for r in list(csv.reader(open(S + 'achados_GRN1_rev2.csv', encoding='utf-8')))[1:]}
NOVOS = ['GRN1-105', 'GRN1-109', 'GRN1-111', 'GRN1-112', 'GRN1-115', 'GRN1-116', 'GRN1-119', 'GRN1-123', 'GRN1-122']
mapa = {'GRN1-101': 'GRN1-001', 'GRN1-102': 'GRN1-001', 'GRN1-103': 'GRN1-002', 'GRN1-104': 'GRN1-003', 'GRN1-106': 'GRN1-008',
        'GRN1-107': 'GRN1-009', 'GRN1-108': 'GRN1-004'}
for k, v in enumerate(NOVOS, len(linhas) + 1):
    mapa[v] = f'GRN1-{k:03d}'
for v in NOVOS:
    r = list(rev2[v])
    r[0] = mapa[v]
    r = [re.sub(r'GRN1-1\d\d', lambda m: mapa.get(m.group(0), m.group(0)), x) for x in r]
    if v == 'GRN1-109':
        r[6] = r[6].replace('| SUGESTÃO:', '(Revê o GRN1-017, nao-e-erro: a cay-1 não grava gols nesse caso.) | SUGESTÃO:')
    if v == 'GRN1-119':   # o ogol já está no GRN1-015: aqui o soccerway e a amostra de datas
        r[2] = 'C placares e datas (soccerway, fonte nova; datas do ogol)'
        r[6] = ('soccerway (fonte nova; os jogos vêm no "feed" embutido no HTML, revisao/GRN1/soccerway.py): 441 jogos de 2007, 2010, '
                '2023/24, 2024/25 e 2025 casados; 419 com o mesmo placar; 16 anulados de 2023/24 (o pacote guarda o placar na observação); '
                '2 W.O. com o placar de campo; 2 do par de mando trocado de 2024/25 (Camerhogne x Mount Rich: datas e placares batem, mando '
                'invertido); 1 "also reported 2-0" (2023/24); 1 diferente de verdade: 2025 St. John\'s 1-1 Hard Rock (soccerway 0-0). Com o '
                'ogol (GRN1-015), 1.360 de 1.635 jogos (83%) têm 2ª fonte: anos 1990 0 de 36, 2000 180 de 407, 2010 824 de 834, 2020 356 de '
                '358. Datas iguais (até 1 dia): 2007 90/90, 2008 90/90, 2010 84/84, 2011 90/90, 2012 89/89, 2013 86/88, 2014 86/90 (GRN1-018), '
                '2015 89/90, 2016 88/89, 2021/22 49/89 (GRN1-003), 2023/24 88/89, 2024/25 88/90, 2025 88/88; em 2017/18 e 2018/19 o ogol dá a '
                'data da rodada. Mandos trocados com par e placar iguais: 2010 (2, soccerway), 2011, 2013 (par Five Stars x Paradise), 2015 '
                '(ogol), 2024/25 (par). | SUGESTÃO: nada a mudar; o soccerway serve de 2ª fonte para 2007, 2010 e 2023/24 em diante.')
        r[7] = ('revisao/GRN1/soccerway.txt ; revisao/GRN1/comparar_ogol.txt ; https://ca.soccerway.com/grenada/premier-division-<temporada>/results/ '
                '(cache data/cache/revisao/GRN1/sw_*_results.html)')
    linhas.append(r)
with open(S + 'achados_GRN1.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(cab); w.writerows(linhas)
print(len(linhas), 'achados; novos:', {v: mapa[v] for v in NOVOS})
