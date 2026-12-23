"""Revisão NZL2 (23/12/2026): para cada linha de tabela em que o pacote (tabela publicada do Ultimate NZ Soccer) e a RSSSF
divergem, mostra também a tabela calculada dos jogos do pacote (pontos 2/3 por vitória da edição, sem ajuste).
Diz qual das duas fontes fecha com os jogos. Só leitura. Uso (raiz): python -I revisao/NZL2/tres_vias.py
Saída: revisao/NZL2/tres_vias.txt
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(Path('revisao/NZL2').resolve()))
import rsssf_tabelas as rt  # noqa: E402  (roda a comparação e deixa rt.linhas_out)

P = Path('data/coleta/nzl-2/pacote')
eds = {r['temporada']: r for r in csv.DictReader(open(P / 'edicoes.csv', encoding='utf-8'))}
calc = defaultdict(lambda: [0] * 7)
ngrupo = defaultdict(int)
for j in csv.DictReader(open(P / 'partidas.csv', encoding='utf-8')):
    if j['gols_mandante'] == '':
        continue
    pv = int(eds[j['temporada']]['pontos_vitoria'])
    g = (int(j['temporada']), j['grupo'] or j['fase'])
    ngrupo[g] += 1
    a, b = int(j['gols_mandante']), int(j['gols_visitante'])
    for c, gp, gc in ((j['mandante'], a, b), (j['visitante'], b, a)):
        t = calc[(g, c)]
        t[0] += 1
        t[4] += gp
        t[5] += gc
        if gp > gc:
            t[1] += 1
            t[6] += pv
        elif gp == gc:
            t[2] += 1
            t[6] += 1
        else:
            t[3] += 1

out = []
cont = defaultdict(int)
for ano, grupo, pos, clube, pac, rs, cab in rt.linhas_out:
    if pac == 'sem par na RSSSF':
        continue
    g = (ano, grupo)
    if ngrupo[g] == 0:
        veredito = 'grupo sem jogos no pacote'
        c = None
    else:
        c = calc[(g, clube)]
        pa = list(map(int, pac.split('/')))
        rb = list(map(int, rs.split(' ')[-1].split('/')))
        # compara J, V, E, D, GP, GC (pontos podem ter dedução)
        ok_p = pa[:6] == c[:6]
        ok_r = rb[:6] == c[:6]
        veredito = ('RSSSF fecha com os jogos' if ok_r and not ok_p else
                    'pacote fecha com os jogos' if ok_p and not ok_r else
                    'as duas fecham (só pontos/posição)' if ok_p and ok_r else 'nenhuma fecha com os jogos')
    cont[veredito] += 1
    out.append(f"{ano}\t{grupo}\t{pos}\t{clube}\tpacote {pac}\tRSSSF {rs}\tjogos {'/'.join(map(str, c)) if c else '-'}\t{veredito}")
with open('revisao/NZL2/tres_vias.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n\n' + str(dict(cont)) + '\n')
print(dict(cont))
