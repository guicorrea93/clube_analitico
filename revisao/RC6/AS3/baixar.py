"""RC6/AS3: baixa 2 páginas (th ไทยลีก, wikitext; transfermarkt artilheiros 2025/26) para data/cache/revisao/RC6/AS3/."""
import urllib.request, urllib.parse, time, json
UA = {"User-Agent": "clube-analitico-revisao/1.0 (uso pessoal)"}
D = "data/cache/revisao/RC6/AS3/"
urls = {
 "th_thaileague.json": "https://th.wikipedia.org/w/api.php?" + urllib.parse.urlencode({"action": "parse", "page": "ไทยลีก", "prop": "wikitext", "format": "json", "formatversion": "2"}),
 "tm_artilheiros_2025.html": "https://www.transfermarkt.com/thai-league/torschuetzenliste/wettbewerb/THA1/saison_id/2025",
}
for nome, u in urls.items():
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        open(D + nome, "wb").write(r); print(nome, len(r))
    except Exception as e:
        print(nome, "ERRO", e)
    time.sleep(2.5)
