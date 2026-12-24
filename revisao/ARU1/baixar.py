"""Revisão do grupo de 24/12/2026 (ARU1, BON1, SXM1, SMN1, TCA1, VIR1, BAH1, VGB1, AIA1, MSR1): baixa páginas para o cache
data/cache/revisao/<PREFIXO>/ (1 pedido a cada 2 s, User-Agent identificável, 429 = espera 45 s; nunca baixa de novo).
Uso (raiz): python -I revisao/ARU1/baixar.py <PREFIXO> <url> [<url> ...]
Wikipédia: passe 'wiki:<língua>:<título>' para baixar o wikitext pela API (arquivo wiki_<língua>_<título>.json)."""
import json, os, re, sys, time, urllib.parse, urllib.request, urllib.error

UA = 'clube-analitico-revisao/1.0 (uso pessoal)'


def nome_arquivo(u):
    if u.startswith('wiki:'):
        _, lg, t = u.split(':', 2)
        return f"wiki_{lg}_{re.sub(r'[^A-Za-z0-9]+', '_', t)[:120]}.json"
    return re.sub(r'[^A-Za-z0-9.]+', '_', re.sub(r'^https?://', '', u))[:150] + ('' if u.endswith(('.html', '.htm')) else '.html')


def url_real(u):
    if u.startswith('wiki:'):
        _, lg, t = u.split(':', 2)
        return (f'https://{lg}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(t)}'
                '&prop=wikitext&redirects=1&format=json')
    return u


def baixar(pref, u):
    pasta = f'data/cache/revisao/{pref}/'
    os.makedirs(pasta, exist_ok=True)
    arq = pasta + nome_arquivo(u)
    if os.path.exists(arq):
        return arq, 'cache'
    for tent in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url_real(u), headers={'User-Agent': UA}), timeout=60)
            dado = r.read()
            open(arq, 'wb').write(dado)
            time.sleep(2)
            return arq, f'ok {len(dado)}'
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45)
                continue
            time.sleep(2)
            return None, f'HTTP {e.code}'
        except Exception as e:  # noqa
            time.sleep(2)
            return None, f'erro {e}'
    return None, '429 três vezes'


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    pref = sys.argv[1]
    for u in sys.argv[2:]:
        print(u, '->', *baixar(pref, u))
