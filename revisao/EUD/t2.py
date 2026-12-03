import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import wiki
sys.stdout.reconfigure(encoding="utf-8")
lang, t = sys.argv[1], sys.argv[2]
w = wiki(lang, t)
a = int(sys.argv[3]) if len(sys.argv) > 3 else 0
print(len(w)); print(w[a:a+int(sys.argv[4]) if len(sys.argv)>4 else a+4000])
