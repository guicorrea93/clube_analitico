"""Futebol Nacional (só para conferir o que veio da RSSSF): lê o resumo da competição do estado (código, campeão, vice e
artilheiro de cada edição) e baixa as edições da amostra (leitor copiado de revisao/BRC/fn_jogos.py e fn_resumo.py).
Grava revisao/<PREFIXO>/fn_resumo.json e fn_jogos.json. Uso (raiz): python -I revisao/BRES1/fn.py <slug> <ano> [<ano> ...]"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import PREF, RAIZ
from baixar import baixar

NOME = {'bra-es-1': ('ES', '75BA030D5A70BE4DC03DE787A458F0628B3CACD2690956C4712CABDE6B6608F4'),
        'bra-to-1': ('TO', '7ACFB075A3BA8D48F73A218354F0B5D3D504FCC6EE421F18D169E588569E6AA1'),
        'bra-ap-1': ('AP', '98AD19710724A8DD708405E358A9D6B56F3D79FEB8AA88CF64651ABC4311A7A7')}
RES = 'https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name={n}&state={uf}&country=BR'
URL = 'https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code={code}&lang=pt-br'


def conserta(s):
    try:
        return s.encode('latin-1').decode('utf-8')
    except (UnicodeEncodeError, UnicodeDecodeError):
        return s


def limpo(s):
    return conserta(re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip())


def resumo(slug):
    uf, n = NOME[slug]
    a, st = baixar(PREF[slug], RES.format(n=n, uf=uf))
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
                          'artilheiro': limpo(tds[5]), 'status': conserta(status[1]) if status else ''})
    return saida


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


if __name__ == '__main__':
    slug = sys.argv[1]
    pasta = os.path.join(RAIZ, 'revisao', PREF[slug])
    rs = resumo(slug)
    json.dump(rs, open(os.path.join(pasta, 'fn_resumo.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    arq = os.path.join(pasta, 'fn_jogos.json')
    saida = json.load(open(arq, encoding='utf-8')) if os.path.exists(arq) else {slug: {}}
    for ano in sys.argv[2:]:
        r = next((x for x in rs if x['competicao'].startswith('Campeonato') and x['temporada'] == ano and x['code']), None)
        if not r:
            print('sem código', ano); continue
        a, s = baixar(PREF[slug], URL.format(code=r['code']))
        if not a:
            print('falhou', ano, s); continue
        j = ler(a.read_bytes().decode('latin-1'))
        saida[slug][ano] = {'url': URL.format(code=r['code']), 'jogos': j, 'status': r['status']}
        print(slug, ano, s, len(j), r['status'], flush=True)
    json.dump(saida, open(arq, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
