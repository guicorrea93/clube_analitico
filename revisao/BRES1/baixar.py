"""Download educado da revisão (1ª revisão de bra-es-1, bra-to-1 e bra-ap-1, 23/12/2026): cache em
data/cache/revisao/<PREFIXO>/, 1 pedido a cada 2,5 s, espera em 429.
Uso: python -I revisao/BRES1/baixar.py <PREFIXO> <url> [<url> ...]  (imprime status, tamanho e arquivo)."""
import hashlib, re, sys, time, urllib.error, urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
_ultimo = [0.0]


def nome_arquivo(prefixo, url):
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", url.split("://", 1)[-1])[:120]
    h = hashlib.md5(url.encode()).hexdigest()[:8]
    return RAIZ / "data" / "cache" / "revisao" / prefixo / f"{base}_{h}.html"


def baixar(prefixo, url, ua=UA):
    arq = nome_arquivo(prefixo, url)
    if arq.exists():
        return arq, "cache"
    arq.parent.mkdir(parents=True, exist_ok=True)
    for _ in range(3):
        espera = 2.5 - (time.time() - _ultimo[0])
        if espera > 0:
            time.sleep(espera)
        _ultimo[0] = time.time()
        req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Language": "pt-BR,pt;q=0.9"})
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
        a, s = baixar(p, u)
        print(s, a.stat().st_size if a else "-", a or u, flush=True)
