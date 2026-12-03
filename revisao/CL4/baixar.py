"""CL4: baixa páginas (1 a cada 2 s, cache em data/cache/revisao/CL4/, trata 429). Uso: python -I baixar.py <nome_arquivo> <url> [...]"""
import sys, time, os, urllib.request, urllib.error
UA = {"User-Agent": "clube-analitico-revisao/1.0 (uso pessoal)"}
PASTA = "data/cache/revisao/CL4"
os.makedirs(PASTA, exist_ok=True)
args = sys.argv[1:]
for nome, url in zip(args[::2], args[1::2]):
    dest = os.path.join(PASTA, nome)
    if os.path.exists(dest):
        print("cache:", dest); continue
    for t in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                open(dest, "wb").write(r.read()); print("ok:", dest); break
        except urllib.error.HTTPError as e:
            print("HTTP", e.code, url)
            if e.code == 429: time.sleep(45); continue
            break
        except Exception as e:
            print("erro", e, url); break
    time.sleep(2)
