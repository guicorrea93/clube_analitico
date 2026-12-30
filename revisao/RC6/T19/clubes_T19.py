"""RC6/T19 (30/12/2026; de RC6/T16/clubes_T16.py, refeito): os clubes da ven-3 (nova) no banco (só leitura): quantos, quantos só
jogam a ven-3 (novos), e, para os novos, os parecidos (mesma chave sem acento, uma chave dentro da outra, difflib >= 0.8, ou o mesmo
nome da fonte em clube_nome) entre os clubes do país e os nomes da fonte das outras venezuelanas. Também país, bandeira, escudo,
referências órfãs e nomes repetidos no mesmo país; e os 4 clubes da nzl-1 2021. Uso: python -I -X utf8 revisao/RC6/T19/clubes_T19.py"""
import sqlite3, unicodedata, collections, difflib, os
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
q = lambda s, *a: db.execute(s, a).fetchall()
def chave(s): return ' '.join(''.join(c if c.isalnum() else ' ' for c in unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).split())
def clubes(slug):
    return {r[0] for r in q('''select mandante_id from partida p join edicao e using(edicao_id) join competicao c using(competicao_id) where c.slug=?
        union select visitante_id from partida p join edicao e using(edicao_id) join competicao c using(competicao_id) where c.slug=?
        union select clube_id from classificacao_final f join edicao e using(edicao_id) join competicao c using(competicao_id) where c.slug=?''', slug, slug, slug)}
v3 = clubes('ven-3')
outros = set()
for (s,) in q("select slug from competicao where slug != 'ven-3'"): pass
uso = collections.defaultdict(set)
for cid, slug in q('''select x, c.slug from (select mandante_id x, edicao_id from partida union select visitante_id, edicao_id from partida
     union select clube_id, edicao_id from classificacao_final) join edicao e using(edicao_id) join competicao c using(competicao_id)'''):
    uso[cid].add(slug)
novos = sorted(c for c in v3 if uso[c] == {'ven-3'})
print('ven-3 clubes', len(v3), 'só na ven-3 (novos)', len(novos), 'também em outras', len(v3) - len(novos))
info = {r[0]: r[1:] for r in q('select c.clube_id, c.nome, p.codigo, c.regiao, c.cidade, c.escudo from clube c left join pais p using(pais_id)')}
print('países dos clubes da ven-3:', collections.Counter(info[c][1] for c in v3))
print('com escudo:', sum(1 for c in v3 if info[c][4]), 'de', len(v3), [info[c][0] for c in v3 if info[c][4]])
ven = [c for c, x in info.items() if x[1] == 'VEN' and c not in novos]
nf = collections.defaultdict(set)
for cid, n, k, f, pac in q("select clube_id, nome, nome_chave, fonte, pacote from clube_nome"):
    if pac in ('ven-1', 'ven-2', 'ven-copa', 'ven-supercopa') or cid in ven: nf[cid].add(k)
cands = collections.defaultdict(set)
for c in ven: cands[c].add(chave(info[c][0])); cands[c] |= nf[c]
for n in novos:
    kn = {chave(info[n][0])} | {k for (k,) in q('select nome_chave from clube_nome where clube_id=?', n)}
    par = []
    for c in ven:
        for a in kn:
            for b in cands[c]:
                r = difflib.SequenceMatcher(None, a, b).ratio()
                if a == b or (len(a) > 4 and len(b) > 4 and (f' {a} ' in f' {b} ' or f' {b} ' in f' {a} ')) or r >= 0.8:
                    par.append((info[c][0], c, b, round(r, 2), sorted(uso[c])[:4])); break
            else: continue
            break
    print('NOVO', n, info[n][0], '|', info[n][2], info[n][3], '| fonte:', sorted(kn - {chave(info[n][0])})[:3], '| PARECIDOS:', par[:4] if par else '-')
print('ven-3 também em outras:', sorted((info[c][0], sorted(uso[c] - {'ven-3'})) for c in v3 if c not in novos)[:60])
g = collections.defaultdict(list)
for i, x in info.items(): g[(chave(x[0]), x[1])].append((i, x[0]))
print('nomes iguais sem acento no mesmo país (VEN/NZL):', [v for (k, p), v in g.items() if len(v) > 1 and p in ('VEN', 'NZL')])
print('bandeira VEN:', os.path.exists('painel/bandeiras/VEN.png') or os.listdir('painel/bandeiras')[:3])
for i in (9003, 6038, 6161, 6164): print('nzl', i, info.get(i), sorted(uso[i]))
print('maior clube_id', q('select max(clube_id), count(*) from clube'))
