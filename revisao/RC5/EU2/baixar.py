# baixa páginas para data/cache/revisao/RC5/EU2/ (1 pedido a cada 2 s; UA da revisão; 429 -> espera 45 s)
import sys, time, urllib.request, urllib.error, hashlib, re
from pathlib import Path
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
D = Path("data/cache/revisao/RC5/EU2"); D.mkdir(parents=True, exist_ok=True)
for url in sys.argv[1:]:
    nome = re.sub(r"[^A-Za-z0-9._-]+", "_", url.split("://", 1)[1])[:120] + "_" + hashlib.md5(url.encode()).hexdigest()[:8] + ".html"
    f = D / nome
    if f.exists():
        print("cache", f); continue
    for tent in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            b = urllib.request.urlopen(req, timeout=40).read()
            f.write_bytes(b); print("ok", len(b), f); break
        except urllib.error.HTTPError as e:
            print("HTTP", e.code, url)
            if e.code == 429: time.sleep(45); continue
            break
        except Exception as e:
            print("erro", e, url); break
    time.sleep(2)
