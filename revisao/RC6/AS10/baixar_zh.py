import urllib.request, urllib.parse, json, sys, time
sys.stdout.reconfigure(encoding="utf-8")
out = sys.argv[1]
for nome, titulo in [("zh_jiaA", "中国足球甲级A组联赛")] + [(a, b) for a, b in zip(sys.argv[2::2], sys.argv[3::2])]:
    q = urllib.parse.urlencode({"action": "parse", "page": titulo, "prop": "wikitext", "format": "json", "redirects": 1})
    r = urllib.request.Request("https://zh.wikipedia.org/w/api.php?" + q, headers={"User-Agent": "clube-analitico-revisao/1.0 (uso pessoal)"})
    d = urllib.request.urlopen(r, timeout=60).read()
    open(f"{out}/{nome}.json", "wb").write(d)
    print(nome, len(d)); time.sleep(2)
