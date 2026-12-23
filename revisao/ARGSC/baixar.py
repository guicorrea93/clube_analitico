"""Baixa páginas (Wikipédia pela API e outras) para data/cache/revisao/<PREFIXO>/, com cache, 1 pedido a cada 2 s, 429 = 45 s.
Uso: python revisao/ARGSC/baixar.py <PREFIXO> wiki <lang> <titulo> [<titulo> ...]
     python revisao/ARGSC/baixar.py <PREFIXO> url <nome_arquivo> <url>
     python revisao/ARGSC/baixar.py <PREFIXO> busca <lang> <texto>"""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
_ult = [0.0]

def pegar(url):
    for tent in range(4):
        espera = 2 - (time.time() - _ult[0])
        if espera > 0: time.sleep(espera)
        _ult[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return urllib.request.urlopen(req, timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(45); continue
            raise
    raise RuntimeError("429 repetido: " + url)

def nome_seguro(s): return re.sub(r"[^\w.-]+", "_", s)[:150]

def wiki(pref, lang, titulo):
    pasta = RAIZ / "data/cache/revisao" / pref / "wiki"; pasta.mkdir(parents=True, exist_ok=True)
    arq = pasta / f"{lang}_{nome_seguro(titulo)}.json"
    if arq.exists(): return json.loads(arq.read_text(encoding="utf-8"))
    url = (f"https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(titulo)}"
           "&prop=wikitext&redirects=1&format=json&formatversion=2")
    d = json.loads(pegar(url))
    arq.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    return d

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    pref, modo = sys.argv[1], sys.argv[2]
    if modo == "wiki":
        lang = sys.argv[3]
        for t in sys.argv[4:]:
            d = wiki(pref, lang, t)
            if "error" in d: print("FALTA", lang, t, d["error"].get("info"))
            else: print("ok", lang, t, "->", d["parse"]["title"], len(d["parse"]["wikitext"]))
    elif modo == "busca":
        lang = sys.argv[3]; q = " ".join(sys.argv[4:])
        url = f"https://{lang}.wikipedia.org/w/api.php?action=query&list=search&srsearch={urllib.parse.quote(q)}&format=json&srlimit=15"
        for r in json.loads(pegar(url))["query"]["search"]: print(r["title"])
    elif modo == "url":
        pasta = RAIZ / "data/cache/revisao" / pref; arq = pasta / sys.argv[3]
        if not arq.exists(): arq.write_bytes(pegar(sys.argv[4]))
        print("ok", arq, arq.stat().st_size)
