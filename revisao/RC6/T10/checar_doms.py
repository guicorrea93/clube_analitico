"""RC6/T10: nos DOMs salvos (telas.sh ... dom), procura 'null', 'NaN', 'undefined', 'None' e 'nullº' no texto visível e
mostra a bandeira e o selo/título do cabeçalho de cada tela. Só leitura. Uso: python -I -X utf8 checar_doms.py PASTA_TELAS"""
import sys, os, re, html, collections
sys.stdout.reconfigure(encoding="utf-8")
P = sys.argv[1]
for f in sorted(os.listdir(P)):
    if not f.endswith(".html"): continue
    s = open(os.path.join(P, f), encoding="utf-8", errors="replace").read()
    corpo = s[s.find("<body"):]
    corpo = re.sub(r"<script.*?</script>|<style.*?</style>", " ", corpo, flags=re.S)
    vis = re.sub(r"<[^>]+>", " ", corpo)
    vis = html.unescape(vis)
    ruins = collections.Counter(m.group(0) for m in re.finditer(r"\b(null|NaN|undefined|None|Infinity)\b|nullº", vis))
    alts = re.findall(r'<img[^>]+src="(bandeiras/[^"?]+)[^"]*"', corpo)
    selo = re.search(r'data-t="selo"[^>]*>(.*?)</span>', corpo, re.S)
    h1 = re.search(r'<h1 data-t="h1"[^>]*>(.*?)</h1>', corpo, re.S)
    t = lambda m: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))).strip() if m else "-"
    print(f"{f[:-5]:40s} ruins={dict(ruins) or '-'} band={sorted(set(alts))} selo='{t(selo)[:60]}' h1='{t(h1)[:60]}' tam={len(vis)}")
