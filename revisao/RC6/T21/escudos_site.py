"""RC6/T21 (02/01/2027; de RC6/T16, sem mudança de regra; saída revisao/RC6/T21/escudos_site.txt). Antes: RC6/T16 (30/12/2026; de RC6/T15, sem mudança de regra). Antes: RC6/T15 (30/12/2026; de RC6/T13, sem mudança de regra; saída em revisao/RC6/T16/). Antes: RC6/T13 (29/12/2026; de RC6/T12, sem mudança de regra; saída revisao/RC6/T21/escudos_site.txt). Antes: RC6/T12: escudos do site x GitHub (REF): todos os painel/escudos/* de REF (sha256 sem CRLF) e os tirados entre ANT e REF
(não podem ser servidos: 404 ou página html). Só leitura. Uso: python -I -X utf8 revisao/RC6/T21/escudos_site.py REF ANT
Saída: revisao/RC6/T21/escudos_site.txt"""
import sys, subprocess, urllib.request, urllib.error, time, collections, concurrent.futures as cf
REF, ANT = sys.argv[1], sys.argv[2]
UA = {'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'}; T = int(time.time())
def ls(rev): return set(subprocess.run(['git', 'ls-tree', '--name-only', rev, 'painel/escudos/'], capture_output=True, text=True).stdout.split())
def get(u):
    for _ in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60); return r.status, r.headers.get('content-type', ''), r.read()
        except urllib.error.HTTPError as e: return e.code, '', b''
        except Exception: time.sleep(1)
    return -1, '', b''
ref, ant = ls(REF), ls(ANT)
blobs = dict(l.split(None, 3)[2:4][::-1] for l in subprocess.run(['git', 'ls-tree', REF, 'painel/escudos/'], capture_output=True, text=True).stdout.splitlines())
def um(p, tirado):
    st, ct, b = get(f'https://clubeanalitico.pages.dev/{p[len("painel/"):]}?t21={T}')
    if tirado: return p, ('servido!' if st == 200 and 'html' not in ct else f'nao-servido http={st} {ct.split(";")[0]}')
    if st != 200 or 'html' in ct: return p, f'ERRO http={st} {ct}'
    g = subprocess.run(['git', 'cat-file', 'blob', blobs[p]], capture_output=True).stdout
    return p, 'igual' if g == b else f'DIFERENTE site={len(b)} git={len(g)}'
with cf.ThreadPoolExecutor(12) as ex:
    res = list(ex.map(lambda a: um(*a), [(p, False) for p in sorted(ref)] + [(p, True) for p in sorted(ant - ref)]))
open('revisao/RC6/T21/escudos_site.txt', 'w', encoding='utf-8').write(
    f'REF={REF} ANT={ANT} escudos_REF={len(ref)} tirados={sorted(ant - ref)} novos={sorted(ref - ant)}\n' + '\n'.join('\t'.join(r) for r in res) + '\n')
print(len(ref), len(ant - ref), len(ref - ant), collections.Counter(r[1].split()[0] for r in res)); print([r for r in res if not r[1].startswith('igual')][:20])
