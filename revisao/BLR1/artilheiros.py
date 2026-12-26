"""Revisão BLR1: artilheiros do pacote (RSSSF witrtops) x o "Бомбардир" do quadro da página de cada temporada da
Wikipédia russa (2ª fonte, D-75). Uso (raiz): python -I revisao/BLR1/artilheiros.py"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
src = open('revisao/BLR1/comparar_ruwiki.py', encoding='utf-8').read().split('mapa = {}')[0]
g = {}
exec(src, g)
pk = {}
for r in csv.DictReader(open('data/coleta/blr-1/pacote/artilheiros.csv', encoding='utf-8')):
    pk.setdefault(r['temporada'], []).append((r['jogador'], r['clube'], r['gols']))
for e in g['eds']:
    t = e['temporada']
    k = t if '/' not in t else t[:4] + '-' + t[-2:]
    try:
        h = json.load(open(f'data/cache/revisao/BLR1/ruwiki_{k}.json', encoding='utf-8'))['parse']['text']['*']
    except Exception:
        print(t, 'sem página ru', '| pacote:', pk.get(t)); continue
    t_ = re.search(r'<table class="infobox.*?</table>', h, re.S)
    txt = g['limpa'](t_.group(0)) if t_ else ''
    m = re.search(r'Бомбардир\s*(.*?)(?:Лучший|Сайт|Наибольш|Рекорд|← |$)', txt)
    ru = m.group(1)[:160] if m else ''
    gols_ru = re.findall(r'\((\d+)\s*(?:мяч|гол)', ru)
    gols_pk = sorted({x[2] for x in pk.get(t, [])})
    print(t, 'IGUAL' if gols_pk and sorted(set(gols_ru)) == gols_pk else 'VER', '| pacote:', pk.get(t), '| ru:', ru)
