"""Download educado com cache (RC5 AF1): 1 pedido a cada 2,2 s; 429 -> 45 s. Procura antes nos caches AFA/AFB/AFC.
Cache novo em data/cache/revisao/RC5/AF1/."""
import hashlib, os, re, time, urllib.request, urllib.error
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[3]
CACHE = RAIZ / "data" / "cache" / "revisao" / "RC5" / "AF1"
OUTROS = [RAIZ / "data" / "cache" / "revisao" / p for p in ("AFA", "AFB", "AFC", "RC4", "CL4", "PN4")]
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
_ult = [0.0]

def _nome(url):
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", url.split("://", 1)[-1])[:120]
    return base + "_" + hashlib.md5(url.encode()).hexdigest()[:8]

def pegar(url, nome=None, tentativas=4):
    nome = nome or _nome(url)
    for d in [CACHE] + OUTROS:
        if (d / nome).exists() and (d / nome).stat().st_size > 0:
            return (d / nome).read_bytes()
    CACHE.mkdir(parents=True, exist_ok=True)
    for _ in range(tentativas):
        espera = 2.2 - (time.time() - _ult[0])
        if espera > 0:
            time.sleep(espera)
        _ult[0] = time.time()
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                dados = r.read()
            (CACHE / nome).write_bytes(dados)
            return dados
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45); continue
            return b""
        except Exception:
            time.sleep(5)
    return b""
