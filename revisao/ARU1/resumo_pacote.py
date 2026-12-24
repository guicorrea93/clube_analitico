"""Revisão do grupo de 24/12/2026: resumo do PACOTE de uma liga (números da ficha e uma linha por edição: campeão, vice,
jogos, jogos com placar, linhas de classificação, rebaixados, acessos, artilheiro). Também confere gols com autor x placar.
Só leitura. Uso (raiz): python -I revisao/ARU1/resumo_pacote.py <slug>   (saída em revisao/<PREFIXO>/resumo_pacote.txt)"""
import csv, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding='utf-8')
SLUG = sys.argv[1]
P = f'data/coleta/{SLUG}/pacote/'


def ler(n):
    return list(csv.DictReader(open(P + n, encoding='utf-8')))


eds, js, cf, gl, art, cl = (ler(n) for n in ('edicoes.csv', 'partidas.csv', 'classificacao_final.csv', 'gols.csv',
                                               'artilheiros.csv', 'clubes.csv'))
print(f'{SLUG}: {len(eds)} edições, {len(js)} jogos ({sum(1 for j in js if j["gols_mandante"] != "")} com placar), '
      f'{len(cl)} clubes, {len(gl)} gols com autor, {len(art)} artilheiros, {len(cf)} linhas de classificação')
print('resultado_especial:', Counter(j['resultado_especial'] for j in js))
print('jogos sem data:', sum(1 for j in js if not j['data']), '| com pênaltis:', sum(1 for j in js if j['penaltis_mandante']))
print('situações:', Counter(r['situacao'] for r in cf))
print('países dos clubes:', Counter(c['pais'] for c in cl))
pj = defaultdict(list)
for j in js:
    pj[j['temporada']].append(j)
pc = defaultdict(list)
for r in cf:
    pc[r['temporada']].append(r)
pa = defaultdict(list)
for a in art:
    pa[a['temporada']].append(f"{a['jogador']} ({a['clube']}) {a['gols']}")
print('\ntemporada | campeão | vice | jogos/placar | classif. | rebaixados | acesso | formato | artilheiro')
for e in eds:
    t = e['temporada']
    j = pj[t]
    reb = [r['clube'] for r in pc[t] if 'rebaix' in r['situacao']]
    ac = [r['clube'] for r in pc[t] if 'acesso' in r['situacao'] or 'promov' in r['situacao']]
    print(f"{t} | {e['campeao'] or '-'} | {e['vice'] or '-'} | {len(j)}/{sum(1 for x in j if x['gols_mandante'] != '')} | "
          f"{len(pc[t])} | {', '.join(reb) or '-'} | {', '.join(ac) or '-'} | {e['formato']} | {'; '.join(pa[t]) or '-'}")
# gols com autor x placar
J = {j['id']: j for j in js}
g = Counter((r['partida_id'], r['clube']) for r in gl)
ruins = []
for (pid, c), n in g.items():
    j = J.get(pid)
    if not j:
        ruins.append(('gol de jogo inexistente', pid, c)); continue
    lim = j['gols_mandante'] if c == j['mandante'] else (j['gols_visitante'] if c == j['visitante'] else None)
    if lim is None:
        ruins.append(('gol de clube fora do jogo', pid, c))
    elif lim == '' or n > int(lim):
        ruins.append(('autores > placar', pid, c, n, lim, j['mandante'], j['visitante']))
print('\ngols com autor: problemas', len(ruins), ruins[:20])
lixo = [r['jogador'] for r in gl if any(x in r['jogador'] for x in ('(', ')', '[', ']', ';', ':', '  ', '?')) or len(r['jogador']) > 40]
print('autores com caractere suspeito:', len(lixo), Counter(lixo).most_common(15))
