"""Baixa o wikitexto de uma página da Wikipédia (API parse) com cache. python -I revisao/AFC/wiki.py <lang> <titulo>"""
import sys, os, json, urllib.parse
sys.path.insert(0, os.path.join(os.getcwd(), "revisao", "AFC"))
import baixar
def wikitexto(lang, titulo):
    url = f"https://{lang}.wikipedia.org/w/api.php?action=parse&page={urllib.parse.quote(titulo)}&prop=wikitext&redirects=1&format=json"
    nome = f"wiki_{lang}_" + "".join(ch if ch.isalnum() else "_" for ch in titulo)[:120] + ".json"
    arq = baixar.pegar(url, nome)
    if not arq: return None
    d = json.load(open(arq, encoding="utf-8"))
    if "error" in d:
        os.remove(arq); return None
    return d["parse"]["wikitext"]["*"]
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    t = wikitexto(sys.argv[1], sys.argv[2]); print(t if t else "NADA")
