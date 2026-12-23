"""Revisão FIJC/NCLC/TAHC/SOLC (23/12/2026): download educado com cache. Uso: python -I revisao/FIJC/baixar.py <PREFIXO> <nome_arquivo> <url>"""
import os, sys, time, urllib.request, urllib.error
UA = 'clube-analitico-revisao/1.0 (uso pessoal)'
def pegar(prefixo, nome, url):
    dest = f'data/cache/revisao/{prefixo}/{nome}'
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return dest
    for t in range(4):
        try:
            time.sleep(2)
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            data = urllib.request.urlopen(req, timeout=60).read()
            open(dest, 'wb').write(data)
            return dest
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45); continue
            print('ERRO', e.code, url, file=sys.stderr); return None
        except Exception as e:
            print('ERRO', e, url, file=sys.stderr); time.sleep(5)
    return None
if __name__ == '__main__':
    print(pegar(sys.argv[1], sys.argv[2], sys.argv[3]))
