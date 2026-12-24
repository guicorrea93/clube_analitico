"""Revisão GRN1 (24/12/2026, revisor cc): efeitos do commit 56be6d25 no pacote (contra o commit anterior do pacote): jogos
(casados por temporada + fase + mandante + visitante + fonte_id), datas que sumiram/mudaram, observações novas, edições,
classificação (situação) e placares. Só leitura (git show).
Uso (raiz): python -I revisao/GRN1/cc_regressao.py <slug> <commit_antes> [commit_depois=56be6d25]"""
import csv, io, subprocess, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
S, A = sys.argv[1], sys.argv[2]
D = sys.argv[3] if len(sys.argv) > 3 else '56be6d25'


def ler(c, n):
    t = subprocess.run(['git', 'show', f'{c}:data/coleta/{S}/pacote/{n}'], capture_output=True).stdout.decode('utf-8')
    return list(csv.DictReader(io.StringIO(t)))


def chave(j):
    return (j['temporada'], j['mandante'], j['visitante'], j['fonte_id'])


ja = {chave(j): j for j in ler(A, 'partidas.csv')}
jd = {chave(j): j for j in ler(D, 'partidas.csv')}
print('jogos antes', len(ja), 'depois', len(jd))
for k in sorted(set(ja) - set(jd)):
    print('SAIU', k, ja[k]['data'], ja[k]['gols_mandante'], ja[k]['gols_visitante'], ja[k]['observacao'][:80])
for k in sorted(set(jd) - set(ja)):
    print('ENTROU', k, jd[k]['data'], jd[k]['gols_mandante'], jd[k]['gols_visitante'], jd[k]['observacao'][:80])
cnt = Counter()
for k in sorted(set(ja) & set(jd)):
    a, d = ja[k], jd[k]
    for c in ('data', 'gols_mandante', 'gols_visitante', 'resultado_especial', 'fase', 'grupo', 'rodada', 'observacao'):
        if a[c] != d[c]:
            cnt[(k[0], c)] += 1
            print('MUDOU', c, k, '|', a[c][:90], '->', d[c][:90])
print(cnt)
ca = {(r['temporada'], r['clube']): r for r in ler(A, 'classificacao_final.csv')}
cd = {(r['temporada'], r['clube']): r for r in ler(D, 'classificacao_final.csv')}
for k in sorted(set(ca) | set(cd)):
    a, d = ca.get(k), cd.get(k)
    if not a or not d:
        print('CLASSIF', 'só antes' if a else 'só depois', k); continue
    for c in ('posicao', 'situacao', 'jogos', 'pontos', 'ajuste_pontos'):
        if a[c] != d[c]:
            print('CLASSIF MUDOU', c, k, a[c], '->', d[c])
ea = {r['temporada']: r for r in ler(A, 'edicoes.csv')}
ed = {r['temporada']: r for r in ler(D, 'edicoes.csv')}
for t in sorted(set(ea) | set(ed)):
    a, d = ea.get(t), ed.get(t)
    if a != d:
        print('EDIÇÃO', t, {c: (a or {}).get(c, '-') + ' -> ' + (d or {}).get(c, '-') for c in (a or d) if (a or {}).get(c) != (d or {}).get(c)})
