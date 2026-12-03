"""Baixador educado do grupo EUC (revisão): cache em data/cache/revisao/EUC/, 1 pedido a cada 2,5 s, 429 -> espera.
Uso: python -I -X utf8 revisao/EUC/baixar.py URL [URL...]   (imprime o caminho do cache de cada uma)
Como módulo: from baixar import get  (get(url) -> texto)"""
import hashlib, re, sys, time, urllib.request, urllib.error
from pathlib import Path

CACHE = Path("data/cache/revisao/EUC")
CACHE.mkdir(parents=True, exist_ok=True)
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
_ult = [0.0]


def caminho(url: str) -> Path:
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", url.split("://", 1)[-1])[:120]
    return CACHE / f"{base}_{hashlib.md5(url.encode()).hexdigest()[:8]}.html"


def get(url: str, enc: str | None = None, tentativas: int = 4) -> str:
    arq = caminho(url)
    if not arq.exists():
        for t in range(tentativas):
            espera = 2.5 - (time.time() - _ult[0])
            if espera > 0:
                time.sleep(espera)
            _ult[0] = time.time()
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en,pt;q=0.8"})
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    arq.write_bytes(r.read())
                break
            except urllib.error.HTTPError as e:
                if e.code == 429 and t < tentativas - 1:
                    time.sleep(45)
                    continue
                raise
    b = arq.read_bytes()
    if enc:
        return b.decode(enc, "replace")
    for e in ("utf-8", "latin-1"):
        try:
            return b.decode(e)
        except UnicodeDecodeError:
            pass
    return b.decode("utf-8", "replace")


if __name__ == "__main__":
    for u in sys.argv[1:]:
        try:
            get(u)
            print(caminho(u))
        except Exception as e:
            print("ERRO", u, e)
