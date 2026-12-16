"""Revisão SEN1: campeões do pacote sen-1 x palmarès da Wikipédia fr (Championnat du Sénégal de football, tabela
"Palmarès des clubs champions", ano do fim da temporada). Só leitura. Uso (raiz): python -I revisao/SEN1/campeoes_frwiki.py"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
t = json.load(open('data/cache/revisao/SEN1/frwiki_liga.json', encoding='utf-8'))['parse']['wikitext']['*']
tab = t[t.find('Palmarès des clubs champions'):t.find('== Meilleurs buteurs')]
fr = {}
clube = None
for l in tab.split('\n'):
    m = re.search(r'\[\[([^|\]]+)\|?([^\]]*)\]\]', l)
    if l.startswith('|') and m and 'style="text-align:left"' not in l and 'Fichier' not in l.split(']]')[0]:
        clube = m.group(2) or m.group(1)
    if 'text-align:left' in l:
        for a in re.findall(r'(?:\|)?(\d{4})\]\]|(?<![\d|])(\d{4})(?=,|\s*$)', l.split('|', 2)[-1]):
            ano = a[0] or a[1]
            fr[int(ano)] = clube
# pacote: ano do fim
pac = {}
for e in csv.DictReader(open('data/coleta/sen-1/pacote/edicoes.csv', encoding='utf-8')):
    pac[int(e['ano_fim'])] = (e['temporada'], e['campeao'], e['vice'])
iguais = 0
for a in sorted(set(fr) | set(pac)):
    p = pac.get(a)
    f = fr.get(a)
    marca = ''
    if p and f:
        marca = 'ok?'
    print(a, '| pacote:', p[1] if p else '-', '| fr:', f or '-')
print(len(fr), 'anos na fr;', len(pac), 'edições no pacote')
