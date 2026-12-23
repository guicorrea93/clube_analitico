"""Revisão BRPI1/BRAC1 (23/12/2026): junta os calendários do ogol que a coleta guardou (data/coleta/<slug>/ogol/*_AAAA.json)
num json no formato do comparar_jogos.py (3ª opinião nos anos que o pacote tirou da RSSSF). Só leitura.
Uso (raiz): python -I revisao/BRPI1/ogol_json.py <slug> <saída>"""
import json, re, sys
from glob import glob
slug, out = sys.argv[1], sys.argv[2]
d = {}
for f in glob(f'data/coleta/{slug}/ogol/*_[12][0-9][0-9][0-9].json'):
    ano = re.search(r'_(\d{4})\.json$', f)[1]
    js = json.load(open(f, encoding='utf-8'))
    d[ano] = {'url': f, 'jogos': [{'fase': j.get('fase') or '', 'data': j['data'], 'mandante': j['mandante'], 'visitante': j['visitante'],
                                   'placar': j['resultado'] if re.fullmatch(r'\d+-\d+', j.get('resultado') or '') else ''} for j in js]}
json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
