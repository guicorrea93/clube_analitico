"""transfermarkt: todos os jogos de uma temporada (gesamtspielplan)."""
import html
import re
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import pegar

LIGA = {"aut-1": ("bundesliga", "A1"), "sui-1": ("super-league", "C1"), "den-1": ("superligaen", "DK1"),
        "nor-1": ("eliteserien", "NO1")}


def jogos(slug, saison_id):
    nome, cod = LIGA[slug]
    u = f"https://www.transfermarkt.com/{nome}/gesamtspielplan/wettbewerb/{cod}/saison_id/{saison_id}"
    t = pegar(u)
    out = []
    data = None
    rod = None
    for bloco in re.split(r'(?=<div class="content-box-headline">)', t):
        m = re.search(r'content-box-headline">\s*(\d+)\.Matchday', bloco)
        if m:
            rod = int(m.group(1))
        for tr in re.findall(r"<tr>(.*?)</tr>", bloco, flags=re.S):
            md = re.search(r'datum/(\d{4}-\d{2}-\d{2})', tr)
            if md and 'hide-for-small' in tr:
                data = md.group(1)
            mr = re.search(r'class="ergebnis-link"[^>]*>([^<]*)</a>', tr)
            if not mr:
                continue
            times = re.findall(r'class="[^"]*hauptlink[^"]*"><a title="([^"]*)"', tr)
            if len(times) < 2:
                times = re.findall(r'<a title="([^"]+)" href="/[^"]+/spielplan/verein/', tr)
                times = [times[0], times[-1]] if times else []
            sc = html.unescape(mr.group(1)).strip()
            ms = re.match(r"(\d+):(\d+)", sc)
            if len(times) >= 2 and ms:
                out.append({"data": data, "rodada": rod, "m": html.unescape(times[0]), "v": html.unescape(times[-1]),
                            "gm": int(ms.group(1)), "gv": int(ms.group(2)), "txt": sc})
    return out, u


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    js, u = jogos(sys.argv[1], sys.argv[2])
    print(u, len(js))
    for j in js[:5] + js[-3:]:
        print(j)
