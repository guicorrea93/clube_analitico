"""rus-1: rebaixados do pacote x marcas da Wikipédia russa (cor da linha no {{ФТ-команда}}; result=REL no Sports table)."""
import csv, json, os, re, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'URS1'))
from ruwiki import wikitext
sys.stdout.reconfigure(encoding='utf-8')
tit = json.load(open('revisao/RUS1/titulos_ruwiki.json', encoding='utf-8'))
cf = collections.defaultdict(list)
for r in csv.DictReader(open('data/coleta/rus-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cf[r['temporada']].append(r)
for temp, tt in tit:
    w = wikitext('RUS1', tt) or ''
    m = re.search(r"\{\{(Таблица чемпионата России[^}|]*)[}|]", w)
    if m:
        w = wikitext('RUS1', 'Шаблон:' + m.group(1).strip()) or ''
    pos_rel = set()
    if '#invoke:Sports table' in w:
        res = dict(re.findall(r"\|\s*result(\d+)\s*=\s*([A-Z0-9]+)", w))
        pos_rel = {int(k) for k, v in res.items() if v.startswith('REL') or v in ('RPO_L', 'DIS')}
        marcas = {k: v for k, v in res.items()}
    else:
        bloco = w[w.find('{{ФутболТаблица'):]
        bloco = bloco[:bloco.find('ФутболТаблицаКонец') if 'ФутболТаблицаКонец' in bloco else len(bloco)]
        for l in bloco.split('\n'):
            mm = re.match(r"\{\{ФТ-команда(?:-2О)?\|(\d+)\|", l)
            if mm and re.search(r"цвет\s*=\s*#?(f4d4d4|ffbbbb|ffcccc|ffc0c0|fcc|ffdddd|FFCCCC|F4D4D4|FFBBBB)", l, re.I) or (mm and 'Красная стрелка вниз' in l):
                pos_rel.add(int(mm.group(1)))
        marcas = {}
    reb = {int(r['posicao']) for r in cf[temp] if r['situacao'] == 'rebaixado'}
    estado = 'igual' if reb == pos_rel else 'DIFERE'
    print(f"{temp}: {estado} pacote {sorted(reb)} ru {sorted(pos_rel)} {('marcas ' + str(marcas)) if estado == 'DIFERE' and marcas else ''}")
