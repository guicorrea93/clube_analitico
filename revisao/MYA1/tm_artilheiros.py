"""Revisão AS24 (02/01/2027): os 5 primeiros da lista de artilheiros do transfermarkt ("torschuetzenliste") de uma
liga e temporada, para a 2ª fonte da D-75. Cache em data/cache/revisao/<P>/ (2 s entre pedidos).
Uso (raiz): python -I revisao/PHI1/tm_artilheiros.py <P> <url com {}> <saison> [...]"""
import html, re, sys, time, urllib.request
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
P, URL = sys.argv[1], sys.argv[2]
C = Path(f'data/cache/revisao/{P}'); C.mkdir(parents=True, exist_ok=True)
for s in sys.argv[3:]:
    cod = re.search(r'wettbewerb/([^/]+)/', URL).group(1)
    f = C / f'tmart_{cod}_{s}.html'
    if not f.exists():
        req = urllib.request.Request(URL.format(s), headers={'User-Agent': 'clube-analitico-revisao/1.0 (uso pessoal)'})
        f.write_bytes(urllib.request.urlopen(req, timeout=60).read()); time.sleep(2)
    t = f.read_text(encoding='utf-8', errors='replace')
    tab = t.split('class="items"')[1] if 'class="items"' in t else ''
    out = []
    for r in re.split(r'<tr class="(?:odd|even)">', tab)[1:6]:
        nome = re.findall(r'<a title="([^"]+)" href="[^"]*/profil/spieler/', r)
        gols = re.findall(r'<td class="zentriert hauptlink"><a[^>]*>(\d+)</a>', r)
        clube = re.findall(r'<td class="zentriert"><a title="([^"]+)" href="[^"]*/startseite/verein/', r)
        if nome and gols: out.append(f"{html.unescape(nome[0])} ({html.unescape(clube[0]) if clube else '?'}) {gols[-1]}")
    tit = re.search(r'<title>([^<|]*)', t)
    print(s, '|', tit.group(1).strip() if tit else '', '|', '; '.join(out))
