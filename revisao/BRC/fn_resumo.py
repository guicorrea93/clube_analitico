"""Futebol Nacional: lê o 'Resumo de Competições' de AL, PA, MT e AM (todas as edições de cada competição do estado,
com código, campeão, vice e artilheiro). Grava revisao/BRC/fn_resumo.json. Uso: python -I revisao/BRC/fn_resumo.py"""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar import baixar  # noqa: E402

NOMES = {'MT': '37D214FB4927117EDF6A4CFE5E82E978D9F66173BAD3E5FAAAD6A6087CD3760A',
         'PA': 'B29F63942225494AB383CBE1E0C681649248C6B1D26811774DB5AFD43B0DDCE2',
         'AL': 'E0ACAE26CE5936ADFE7AB2F450A493E358846ECD1D58A8685F2E3A0EA0F45B00',
         'AM': '2FFF41678E7D69BE6A31262557CBC85E1601B0B90AAC99048A06093A59F180DA'}
URL = 'https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name={n}&state={uf}&country=BR'


def limpo(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


saida = []
for uf, n in NOMES.items():
    a, st = baixar(URL.format(n=n, uf=uf))
    t = a.read_text(encoding='utf-8', errors='replace')
    for bl in re.split(r'<h5>', t)[1:]:
        comp = limpo(bl.split('</h5>')[0])
        for linha in re.split(r'<tr>', bl)[1:]:
            tds = re.split(r'<td[^>]*>', linha)[1:]
            if len(tds) < 6:
                continue
            m = re.search(r'module=championship&code=([0-9A-F]+)', tds[1])
            status = re.search(r'title="([^"]*)"', tds[0])
            saida.append({'uf': uf, 'competicao': comp, 'temporada': limpo(tds[1]), 'code': m[1] if m else None,
                          'campeao': limpo(tds[2]), 'vice': limpo(tds[3]), 'inicio': limpo(tds[4]),
                          'artilheiro': limpo(tds[5]), 'status': status[1] if status else ''})
    print(uf, st)
Path(__file__).with_name('fn_resumo.json').write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding='utf-8')
from collections import Counter
for k, v in Counter((r['uf'], r['competicao']) for r in saida).items():
    print(k, v)
