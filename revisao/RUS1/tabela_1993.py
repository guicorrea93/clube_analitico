"""rus-1 1993: a tabela da Wikipédia russa (wikitable com uma célula por linha) x pacote."""
import csv, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'URS1'))
from ruwiki import wikitext
sys.stdout.reconfigure(encoding='utf-8')
w = wikitext('RUS1', 'Чемпионат России по футболу 1993')
t = w[w.index('== Турнирная таблица =='):]
t = t[:t.index('\n|}')]
pac = {(r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra']): r for r in csv.DictReader(open('data/coleta/rus-1/pacote/classificacao_final.csv', encoding='utf-8')) if r['temporada'] == '1993'}
ok = 0
for bloco in t.split('\n|-')[1:]:
    cels = [re.sub(r"'''|\[\[[^|\]]*\||\]\]", '', c).strip() for c in bloco.split('\n|')[1:]]
    cels = [re.sub(r'^align="left"\|', '', c) for c in cels]
    if len(cels) < 10:
        continue
    pos, nome, j, v, e, d, gp, gc, sd, pts = cels[:10]
    r = pac.get((v, e, d, gp, gc))
    s = 'sem par' if r is None else ('igual' if r['posicao'] == pos.strip('.') and r['pontos'] == pts else f"pac {r['posicao']} {r['pontos']}")
    ok += s == 'igual'
    print(pos, nome, j, v, e, d, gp, gc, pts, '->', s, r['clube'] if r else '')
print('iguais', ok)
