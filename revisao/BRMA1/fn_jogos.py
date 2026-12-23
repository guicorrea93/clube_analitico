"""Revisão BRMA1/BRSE1 (copiado de revisao/BRC/fn_jogos.py em 23/12/2026): baixa no Futebol Nacional as edições da amostra
por década (anos em que os jogos do pacote vieram da RSSSF; o FN só confere). Grava revisao/<PREFIXO>/fn_jogos.json.
Uso: python -I revisao/BRMA1/fn_jogos.py"""
import html, json, re, sys, os, collections, datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import os, importlib  # noqa: E402

AQUI = Path(__file__).resolve().parent
URL = "https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code={code}&lang=pt-br"
AMOSTRA = {
    'bra-ma-1': ['1919', '1921', '1948', '1962', '1964', '1974', '1977', '1980', '1983', '1986', '1991', '1993', '1995',
                 '1997', '2000', '2016', '2018', '2019', '2023', '2024', '2026',
                 '1947', '1972', '1975', '1979', '2003', '2005', '2007', '2008', '2010', '2014'],
    'bra-se-1': ['1943', '1949', '1950', '1955', '1960', '1966', '1975', '1978', '1982', '1984', '1989', '1990', '1991',
                 '1996', '1997', '2000', '2016', '2018', '2019', '2023', '2024', '2026',
                 '1946', '1952', '1956', '1969', '1973', '1974', '1976', '1977', '1979', '1980', '2005', '2009', '2010',
                 '2013', '2015', '2017', '2020', '2021', '2022', '2025'],
}
PRE = {'bra-ma-1': 'BRMA1', 'bra-se-1': 'BRSE1'}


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
    for slug, anos in AMOSTRA.items():
        resumo = json.loads((AQUI.parent / PRE[slug] / 'fn_resumo.json').read_text(encoding='utf-8'))
        os.environ['CACHE_PREFIXO'] = PRE[slug]
        import baixar as bx
        importlib.reload(bx)
        baixar = bx.baixar
        saida = {}
        for ano in anos:
            r = next((x for x in resumo if x['competicao'].startswith('Campeonato') and x['temporada'] == ano), None)
            if not r or not r['code']:
                print('sem código', slug, ano); continue
            a, s = baixar(URL.format(code=r['code']))
            if not a:
                print('falhou', slug, ano, s); continue
            jogos = ler(a.read_bytes().decode('latin-1'))
            saida.setdefault(slug, {})[ano] = {'url': URL.format(code=r['code']), 'jogos': jogos}
            print(slug, ano, s, len(jogos), flush=True)
        (AQUI.parent / PRE[slug] / 'fn_jogos.json').write_text(json.dumps(saida, ensure_ascii=False, indent=0), encoding='utf-8')


if __name__ == '__main__':
    main()
