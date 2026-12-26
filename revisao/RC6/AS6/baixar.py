"""AS6 (RC6): baixa páginas com educação (1 pedido a cada 2 s, cache em data/cache/revisao/RC6/AS6/, 429 = espera 45 s).
Uso: python -I revisao/RC6/AS6/baixar.py <nome_no_cache> <url>
     python -I revisao/RC6/AS6/baixar.py --wiki <lang> <nome_no_cache> <título>   (API parse, wikitext em JSON)
"""
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

CACHE = Path("data/cache/revisao/RC6/AS6")
UA = "clube-analitico-revisao/1.0 (uso pessoal)"


def baixar(nome, url):
    arq = CACHE / nome
    if arq.exists():
        return arq
    CACHE.mkdir(parents=True, exist_ok=True)
    for _ in range(3):
        time.sleep(2)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                arq.write_bytes(r.read())
                return arq
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45)
                continue
            raise
    raise RuntimeError("429 três vezes")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--wiki":
        lang, nome, titulo = a[1], a[2], a[3]
        url = f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
            {"action": "parse", "page": titulo, "prop": "wikitext", "format": "json", "redirects": 1})
        print(baixar(nome, url))
    else:
        print(baixar(a[0], a[1]))
