"""Revisão do grupo de copas da Oceania (23/12/2026): baixa páginas com cache, 1 pedido a cada 2 s, trata 429.
Uso (raiz): python -I revisao/COKC/baixar.py <PREFIXO> <nome_do_arquivo> <URL>"""
import os, sys, time, urllib.request, urllib.error, urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
def baixar(pref, nome, url):
    d = f'data/cache/revisao/{pref}'
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, nome)
    if os.path.exists(p) and os.path.getsize(p) > 0:
        return p, 'cache'
    for t in range(3):
        time.sleep(2)
        try:
            req = urllib.request.Request(urllib.parse.quote(url, safe=':/?&=%+'), headers={'User-Agent': UA})
            b = urllib.request.urlopen(req, timeout=60).read()
            open(p, 'wb').write(b)
            return p, f'ok {len(b)}'
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45); continue
            return None, f'HTTP {e.code}'
        except Exception as e:
            return None, f'erro {e}'
    return None, '429 repetido'
if __name__ == '__main__':
    print(*baixar(*sys.argv[1:4]))
