import sys, concurrent.futures as cf
from tela import rodar
L = [l.split() for l in open(sys.argv[1], encoding="utf-8") if l.strip() and not l.startswith("#")]
def f(x):
    try: rodar(x[0], x[1], x[2] if len(x) > 2 else "1400", "shot"); return x[0], "ok"
    except Exception as e: return x[0], str(e)
with cf.ThreadPoolExecutor(1) as ex:
    for r in ex.map(f, L): print(*r, flush=True)
