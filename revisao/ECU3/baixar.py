"""Baixa páginas com cache (1 pedido a cada 2 s, 429 = espera 45 s). Uso:
python -I revisao/ECU3/baixar.py <PREFIXO> <nome_arquivo> <url>   (ou: wiki <PREFIXO> <lang> <título>)"""
import sys, os, time, json, urllib.request, urllib.parse, urllib.error
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
def baixar(prefixo, nome, url):
    d = f"data/cache/revisao/{prefixo}/"; os.makedirs(d, exist_ok=True)
    p = d + nome
    if os.path.exists(p): return p, "cache"
    for tent in range(4):
        time.sleep(2)
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60)
            b = r.read(); open(p, "wb").write(b); return p, f"ok {len(b)}"
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(45); continue
            return None, f"HTTP {e.code}"
        except Exception as e:
            return None, f"erro {e}"
    return None, "429 repetido"
def wiki(prefixo, lang, titulo):
    url = f"https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(titulo)}&prop=wikitext&format=json&redirects=1"
    nome = f"wiki_{lang}_" + "".join(c if c.isalnum() else "_" for c in titulo) + ".json"
    p, st = baixar(prefixo, nome, url)
    if p:
        j = json.load(open(p, encoding="utf-8"))
        if "error" in j: os.remove(p); return None, "não existe: " + j["error"].get("info", "")
        txt = j["parse"]["wikitext"]["*"]; open(p[:-5] + ".txt", "w", encoding="utf-8").write(txt)
        return p[:-5] + ".txt", st + " -> " + j["parse"]["title"]
    return p, st
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "wiki":
        for t in a[3:]: print(t, wiki(a[1], a[2], t))
    else: print(baixar(a[0], a[1], a[2]))
