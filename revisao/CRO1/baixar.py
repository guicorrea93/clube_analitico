"""Revisão CRO1: baixa (1) o wikitexto da Wikipédia croata "1. HNL <temporada>" (API) e (2) o calendário do
transfermarkt (gesamtspielplan KR1) de cada temporada. Cache: data/cache/revisao/CRO1/. 1 pedido a cada 3 s; 429 -> 60 s.
Uso (raiz): python -I revisao/CRO1/baixar.py [hr|tm|hrtit <título>]"""
import json, os, sys, time, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/CRO1'
UA = {'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'}
TEMPS = ['1992'] + [f'{a}/{str(a+1)[2:]}' for a in range(1992, 2026)]


def hr_titulo(t):
    if t == '1992':
        return '1. HNL 1992.'
    a = int(t[:4])
    b = str(a + 1) if a == 1999 else f'{(a+1)%100:02d}'
    return f'1. HNL {a}./{b}.'


def get(url, arq, minimo=500):
    if os.path.exists(arq) and os.path.getsize(arq) > minimo:
        return 'cache'
    for k in range(4):
        time.sleep(3)
        try:
            dados = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
            open(arq, 'wb').write(dados)
            return 'ok'
        except Exception as e:
            print('  erro', e, flush=True)
            time.sleep(60 if '429' in str(e) else 10)
    return 'falhou'


def hr(titulo, arq):
    url = 'https://hr.wikipedia.org/w/api.php?' + urllib.parse.urlencode(
        {'action': 'parse', 'page': titulo, 'prop': 'wikitext', 'redirects': 1, 'format': 'json'})
    return get(url, arq)


if __name__ == '__main__':
    modo = sys.argv[1] if len(sys.argv) > 1 else 'hr'
    if modo == 'hr':
        for t in TEMPS:
            arq = f"{C}/hr_{t.replace('/', '-')}.json"
            print(t, hr(hr_titulo(t), arq), flush=True)
    elif modo == 'hrtit':
        tit = sys.argv[2]
        print(tit, hr(tit, f"{C}/hr_{sys.argv[3]}.json"))
    elif modo == 'tm':
        for t in TEMPS:
            sid = int(t[:4]) - (1 if t == '1992' else 0)
            arq = f"{C}/tm_KR1_{sid}.html"
            print(t, get(f'https://www.transfermarkt.com/1-hnl/gesamtspielplan/wettbewerb/KR1/saison_id/{sid}', arq, 5000), flush=True)
