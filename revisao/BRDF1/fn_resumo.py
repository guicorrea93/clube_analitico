"""Futebol Nacional: lê o 'Resumo' de cada estadual (DF, MS, RR, RO): edição, código, campeão, vice, artilheiro.
Grava revisao/<PREFIXO>/fn_resumo.json. Uso: python -I revisao/BRDF1/fn_resumo.py"""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar import baixar, PREFIXO  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
NOMES = {'bra-df-1': ('DF', 'FF88639175B9D71CA5BA0FEB60F78214D3D4EF4A0D3FD13CACE493CACD2EF205'),
         'bra-ms-1': ('MS', '928DB36C5B0DB0A40FB03C1E349DC55B29E0FE6873E567001A089A12723CC367'),
         'bra-rr-1': ('RR', '92A5DF3EA2263BA5B9604F2680360DB0550C90006FBC2CD33522FD84C35D380B'),
         'bra-ro-1': ('RO', '4417C93FB01B00B4608333C5F334D253553CA9050E9CC23B0FEAEDE47F31DD18')}
URL = 'https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name={n}&state={uf}&country=BR'


def conserta(s):
    try:
        return s.encode('latin-1').decode('utf-8')
    except (UnicodeEncodeError, UnicodeDecodeError):
        return s


def limpo(s):
    return conserta(re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip())


for slug, (uf, n) in NOMES.items():
    a, st = baixar(URL.format(n=n, uf=uf), slug)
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
                          'campeao': limpo(tds[2]), 'vice': limpo(tds[3]), 'c3': limpo(tds[4]),
                          'artilheiro': limpo(tds[5]), 'status': conserta(status[1]) if status else '',
                          'url': URL.format(n=n, uf=uf)})
    Path(RAIZ / 'revisao' / PREFIXO[slug] / 'fn_resumo.json').write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding='utf-8')
    print(slug, st, len(saida), saida[:2])
