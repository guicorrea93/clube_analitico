"""Download educado com cache (grupo EUD). Uso: python -I revisao/EUD/baixar.py <url> [<arquivo>]
Também importável: pegar(url, nome) -> texto."""
import hashlib
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.error
from pathlib import Path

CACHE = Path(__file__).resolve().parents[2] / "data" / "cache" / "revisao" / "EUD"
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
_ult = [0.0]


def nome_de(url):
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", urllib.parse.unquote(url.split("://", 1)[-1]))[:120]
    return base + "_" + hashlib.md5(url.encode()).hexdigest()[:8]


def pegar(url, nome=None, enc=None, tentativas=4):
    CACHE.mkdir(parents=True, exist_ok=True)
    p = CACHE / (nome or nome_de(url))
    if p.exists() and p.stat().st_size > 0:
        b = p.read_bytes()
    else:
        for k in range(tentativas):
            espera = 2.2 - (time.time() - _ult[0])
            if espera > 0:
                time.sleep(espera)
            _ult[0] = time.time()
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en,de;q=0.8"})
                with urllib.request.urlopen(req, timeout=60) as r:
                    b = r.read()
                break
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    ra = e.headers.get("Retry-After")
                    t = int(ra) if ra and ra.isdigit() else 45
                    print(f"429 em {url}; esperando {min(t, 120)} s", file=sys.stderr)
                    time.sleep(min(t, 120))
                    continue
                if e.code == 404:
                    p.write_bytes(b"")
                    return ""
                raise
        else:
            raise RuntimeError("429 repetido: " + url)
        p.write_bytes(b)
    if enc:
        return b.decode(enc, errors="replace")
    for e in ("utf-8", "cp1252", "latin-1"):
        try:
            return b.decode(e)
        except UnicodeDecodeError:
            pass
    return b.decode("utf-8", errors="replace")


def wiki(lang, titulo):
    """wikitext de um artigo (segue redirecionamento)."""
    import json
    url = (f"https://{lang}.wikipedia.org/w/api.php?action=parse&format=json&prop=wikitext&redirects=1&page="
           + urllib.parse.quote(titulo.replace(" ", "_")))
    t = pegar(url)
    if not t:
        return ""
    j = json.loads(t)
    if "error" in j:
        return ""
    return j["parse"]["wikitext"]["*"]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = pegar(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(len(t))
