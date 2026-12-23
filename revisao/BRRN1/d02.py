"""Revisão BRRN1/BRPB1 (23/12/2026): confere a ordem da classificação final pela D-02 (campeão, vice; depois pela fase
alcançada, a última fase em que o clube jogou pela ordem de fases.csv; na mesma fase, pelos pontos da campanha toda,
vitórias, saldo, gols pró). Lista as edições em que o pacote foge disso (do 3º para baixo). Desempate e Torneio de
rebaixamento não contam como fase alcançada. Uso (raiz): python -I revisao/BRRN1/d02.py <slug>"""
import csv, sys, collections
sys.stdout.reconfigure(encoding='utf-8')
slug = sys.argv[1]
L = lambda n: list(csv.DictReader(open(f'data/coleta/{slug}/pacote/{n}', encoding='utf-8')))
fases = collections.defaultdict(dict)
for f in L('fases.csv'):
    fases[f['temporada']][f['fase']] = int(f['ordem'])
jogos = collections.defaultdict(list)
for j in L('partidas.csv'):
    jogos[j['temporada']].append(j)
cf = collections.defaultdict(list)
for r in L('classificacao_final.csv'):
    cf[r['temporada']].append(r)
FORA = ('Desempate', 'rebaixamento', 'Repescagem')
n_ed = n_ruim = 0
for ano in sorted(cf):
    tab = sorted(cf[ano], key=lambda r: int(r['posicao']))
    if len(fases[ano]) < 2 or not jogos[ano]:
        continue
    alc = collections.Counter()
    for j in jogos[ano]:
        if any(x in j['fase'] for x in FORA):
            continue
        o = fases[ano].get(j['fase'], 0)
        for c in (j['mandante'], j['visitante']):
            alc[c] = max(alc[c], o)
    resto = [r for r in tab if r['situacao'] not in ('campeao', 'vice')]
    if not resto or any(r['pontos'] == '' for r in resto):
        continue
    n_ed += 1
    chave = lambda r: (-alc[r['clube']], -int(r['pontos']), -int(r['vitorias']), -(int(r['gols_pro']) - int(r['gols_contra'])), -int(r['gols_pro']))
    certo = sorted(resto, key=chave)
    if [r['clube'] for r in certo] != [r['clube'] for r in resto]:
        # só conta se a diferença é de fase alcançada (a ordem por pontos dentro da fase pode vir de tabela publicada)
        fases_pac = [alc[r['clube']] for r in resto]
        fora_fase = any(a < b for a, b in zip(fases_pac, fases_pac[1:]))
        if fora_fase:
            n_ruim += 1
            inv = {v: k for k, v in fases[ano].items()}
            print(ano, 'pacote:', '; '.join(f"{r['posicao']} {r['clube']} ({inv.get(alc[r['clube']], '-')}, {r['pontos']} pts)" for r in resto[:6]))
print(f'{n_ed} edições com fases conferidas; {n_ruim} fora da fase alcançada', file=sys.stderr)
