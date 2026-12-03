"""Folha de contato dos escudos dos clubes das ligas da Oceania (pelo mapa ESCUDOS do painel). python -I revisao/OCE/folha_escudos.py <saida.html>"""
import json, re, sqlite3, sys, os, html
t = open('painel/index.html', encoding='utf-8').read()
m = re.search(r'const ESCUDOS = (\{.*?\});', t)
ESC = json.loads(m.group(1))
c = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
out = ['<html><body style="font:11px sans-serif;background:#fff">']
for slug in ['nzl-1', 'tah-1', 'ncl-1', 'fij-1', 'png-1', 'sol-1', 'van-1', 'cok-1', 'sam-1']:
    nomes = [r[0] for r in c.execute('''select k.nome, count(distinct e.edicao_id) n from clube k join (
        select edicao_id, mandante_id cl from partida union select edicao_id, visitante_id from partida union select edicao_id, clube_id from classificacao_final) x on x.cl=k.clube_id
        join edicao e using(edicao_id) join competicao co using(competicao_id) where co.slug=? group by k.nome order by n desc''', (slug,))]
    com = [n for n in nomes if n in ESC]
    print(slug, 'clubes', len(nomes), 'com escudo', len(com), 'sem:', ', '.join(n for n in nomes if n not in ESC)[:600])
    out.append(f'<h3>{slug} ({len(com)}/{len(nomes)})</h3><div style="display:flex;flex-wrap:wrap">')
    for n in com:
        out.append(f'<div style="width:96px;margin:3px;text-align:center"><img src="file:///{os.getcwd().replace(chr(92), "/")}/painel/{ESC[n]}" style="width:56px;height:56px;object-fit:contain"><br>{html.escape(n)}</div>')
    out.append('</div>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out))
