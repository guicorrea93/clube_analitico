"""Revisão MTN1: clubes da Mauritânia na Copa dos Campeões / Liga dos Campeões da CAF (artigos da Wikipédia en,
data/cache/revisao/MTN1/en_<ano>_African_Cup_of_Champions_Clubs.json e en_<ano>_CAF_Champions_League.json) x campeão do
pacote da temporada anterior. Uso (raiz): python -I revisao/MTN1/caf.py"""
import csv, glob, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
pac = {e['temporada']: e['campeao'] for e in csv.DictReader(open('data/coleta/mtn-1/pacote/edicoes.csv', encoding='utf-8'))}
fim = {}
for t in pac:
    fim[int(t[:4]) if '/' not in t else int(t[:2] + t[-2:])] = t
for f in sorted(glob.glob('data/cache/revisao/MTN1/en_*Champion*.json')):
    m = re.search(r'en_(\d{4})(?:–(\d{2}))?_', f)
    ano = int(m.group(1))
    j = json.load(open(f, encoding='utf-8'))
    if 'parse' not in j:
        print(ano, 'sem página'); continue
    w = j['parse']['wikitext']['*']
    cl = []
    for x in re.finditer(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]'*\s*\|\s*(?:MTN|MRT|Mauritania)\s*\|", w):
        n = x.group(2) or x.group(1)
        if n not in cl:
            cl.append(n)
    for x in re.finditer(r"\{\{(?:fbaicon|flagicon|fbicon|flagdeco)\|(?:MTN|MRT|Mauritania)\}\}\s*\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", w):
        n = x.group(2) or x.group(1)
        if n not in cl:
            cl.append(n)
    # campeão da temporada que termina no ano anterior (ou no mesmo ano, nas temporadas de duas metades)
    ant = fim.get(ano - 1)
    mesmo = fim.get(ano) if m.group(2) else None
    print(f"{ano}{'-' + m.group(2) if m.group(2) else ''}\tCAF: {cl}\tcampeão {ant}: {pac.get(ant)}" +
          (f"\t| {mesmo}: {pac.get(mesmo)}" if mesmo else ''))
