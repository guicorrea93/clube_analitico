"""Observação e nome_oficial das edições citadas (banco, só leitura)."""
from comum import *
c = banco()
PED = [('esp-1', ['1986/87', '1994/95', '2014/15', '1979/80']), ('bel-1', ['2016/17']), ('ita-1', ['2005/06']),
       ('arg-1', ['2016', '2016/17', '2018/19', '2019/20', '2020', '2021']), ('sui-1', ['1995/96']), ('sco-1', ['1890/91'])]
for slug, ts in PED:
    for t in ts:
        for r in c.execute("""select e.temporada, e.nome_oficial, e.observacao from edicao e join competicao co using(competicao_id)
                              where co.slug=? and e.temporada=?""", (slug, t)):
            print(slug, r[0], '| nome_oficial:', r[1], '| obs:', r[2])
print()
for r in c.execute("select c.clube_id, c.nome, p.nome from clube c left join pais p using(pais_id) where c.nome in ('Olímpia','Olimpia','Olímpia-SP')"):
    print('clube', r)
cols = [x[1] for x in c.execute("pragma table_info(edicao)")]
print('colunas edicao:', cols)
