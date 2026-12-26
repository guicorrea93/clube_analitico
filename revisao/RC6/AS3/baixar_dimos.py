"""RC6/AS3: baixa as páginas de rótulo "Liga Malaysia 1997/1998" do arquivo dimos (MAS1-018) para data/cache/revisao/RC6/AS3/."""
import urllib.request, time
UA = {"User-Agent": "clube-analitico-revisao/1.0 (uso pessoal)"}
for a in ("1997", "1998"):
    u = f"https://malaysiafootball-dimos.blogspot.com/search/label/Liga%20Malaysia%20{a}"
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        open(f"data/cache/revisao/RC6/AS3/dimos_label_{a}.html", "wb").write(r); print(a, len(r))
    except Exception as e:
        print(a, "ERRO", e)
    time.sleep(2.5)
