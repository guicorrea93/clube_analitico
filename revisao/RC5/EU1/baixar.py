"""Baixa páginas (1 a cada 2 s) para o cache do RC5/EU1. Uso: python revisao/RC5/EU1/baixar.py URL [URL...]"""
import hashlib, re, sys, time, urllib.request
from pathlib import Path
CACHE = Path(__file__).resolve().parents[3] / "data" / "cache" / "revisao" / "RC5" / "EU1"
CACHE.mkdir(parents=True, exist_ok=True)
for u in sys.argv[1:]:
    nome = re.sub(r"[^A-Za-z0-9._-]+", "_", u.split("//", 1)[-1])[:110] + "_" + hashlib.md5(u.encode()).hexdigest()[:8]
    p = CACHE / nome
    if p.exists():
        print("cache", p); continue
    for tent in range(3):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "clube-analitico-revisao/1.0 (uso pessoal)"})
            b = urllib.request.urlopen(req, timeout=40).read()
            p.write_bytes(b); print("ok", p, len(b)); break
        except urllib.error.HTTPError as e:
            print("erro", e.code, u)
            if e.code == 429: time.sleep(45); continue
            break
        except Exception as e:
            print("erro", e, u); break
    time.sleep(2)
