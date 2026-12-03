"""Download educado com cache: python -I revisao/CCB/baixar.py <url> <nome_arquivo>"""
import sys, os, time, urllib.request, urllib.error, hashlib
CACHE = "data/cache/revisao/CCB"
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
def pegar(url, nome=None):
    os.makedirs(CACHE, exist_ok=True)
    if not nome:
        nome = hashlib.md5(url.encode()).hexdigest()[:16] + ".html"
    dest = os.path.join(CACHE, nome)
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return dest
    for tent in range(4):
        time.sleep(2.2)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en,es;q=0.8"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            open(dest, "wb").write(data)
            return dest
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45); continue
            print("HTTP", e.code, url, file=sys.stderr); return None
        except Exception as e:
            print("erro", e, url, file=sys.stderr); time.sleep(5)
    return None
if __name__ == "__main__":
    for i in range(1, len(sys.argv), 2):
        print(pegar(sys.argv[i], sys.argv[i+1] if i+1 < len(sys.argv) else None))
