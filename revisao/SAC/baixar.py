"""Baixa com cache (data/cache/revisao/SAC/), 1 pedido a cada 2 s, trata 429. Uso: python -I revisao/SAC/baixar.py <nome_arquivo> <url> [...]
Ou importe baixar(url, nome)."""
import sys, time, urllib.request, urllib.error, os, json
from pathlib import Path
CACHE = Path("data/cache/revisao/SAC")
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
_ult = [0.0]
def baixar(url, nome):
    p = CACHE / nome
    if p.exists() and p.stat().st_size > 0:
        return p.read_text(encoding="utf-8", errors="replace")
    for tent in range(4):
        dt = time.time() - _ult[0]
        if dt < 2.2: time.sleep(2.2 - dt)
        _ult[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            b = urllib.request.urlopen(req, timeout=60).read()
            t = b.decode("utf-8", errors="replace")
            p.write_text(t, encoding="utf-8")
            return t
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45); continue
            print("ERRO", e.code, url, file=sys.stderr); return None
        except Exception as e:
            print("ERRO", e, url, file=sys.stderr); time.sleep(5)
    return None
def wiki(lang, page, nome=None):
    import urllib.parse
    url = f"https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(page)}&prop=wikitext&format=json&redirects=1"
    nome = nome or f"wiki_{lang}_{page.replace(' ','_').replace('/','_')}.json"
    t = baixar(url, nome)
    if not t: return None
    try:
        return json.loads(t)["parse"]["wikitext"]["*"]
    except Exception:
        return None
if __name__ == "__main__":
    a = sys.argv[1:]
    for nome, url in zip(a[::2], a[1::2]):
        t = baixar(url, nome); print(nome, len(t) if t else None)
