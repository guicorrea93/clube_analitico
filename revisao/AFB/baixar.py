"""Baixa com cache (grupo AFB). Uso: python -I revisao/AFB/baixar.py <url> [nome_arquivo]"""
import sys, os, time, hashlib, urllib.request, urllib.error
CACHE = 'data/cache/revisao/AFB'
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
def baixar(url, nome=None):
    os.makedirs(CACHE, exist_ok=True)
    nome = nome or hashlib.md5(url.encode()).hexdigest()[:16] + '.html'
    p = os.path.join(CACHE, nome)
    if os.path.exists(p) and os.path.getsize(p) > 0:
        return p
    for tent in range(4):
        time.sleep(2.2)
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            data = urllib.request.urlopen(req, timeout=60).read()
            open(p, 'wb').write(data)
            return p
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45); continue
            print('ERRO', e.code, url, file=sys.stderr); return None
        except Exception as e:
            print('ERRO', e, url, file=sys.stderr); time.sleep(5)
    return None
if __name__ == '__main__':
    for a in sys.argv[1:]:
        u, _, n = a.partition('|')
        print(baixar(u, n or None))
