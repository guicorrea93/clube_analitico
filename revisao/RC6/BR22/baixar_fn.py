"""Baixa uma página do Futebol Nacional (campeonato) para data/cache/revisao/RC6/BR22/fn_<code>.html (só se não existir).
Uso (raiz): python -I revisao/RC6/BR22/baixar_fn.py <code>"""
import sys, time, urllib.request
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[3]
CACHE = RAIZ / "data" / "cache" / "revisao" / "RC6" / "BR22"
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
for code in sys.argv[1:]:
    arq = CACHE / f"fn_{code}.html"
    if arq.exists():
        print("cache", arq); continue
    url = f"https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code={code}&lang=pt-br"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        arq.write_bytes(r.read())
    print("baixado", arq, arq.stat().st_size)
    time.sleep(2.5)
