# imprime o texto de uma página baixada (sem tags); uso: python -I txt.py arquivo [regex] [contexto]
import sys,re,html
sys.stdout.reconfigure(encoding='utf-8')
b=open(sys.argv[1],'rb').read()
try: t=b.decode('utf-8')
except UnicodeDecodeError: t=b.decode('latin-1')
t=html.unescape(re.sub(r'<[^>]+>','',t))
L=t.split('\n')
if len(sys.argv)<3:
    print(t); sys.exit()
rx=re.compile(sys.argv[2],re.I); c=int(sys.argv[3]) if len(sys.argv)>3 else 2
for i,l in enumerate(L):
    if rx.search(l):
        print(f'--- {i}'); print('\n'.join(L[max(0,i-c):i+c+1]))
