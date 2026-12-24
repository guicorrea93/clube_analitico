import sys,os,time,hashlib,urllib.request,subprocess
S=sys.argv[1]; out=os.path.join(S,'RC6','T5','site'); os.makedirs(out,exist_ok=True)
res=[]
for f in sorted(os.listdir('painel/dados')):
    if not f.endswith('.js'): continue
    loc=subprocess.run(['git','show',f'e733b0dc:painel/dados/{f}'],capture_output=True).stdout
    req=urllib.request.Request(f'https://clubeanalitico.pages.dev/dados/{f}',headers={'User-Agent':'clube-analitico-revisao/1.0 (uso pessoal)'})
    try:
        b=urllib.request.urlopen(req,timeout=60).read()
        open(os.path.join(out,f),'wb').write(b)
        res.append((f,'igual' if hashlib.sha1(b).digest()==hashlib.sha1(loc).digest() else f'DIFERENTE site={len(b)} git={len(loc)}'))
    except Exception as e: res.append((f,f'ERRO {e}'))
    time.sleep(1)
for idx in ('index.html',):
    req=urllib.request.Request(f'https://clubeanalitico.pages.dev/',headers={'User-Agent':'clube-analitico-revisao/1.0 (uso pessoal)'})
    b=urllib.request.urlopen(req,timeout=60).read(); loc=subprocess.run(['git','show','e733b0dc:painel/index.html'],capture_output=True).stdout
    res.append(('index.html','igual' if b==loc else f'DIFERENTE site={len(b)} git={len(loc)}'))
open('revisao/RC6/T5/site_hash.txt','w',encoding='utf-8').write('\n'.join(f'{a}\t{b}' for a,b in res))
import collections; print(collections.Counter(b.split()[0] for a,b in res)); print([r for r in res if r[1]!='igual'])
