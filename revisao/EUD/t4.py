import sys, os, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import pegar
sys.stdout.reconfigure(encoding="utf-8")
u = sys.argv[1]
t = pegar(u)
print(len(t))
print(re.findall(r'<title>(.*?)</title>', t)[:1])
i = t.find(sys.argv[2]) if len(sys.argv) > 2 else 0
print(t[i:i+3000] if i>=0 else 'nao achou')
