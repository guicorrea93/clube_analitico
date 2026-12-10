"""Revisão HUN1: baixa as tabelas finais da 1ª divisão húngara no magyarfutball.hu (fonte que a coleta não usou).

Uso (raiz do projeto): python -I revisao/HUN1/baixar_mf.py
Cache: data/cache/revisao/HUN1/mf/ (nunca baixa de novo). 1 pedido a cada 2,5 s.
Saída: data/cache/revisao/HUN1/mf_tabelas.json  {temporada: {"url":..., "rotulo":..., "linhas":[...], "notas": "..."}}
"""
import csv, html, json, os, re, sys, time, urllib.request

sys.stdout.reconfigure(encoding='utf-8')
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CACHE = os.path.join(RAIZ, 'data', 'cache', 'revisao', 'HUN1', 'mf')
os.makedirs(CACHE, exist_ok=True)
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
BASE = 'https://www.magyarfutball.hu'
_ult = [0.0]


def baixar(caminho, nome):
    arq = os.path.join(CACHE, nome)
    if os.path.exists(arq) and os.path.getsize(arq) > 1000:
        return open(arq, encoding='utf-8').read()
    for tentativa in range(4):
        espera = 2.5 - (time.time() - _ult[0])
        if espera > 0:
            time.sleep(espera)
        _ult[0] = time.time()
        try:
            req = urllib.request.Request(BASE + caminho, headers={'User-Agent': UA})
            t = urllib.request.urlopen(req, timeout=40).read().decode('utf-8')
            open(arq, 'w', encoding='utf-8').write(t)
            return t
        except Exception as e:  # 429 etc.
            print('  erro', caminho, e)
            time.sleep(45)
    return ''


def slug(temp):
    esp = {'1945': '1945_tavasz-nyar', '1950': '1950_osz', '1957': '1957_tavasz', '1963': '1963_osz',
           '1970': '1970_tavasz'}
    if temp in esp:
        return esp[temp]
    if '/' in temp:
        a, b = temp.split('/')
        b = (a[:2] + b) if len(b) == 2 else b
        if a == '1999':
            b = '2000'
        return f'{a}-{b}'
    return temp


def texto(t):
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
    return t


def tabela(t):
    """Linhas da 1ª tabela (# csapat mérk gy d v gólarány pont) e se a linha é vermelha."""
    t = texto(t)
    linhas = []
    tab = re.search(r'<table.*?</table>', t, re.S)
    if not tab:
        return linhas
    for tr in re.findall(r'<tr[^>]*>.*?</tr>', tab.group(0), re.S):
        cl = re.search(r'<tr([^>]*)>', tr).group(1)
        tds = [html.unescape(re.sub(r'<[^>]+>', ' ', x)).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)]
        tds = [re.sub(r'\s+', ' ', x) for x in tds]
        if len(tds) < 7:
            continue
        linhas.append({'classe': cl.strip(), 'tds': tds})
    return linhas


def main():
    temps = [r['temporada'] for r in csv.DictReader(open(os.path.join(RAIZ, 'data/coleta/hun-1/pacote/edicoes.csv'), encoding='utf-8'))]
    saida = {}
    for temp in temps:
        if temp == '2025/26':
            vid, rot = '16871', 'Nemzeti Bajnokság I (Fizz Liga)'
        else:
            s = slug(temp)
            t = baixar(f'/hu/tabellak/szezon/{s}', f'sz_{s}.html')
            links = [(m.group(1), html.unescape(re.sub('<[^>]+>', '', m.group(2))).strip())
                     for m in re.finditer(r'<a[^>]*href="/hu/bajnoki-vegeredmeny/(\d+)"[^>]*>(.*?)</a>', t, re.S)]
            if not links:
                print('SEM LINK', temp, s)
                continue
            vid, rot = links[0]
        t = baixar(f'/hu/bajnoki-vegeredmeny/{vid}', f've_{vid}.html')
        tt = texto(t)
        s2 = html.unescape(re.sub(r'<[^>]+>', ' ', tt))
        s2 = re.sub(r'\s+', ' ', s2)
        i = s2.find('Piros adatsor')
        j = s2.find('új hozzászólás')
        saida[temp] = {'url': f'{BASE}/hu/bajnoki-vegeredmeny/{vid}', 'rotulo': rot, 'linhas': tabela(t),
                       'notas': s2[i:j] if i >= 0 else ''}
        print(temp, vid, rot, len(saida[temp]['linhas']))
    json.dump(saida, open(os.path.join(RAIZ, 'data/cache/revisao/HUN1/mf_tabelas.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
