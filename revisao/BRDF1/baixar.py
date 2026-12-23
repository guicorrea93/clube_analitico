"""Download educado da 1ª revisão dos estaduais DF, MS, RR e RO (23/12/2026).
Cache em data/cache/revisao/<PREFIXO>/, 1 pedido a cada 2,5 s, espera em 429.
Uso: python -I revisao/BRDF1/baixar.py <PREFIXO> <url> [<url> ...]  (imprime o status e o caminho do arquivo)."""
import hashlib
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
_ultimo = [0.0]
PREFIXO = {'bra-df-1': 'BRDF1', 'bra-ms-1': 'BRMS1', 'bra-rr-1': 'BRRR1', 'bra-ro-1': 'BRRO1'}


def nome_arquivo(url: str, pref: str) -> Path:
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", url.split("://", 1)[-1])[:120]
    h = hashlib.md5(url.encode()).hexdigest()[:8]
    return RAIZ / "data" / "cache" / "revisao" / pref / f"{base}_{h}.html"


def baixar(url: str, pref: str) -> tuple:
    pref = PREFIXO.get(pref, pref)
    arq = nome_arquivo(url, pref)
    if arq.exists():
        return arq, "cache"
    arq.parent.mkdir(parents=True, exist_ok=True)
    for _ in range(3):
        espera = 2.5 - (time.time() - _ultimo[0])
        if espera > 0:
            time.sleep(espera)
        _ultimo[0] = time.time()
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "pt-BR,pt;q=0.9"})
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                dados = r.read()
            arq.write_bytes(dados)
            return arq, "200"
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45)
                continue
            return None, str(e.code)
        except Exception as e:  # noqa: BLE001
            return None, type(e).__name__ + ":" + str(e)[:80]
    return None, "429"


if __name__ == "__main__":
    p = sys.argv[1]
    for u in sys.argv[2:]:
        a, s = baixar(u, p)
        print(s, a.stat().st_size if a else "-", a or u)
