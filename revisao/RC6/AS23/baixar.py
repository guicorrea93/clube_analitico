"""RC6/AS23 (02/01/2027): baixa páginas para data/cache/revisao/<PREFIXO>/ (1 pedido a cada 2 s, cache, 429 = espera 45 s).
Uso (raiz): python -I revisao/RC6/AS23/baixar.py <PREFIXO> <nome_no_cache> <url> [<nome> <url> ...]"""
import os, sys, time, urllib.request, urllib.error

C = 'data/cache/revisao/' + sys.argv[1] + '/'
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'


def baixar(nome, url):
    f = C + nome
    if os.path.exists(f) and os.path.getsize(f) > 0:
        return 'cache'
    for _ in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en'}), timeout=60)
            open(f, 'wb').write(r.read())
            time.sleep(2)
            return 'ok'
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45); continue
            time.sleep(2)
            return f'HTTP {e.code}'
        except Exception as e:
            time.sleep(2)
            return f'erro {e}'
    return '429'


if __name__ == '__main__':
    a = sys.argv[2:]; os.makedirs(C, exist_ok=True)
    for i in range(0, len(a), 2):
        print(a[i], baixar(a[i], a[i + 1]))
