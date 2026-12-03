import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import wiki
from wt import tabelas
sys.stdout.reconfigure(encoding="utf-8")
lang, t = sys.argv[1], sys.argv[2]
w = wiki(lang, t)
for i, tb in enumerate(tabelas(w)):
    print("### tabela", i, len(tb))
    for r in tb[:int(sys.argv[3]) if len(sys.argv)>3 else 6]:
        print("   ", [l for b, l in r])
