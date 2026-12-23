"""Futebol Nacional: baixa a página de edições escolhidas (amostra por década, anos que vieram da RSSSF) e lê os jogos.
Grava revisao/<PREFIXO>/fn_jogos.json (formato do compara_jogos.py). Uso: python -I revisao/BRDF1/fn_jogos.py <slug>"""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar import baixar, PREFIXO  # noqa: E402
RAIZ = Path(__file__).resolve().parents[2]
URL = "https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code={code}&lang=pt-br"
AMOSTRA = {
    'bra-df-1': ['1960', '1963', '1967', '1970', '1973', '1976', '1979', '1982', '1999', '2005', '2010'],
    'bra-ms-1': ['1979', '1982', '1985', '1988', '1992', '1995', '1999', '2002', '2007', '2012', '2018', '1980', '1981', '1983', '1986', '1987', '1990', '1997', '1998', '2000', '2001', '2003', '2004', '2010'],
    'bra-rr-1': ['1961', '1978', '1981', '1986', '1996', '1997', '1999', '2000', '2005', '2010', '2016', '1974', '1983', '1998', '2001', '2003', '2008', '2012', '2020'],
    'bra-ro-1': ['1951', '1975', '1976', '1985', '1992', '1995', '1997', '1998', '2004', '2010', '2016', '1954', '1977', '1986', '1991', '1993', '1994', '1996', '1999', '2000', '2001', '2008', '2013'],
}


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


slug = sys.argv[1]
pref = PREFIXO[slug]
resumo = {r['temporada']: r for r in json.load(open(RAIZ / 'revisao' / pref / 'fn_resumo.json', encoding='utf-8'))}
saida = {}
for ano in AMOSTRA[slug]:
    r = resumo.get(ano)
    if not r or not r['code']:
        print('sem código', ano)
        continue
    a, s = baixar(URL.format(code=r['code']), slug)
    if not a:
        print('falhou', ano, s)
        continue
    jogos = ler(a.read_bytes().decode('latin-1'))
    saida[ano] = {'url': URL.format(code=r['code']), 'jogos': jogos}
    print(slug, ano, s, len(jogos), flush=True)
(RAIZ / 'revisao' / pref / 'fn_jogos.json').write_text(json.dumps(saida, ensure_ascii=False, indent=0), encoding='utf-8')
