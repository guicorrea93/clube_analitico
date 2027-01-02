"""RC6/T21 (02/01/2027; de RC6/T20/clubes_T20.py, sem mudança de regra). Antes: RC6/T20 (02/01/2027; refeito de RC6/T19/clubes_T19.py): os cadastros das 5 novas da Ásia (sgp-1, oma-1, jor-1, bhr-1, tkm-1)
no banco (só leitura): quantos e quais ids são novos (só jogam as 5), por país; para cada novo, os parecidos (mesma chave sem
acento, uma dentro da outra, difflib >= 0.8, ou o mesmo nome da fonte em clube_nome) entre os clubes que já existiam (mesmo
país; e, para os estrangeiros, todos) e entre os novos; os clubes das 5 que já existiam; país, escudo.
Uso: python -I -X utf8 revisao/RC6/T21/clubes_T21.py [slug:PAIS ...] (padrão: as 5 do 04a6f8bf9; o 6164b6fb: irq-1:IRQ vie-1:VIE kuw-1:KUW cam-1:CAM chn-1:CHN)"""
import sqlite3, unicodedata, collections, difflib
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
q = lambda s, *a: db.execute(s, a).fetchall()
def chave(s): return ' '.join(''.join(c if c.isalnum() else ' ' for c in unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).split())
import sys
PAIS = dict(a.split(':') for a in sys.argv[1:]) or {'sgp-1': 'SGP', 'oma-1': 'OMA', 'jor-1': 'JOR', 'bhr-1': 'BHR', 'tkm-1': 'TKM'}
CINCO = tuple(PAIS)
uso = collections.defaultdict(set)
for cid, slug in q('''select x, c.slug from (select mandante_id x, edicao_id from partida union select visitante_id, edicao_id from partida
     union select clube_id, edicao_id from classificacao_final union select clube_id, edicao_id from tabela_publicada where clube_id is not null
     union select clube_id, edicao_id from artilheiro where clube_id is not null) join edicao e using(edicao_id) join competicao c using(competicao_id)'''):
    uso[cid].add(slug)
info = {r[0]: r[1:] for r in q('select c.clube_id, c.nome, p.codigo, c.escudo from clube c left join pais p using(pais_id)')}
nf = collections.defaultdict(set)
for cid, k in q('select clube_id, nome_chave from clube_nome'): nf[cid].add(k)
dos5 = {c for c, s in uso.items() if s & set(CINCO)}
novos = sorted(c for c in dos5 if uso[c] <= set(CINCO))
velhos = sorted(dos5 - set(novos))
print('clubes nas 5:', len(dos5), 'novos (só nas 5):', len(novos), 'ids', novos[0], 'a', novos[-1], 'contíguos:', novos == list(range(novos[0], novos[-1] + 1)))
print('ids 12513..12692 fora dos novos:', [i for i in range(novos[0], novos[-1] + 1) if i not in novos], '| maior id do banco:', q('select max(clube_id), count(*) from clube'))
print('novos por país:', collections.Counter(info[c][1] for c in novos))
print('novos por liga:', collections.Counter(tuple(sorted(uso[c])) for c in novos))
print('já existiam e jogam as 5:', [(c, info[c][0], info[c][1], sorted(uso[c])) for c in velhos])
est = [c for c in novos if info[c][1] != PAIS[sorted(uso[c])[0]]]
print('estrangeiros (país diferente do da liga):', [(c, info[c][0], info[c][1], sorted(uso[c])) for c in est])
def parecido(kn, cands):
    for a in kn:
        for b in cands:
            r = difflib.SequenceMatcher(None, a, b).ratio()
            if a == b or (len(a) > 4 and len(b) > 4 and (f' {a} ' in f' {b} ' or f' {b} ' in f' {a} ')) or r >= 0.8: return b, round(r, 2)
    return None
ck = {c: {chave(info[c][0])} | nf[c] for c in info}
pais_de = collections.defaultdict(list)
for c, x in info.items():
    if c not in novos: pais_de[x[1]].append(c)
achou = 0
for n in novos:
    alvo = pais_de[info[n][1]] if n not in est else [c for c in info if c not in novos]
    par = []
    for c in alvo:
        p = parecido(ck[n], ck[c])
        if p: par.append((c, info[c][0], info[c][1], p, sorted(uso[c])[:3]))
    for c in novos:
        if c != n and info[c][1] == info[n][1]:
            p = parecido(ck[n], ck[c])
            if p: par.append(('NOVO', c, info[c][0], p))
    if par: achou += 1; print('PARECIDO', n, info[n][0], info[n][1], sorted(uso[n]), '->', par[:5])
print('novos com parecido:', achou)
print('mesmo nome sem acento no mesmo país (todos):', [v for (k, p), v in collections.Counter((chave(x[0]), x[1]) for x in info.values()).items() if v > 1 and p in PAIS.values()])
for s in CINCO:
    cs = {c for c in dos5 if s in uso[c]}
    print(s, 'clubes', len(cs), 'com escudo', sum(1 for c in cs if info[c][2]), 'países', collections.Counter(info[c][1] for c in cs))
