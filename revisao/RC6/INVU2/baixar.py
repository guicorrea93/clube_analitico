# Revisão RC6 INVU2: baixa o wikitext (action=raw) das fontes das linhas de camada 1 a 4 (só leitura)
import csv, sys, time, urllib.request, urllib.parse, os, hashlib
tsv, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for linha in open(tsv, encoding='utf-8'):
    id_, cam, div, ini, fim, sit, url = linha.rstrip('\n').split('\t')
    dest = os.path.join(out, id_ + '.txt')
    if os.path.exists(dest): continue
    u = url
    if 'wikipedia.org/wiki/' in url:
        base, titulo = url.split('/wiki/', 1)
        u = base + '/w/index.php?title=' + urllib.parse.quote(urllib.parse.unquote(titulo).replace(' ', '_'), safe='') + '&action=raw'
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'ClubeAnalitico-revisao/1.0'})
        data = urllib.request.urlopen(req, timeout=30).read()
        open(dest, 'wb').write(data)
        print('ok', id_, len(data))
    except Exception as e:
        print('ERRO', id_, u, e)
    time.sleep(1.0)
