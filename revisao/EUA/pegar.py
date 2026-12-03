"""Download educado com cache. Uso: python -I revisao/EUA/pegar.py <url> [nome]  -> imprime o caminho do cache."""
import hashlib, os, sys, time, urllib.request, urllib.error
CACHE = "data/cache/revisao/EUA"
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
def pegar(url, nome=None, espera=2.0):
    os.makedirs(CACHE, exist_ok=True)
    nome = nome or hashlib.md5(url.encode()).hexdigest()[:16] + ".html"
    p = os.path.join(CACHE, nome)
    if os.path.exists(p) and os.path.getsize(p) > 0:
        return p
    for tent in range(4):
        time.sleep(espera)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
            with urllib.request.urlopen(req, timeout=60) as r:
                dados = r.read()
            open(p, "wb").write(dados)
            return p
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45); continue
            print("ERRO", e.code, url, file=sys.stderr); return None
        except Exception as e:
            print("ERRO", e, url, file=sys.stderr); time.sleep(5)
    return None
if __name__ == "__main__":
    print(pegar(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
