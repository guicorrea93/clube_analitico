"""Futebol Nacional: baixa a página de edições escolhidas (amostra por década) e compara os jogos com o pacote
(data, mandante, visitante, placar). Grava revisao/BRC/fn_jogos.json e imprime as diferenças.
Uso: python -I revisao/BRC/fn_jogos.py"""
import html, json, re, sys, os, collections, datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar import baixar  # noqa: E402
from base import pacote  # noqa: E402

AQUI = Path(__file__).resolve().parent
URL = "https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code={code}&lang=pt-br"
AMOSTRA = {
    'bra-al-1': ['1927', '1938', '1947', '1973', '1977', '1983', '1984', '1988', '1997', '2001', '2003', '2006', '2015', '2022', '2024'],
    'bra-pa-1': ['1917', '1923', '1938', '1953', '1969', '1973', '1983', '1988', '1993', '2003', '2004', '2015', '2023'],
    'bra-mt-1': ['1937', '1943', '1950', '1978', '1984', '1997', '2004', '2011', '2018', '2024'],
    'bra-am-1': ['1914', '1958', '1963', '1976', '1979', '1985', '1996', '2001', '2008', '2017', '2023'],
}
UF = {'bra-al-1': 'AL', 'bra-pa-1': 'PA', 'bra-mt-1': 'MT', 'bra-am-1': 'AM'}


def conserta(s):
    try:
        return s.encode('latin-1').decode('utf-8')
    except (UnicodeEncodeError, UnicodeDecodeError):
        return s


def limpo(s):
    return conserta(re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip())


def ler(t):
    jogos = []
    fase = data = None
    for pedaco in re.split(r'(?=<thead>|<tr>)', t):
        if pedaco.startswith('<thead>'):
            x = limpo(pedaco)
            if re.match(r'\d\d/\d\d/\d{4}', x):
                data = x[:10]
            elif x and 'Col.' not in x and 'Equipe' not in x:
                fase, data = x, None
            continue
        if 'class="td-item"><b>' in pedaco and 'matchdetails' in pedaco:
            tds = re.split(r'<td[^>]*>', pedaco)
            cel = [limpo(c) for c in tds]
            try:
                i = next(k for k, c in enumerate(tds) if c.startswith('<b>'))
            except StopIteration:
                continue
            jogos.append({'fase': fase, 'data': data, 'mandante': cel[i - 2], 'placar': cel[i], 'visitante': cel[i + 2], 'nota': ''})
        elif pedaco.startswith('<tr><td><td colspan="7">') and jogos:
            jogos[-1]['nota'] = limpo(pedaco)
    return jogos


def iso(d):
    return '%s-%s-%s' % (d[6:10], d[3:5], d[:2]) if d else ''


def main():
    resumo = json.loads((AQUI / 'fn_resumo.json').read_text(encoding='utf-8'))
    saida = {}
    for slug, anos in AMOSTRA.items():
        for ano in anos:
            r = next((x for x in resumo if x['uf'] == UF[slug] and x['competicao'].startswith('Campeonato') and x['temporada'] == ano), None)
            if not r or not r['code']:
                print('sem código', slug, ano); continue
            a, s = baixar(URL.format(code=r['code']))
            if not a:
                print('falhou', slug, ano, s); continue
            jogos = ler(a.read_bytes().decode('latin-1'))
            saida.setdefault(slug, {})[ano] = {'url': URL.format(code=r['code']), 'jogos': jogos}
            print(slug, ano, s, len(jogos), flush=True)
    (AQUI / 'fn_jogos.json').write_text(json.dumps(saida, ensure_ascii=False, indent=0), encoding='utf-8')


if __name__ == '__main__':
    main()
