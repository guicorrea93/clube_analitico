"""Download educado com cache para a revisão SAA (bol-1, ven-1).
Uso: python -I revisao/SAA/baixar.py <url> <arquivo_no_cache>   (ou importar pegar())
Cache em data/cache/revisao/SAA/. 1 pedido a cada 2,5 s; 429 -> espera 45 s e tenta de novo (até 4 vezes)."""
import os, sys, time, urllib.request, urllib.error

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CACHE = os.path.normpath(os.path.join(RAIZ, "data", "cache", "revisao", "SAA"))
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
_ult = [0.0]


def pegar(url, nome, binario=False):
    caminho = os.path.join(CACHE, nome)
    if os.path.exists(caminho) and os.path.getsize(caminho) > 0:
        with open(caminho, "rb") as f:
            b = f.read()
        return b if binario else b.decode("utf-8", "replace")
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    for tent in range(5):
        espera = 2.5 - (time.time() - _ult[0])
        if espera > 0:
            time.sleep(espera)
        _ult[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "es,en;q=0.8"})
            with urllib.request.urlopen(req, timeout=60) as r:
                b = r.read()
            with open(caminho, "wb") as f:
                f.write(b)
            return b if binario else b.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 429 and tent < 4:
                time.sleep(45)
                continue
            print("ERRO", e.code, url, file=sys.stderr)
            return None
        except Exception as e:  # noqa
            print("ERRO", e, url, file=sys.stderr)
            if tent < 2:
                time.sleep(5)
                continue
            return None


if __name__ == "__main__":
    t = pegar(sys.argv[1], sys.argv[2])
    print(len(t) if t else t)
