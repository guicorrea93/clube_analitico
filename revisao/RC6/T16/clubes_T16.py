"""RC6/T16 (30/12/2026): os clubes de ca38f178 no banco (só leitura): Dom Pedro (1285) -> Real Brasília (D-187), 3º Distrito
(MT 1942), 1484/1495/1532 renomeados e o 12367 tirado. Também: referências órfãs a clube (todas as tabelas que citam clube_id),
nomes de exibição repetidos no mesmo país (com e sem acento/caixa) e clubes sem nenhuma referência.
Uso: python -I -X utf8 revisao/RC6/T16/clubes_T16.py"""
import sqlite3, unicodedata, collections
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
q = lambda s, *a: db.execute(s, a).fetchall()
def chave(s): return ' '.join(''.join(c if c.isalnum() else ' ' for c in unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).split())
for i in (1285, 12367, 1484, 1495, 1532):
    print(i, q('select clube_id,nome,regiao,cidade,escudo from clube where clube_id=?', i))
for n in ('Real Brasília', 'Dom Pedro', '3º Distrito', 'Atlético Três Corações', 'Atl. Três Corações', 'Nacional de Muriaé', 'Nacional Atl. Muriaé', '13 de Maio', '13 De Maio'):
    print(repr(n), q('select clube_id,nome,regiao,cidade,escudo from clube where nome=? collate nocase', n))
print('clube_nome Dom Pedro:', q("select clube_id,nome,fonte,ano_inicio,ano_fim,pacote from clube_nome where nome_chave like '%dom pedro%'"))
print('clube_nome 3o Distrito:', q("select clube_id,nome,fonte,ano_inicio,ano_fim,pacote from clube_nome where nome_chave like '%distrito%'"))
rb = q("select clube_id from clube where nome='Real Brasília'")[0][0]
print('Real Brasília id', rb, 'nomes', q('select nome,fonte,ano_inicio,ano_fim,pacote from clube_nome where clube_id=?', rb))
print('jogos do Real Brasília por competição:', q('''select c.slug, count(*) from partida p join edicao e using(edicao_id) join competicao c using(competicao_id)
    where ? in (p.mandante_id, p.visitante_id) group by 1''', rb))
for i in (1484, 1495, 1532):
    print(i, 'jogos:', q('''select c.slug, count(*) from partida p join edicao e using(edicao_id) join competicao c using(competicao_id)
    where ? in (p.mandante_id, p.visitante_id) group by 1''', i), 'nomes:', q('select nome,fonte,pacote from clube_nome where clube_id=?', i))
# órfãos
refs = [('partida', 'mandante_id'), ('partida', 'visitante_id'), ('gol', 'clube_id'), ('cartao', 'clube_id'), ('estatistica_partida', 'clube_id'),
        ('classificacao_rodada', 'clube_id'), ('tabela_publicada', 'clube_id'), ('artilheiro', 'clube_id'), ('edicao_co_campeao', 'clube_id'),
        ('classificacao_final', 'clube_id'), ('clube_nome', 'clube_id')]
cols = {r[1] for r in q("select * from pragma_table_info('edicao')")}
refs += [('edicao', c) for c in cols if c.endswith('_id') and c not in ('edicao_id', 'competicao_id')]
for t, c in refs:
    n = q(f'select count(*) from {t} where {c} is not null and {c} not in (select clube_id from clube)')[0][0]
    if n: print('ÓRFÃO', t, c, n)
    for i in (1285, 12367):
        m = q(f'select count(*) from {t} where {c}=?', i)[0][0]
        if m: print('AINDA', i, t, c, m)
print('colunas de edicao com clube:', [c for t, c in refs if t == 'edicao'])
usados = set()
for t, c in refs:
    if t != 'clube_nome': usados |= {r[0] for r in q(f'select distinct {c} from {t} where {c} is not null')}
todos = q('select clube_id,nome,pais_id from clube')
sem = [r for r in todos if r[0] not in usados]
print('clubes sem nenhuma referência:', len(sem), sem[:15])
g = collections.defaultdict(list)
for i, n, p in todos: g[(chave(n), p)].append((i, n))
dup = {k: v for k, v in g.items() if len(v) > 1}
print('nomes iguais (sem acento/caixa) no mesmo país:', len(dup), list(dup.values())[:20])
print('maior clube_id:', q('select max(clube_id) from clube'), 'nº clubes:', q('select count(*) from clube'))
