"""Download educado com cache (revisão ASI). Uso: python -I revisao/ASI/baixar.py URL [nome_arquivo]
Imprime o caminho do arquivo no cache."""
import hashlib, os, re, sys, time, urllib.request, urllib.error, gzip
CACHE = os.path.join("data", "cache", "revisao", "ASI")
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
UA_BROWSER = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36 clube-analitico-revisao/1.0"
ULTIMO = os.path.join(CACHE, ".ultimo")

def nome_de(url):
    s = re.sub(r"^https?://", "", url)
    s = re.sub(r"[^A-Za-z0-9._-]+", "_", s)[:150]
    return s + "_" + hashlib.md5(url.encode()).hexdigest()[:8] + ".html"

def pegar(url, nome=None, browser=False):
    os.makedirs(CACHE, exist_ok=True)
    dest = os.path.join(CACHE, nome or nome_de(url))
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return dest
    for tent in range(4):
        try:
            t = float(open(ULTIMO).read()) if os.path.exists(ULTIMO) else 0
        except Exception:
            t = 0
        esp = 2.2 - (time.time() - t)
        if esp > 0: time.sleep(esp)
        open(ULTIMO, "w").write(str(time.time()))
        req = urllib.request.Request(url, headers={"User-Agent": UA_BROWSER if browser else UA, "Accept-Encoding": "gzip", "Accept-Language": "en,pt;q=0.8"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                dados = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    dados = gzip.decompress(dados)
            open(dest, "wb").write(dados)
            return dest
        except urllib.error.HTTPError as e:
            if e.code == 429:
                print("429, esperando", file=sys.stderr); time.sleep(45); continue
            print("HTTP", e.code, url, file=sys.stderr); return None
        except Exception as e:
            print("erro", e, url, file=sys.stderr); time.sleep(5)
    return None

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    print(pegar(a[0], a[1] if len(a) > 1 else None, browser="--browser" in sys.argv))
