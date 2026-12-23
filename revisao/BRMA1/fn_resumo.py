"""Revisão BRMA1/BRSE1 (23/12/2026; mesmo método de revisao/BRC/fn_resumo.py): lê o 'Resumo' do Futebol Nacional do
Maranhense e do Sergipano (edição, código, campeão, vice, artilheiro). Grava revisao/<PREFIXO>/fn_resumo.json.
Uso (raiz): python -I revisao/BRMA1/fn_resumo.py"""
import html, json, os, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
NOMES = {'BRMA1': ('MA', '40BB76BAA72B75D2F7EAC21ECFDA62D541FE189105AADEF2244DF3E2A9B40A36'),
         'BRSE1': ('SE', 'ACD23E375E5EF923D85C183DDB89150ED8465DAC539BE5271BE0784626716A9C')}
URL = 'https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name={n}&state={uf}&country=BR'


def conserta(s):
    try:
        return s.encode('latin-1').decode('utf-8')
    except (UnicodeEncodeError, UnicodeDecodeError):
        return s


def limpo(s):
    return conserta(re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip())


for pre, (uf, n) in NOMES.items():
    os.environ['CACHE_PREFIXO'] = pre
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import importlib, baixar as bx
    importlib.reload(bx)
    a, st = bx.baixar(URL.format(n=n, uf=uf))
    t = a.read_bytes().decode('latin-1')
    saida = []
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
                          'artilheiro': limpo(tds[5]), 'status': status[1] if status else '', 'url': URL.format(n=n, uf=uf)})
    (RAIZ / 'revisao' / pre / 'fn_resumo.json').write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding='utf-8')
    print(pre, st, len(saida), sorted({r['competicao'] for r in saida}))
