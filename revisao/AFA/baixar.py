"""Download educado com cache para a revisão AFA (egy-1, mar-1, alg-1, tun-1).
Uso: python -I revisao/AFA/baixar.py <url> [nome_arquivo]
     ou importar: from baixar import pegar, wiki
Cache em data/cache/revisao/AFA/. 1 pedido a cada 2 s; 429 -> espera 45 s e tenta de novo."""
import hashlib, json, os, re, sys, time, urllib.parse, urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CACHE = os.path.join(RAIZ, "data", "cache", "revisao", "AFA")
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
_ult = [0.0]


def _nome(url):
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", url.split("://", 1)[-1])[:120]
    return base + "_" + hashlib.md5(url.encode()).hexdigest()[:8]


def pegar(url, nome=None, tentativas=4):
    os.makedirs(CACHE, exist_ok=True)
    arq = os.path.join(CACHE, nome or _nome(url))
    if os.path.exists(arq) and os.path.getsize(arq) > 0:
        return open(arq, "rb").read()
    for t in range(tentativas):
        espera = 2.2 - (time.time() - _ult[0])
        if espera > 0:
            time.sleep(espera)
        _ult[0] = time.time()
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "fr,en;q=0.8"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                dados = r.read()
            open(arq, "wb").write(dados)
            return dados
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45)
                continue
            if e.code == 404:
                return b""
            raise
        except Exception:
            time.sleep(5)
    return b""


def wiki(lang, titulo):
    """Wikitexto de uma página (segue redirecionamento)."""
    url = (f"https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(titulo)}"
           "&prop=wikitext&redirects=1&format=json")
    d = pegar(url)
    try:
        return json.loads(d)["parse"]["wikitext"]["*"]
    except Exception:
        return ""


def wiki_html(lang, titulo):
    url = (f"https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(titulo)}"
           "&prop=text&redirects=1&format=json")
    d = pegar(url)
    try:
        return json.loads(d)["parse"]["text"]["*"]
    except Exception:
        return ""


if __name__ == "__main__":
    d = pegar(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(len(d), "bytes")
