"""Clubes das 4 competições no banco: outras competições em que aparecem, UF/cidade, e possíveis duplicados
(nome parecido no mesmo estado com outro clube_id). Uso: python -I revisao/BRC/clubes.py"""
import sys, os, re, unicodedata, collections
sys.path.insert(0, os.path.dirname(__file__))
from base import banco, SLUGS

con = banco()


def ch(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\(.*?\)', '', s)
    s = re.sub(r'\b(esporte|clube|club|sport|futebol|fc|ec|ac|sc|de|do|da|atletico|associacao|esportiva|sociedade|desportiva)\b', '', s)
    s = re.sub(r'-(al|pa|mt|am|ms|ap|rr|ro|to|ma|pi)\b', '', s)
    return re.sub(r'[^a-z0-9]', '', s)


todos = con.execute('select clube_id, nome, regiao, cidade, pais_id from clube').fetchall()
por_chave = collections.defaultdict(list)
for c in todos:
    por_chave[ch(c[1])].append(c)
for slug in SLUGS:
    print('==', slug)
    cl = con.execute('''select distinct c.clube_id, c.nome, c.regiao, c.cidade from clube c where c.clube_id in (
        select mandante_id from partida p join edicao e using(edicao_id) join competicao k using(competicao_id) where k.slug=?
        union select visitante_id from partida p join edicao e using(edicao_id) join competicao k using(competicao_id) where k.slug=?
        union select clube_id from classificacao_final f join edicao e using(edicao_id) join competicao k using(competicao_id) where k.slug=?
        union select campeao_id from edicao e join competicao k using(competicao_id) where k.slug=?
        union select vice_id from edicao e join competicao k using(competicao_id) where k.slug=?)''', (slug,) * 5).fetchall()
    for cid, nome, uf, cid_ in sorted(cl, key=lambda x: x[1]):
        outras = [r[0] for r in con.execute('''select distinct k.slug from competicao k join edicao e using(competicao_id)
            join partida p using(edicao_id) where (p.mandante_id=? or p.visitante_id=?) and k.slug<>?''', (cid, cid, slug))]
        parecidos = [(x[1], x[2], x[0]) for x in por_chave[ch(nome)] if x[0] != cid]
        print('  %-28s %s %-18s outras=%s %s' % (nome, uf, cid_ or '', ','.join(outras), ('PARECIDOS ' + str(parecidos)) if parecidos else ''))
