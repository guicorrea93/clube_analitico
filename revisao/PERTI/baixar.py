"""Baixa páginas para a 1ª revisão da letra b (cache em data/cache/revisao/<PREFIXO>/).
Uso: python -I revisao/PERTI/baixar.py <PREFIXO> <nome_arquivo> <url>
     python -I revisao/PERTI/baixar.py <PREFIXO> wiki:<lang>:<Título>   (wikitext pela API)
Educado: 2 s entre pedidos, 429 espera 45 s, User-Agent identificável, nunca baixa de novo."""
import sys, os, time, json, urllib.request, urllib.parse, urllib.error
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
def baixar(pref, nome, url=None):
    d = f"data/cache/revisao/{pref}/"
    os.makedirs(d, exist_ok=True)
    if nome.startswith("wiki:"):
        _, lang, tit = nome.split(":", 2)
        url = f"https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(tit)}&prop=wikitext&format=json&redirects=1"
        nome = f"wiki_{lang}_{tit.replace(' ', '_').replace('/', '_')}.txt"
        wiki = True
    else:
        wiki = False
    alvo = d + nome
    if os.path.exists(alvo):
        return alvo
    for tent in range(4):
        time.sleep(2)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "es,en;q=0.8"})
            data = urllib.request.urlopen(req, timeout=60).read()
            break
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(45); continue
            print("ERRO", e.code, url, file=sys.stderr); return None
        except Exception as e:
            print("ERRO", e, url, file=sys.stderr); time.sleep(5)
    else:
        return None
    if wiki:
        j = json.loads(data)
        if "error" in j:
            print("ERRO wiki", j["error"].get("info"), url, file=sys.stderr); return None
        open(alvo, "w", encoding="utf-8").write(j["parse"]["wikitext"]["*"])
    else:
        open(alvo, "wb").write(data)
    return alvo
if __name__ == "__main__":
    a = sys.argv
    print(baixar(a[1], a[2], a[3] if len(a) > 3 else None))
