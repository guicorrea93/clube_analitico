"""(copiado de revisao/DOM1/tm.py, que veio do HUN1, em 16/12/2026) Lê a página 'gesamtspielplan' do transfermarkt: lista (data, mandante, visitante, gm, gv, rodada)."""
import re, html
def ler(caminho):
    s = open(caminho, encoding="utf-8", errors="replace").read()
    out = []
    rodada = None
    data = None
    # percorre blocos de rodada
    for bloco in re.split(r'<div class="content-box-headline">', s)[1:]:
        m = re.match(r"\s*([^<]+)</div>", bloco)
        rot = m.group(1).strip() if m else ""
        mr = re.match(r"(\d+)\.Matchday", rot)
        rodada = int(mr.group(1)) if mr else rot
        data = None
        for tr in re.findall(r"<tr>(.*?)</tr>", bloco, re.S):
            md = re.search(r'datum/(\d{4}-\d{2}-\d{2})', tr)
            if md: data = md.group(1)
            times = re.findall(r'class="text-right no-border-rechts hauptlink">.*?title="([^"]+)"', tr, re.S)
            fora = re.findall(r'class="no-border-links hauptlink">.*?title="([^"]+)"', tr, re.S)
            res = re.search(r'href="/[^"]*/index/spielbericht/\d+">([^<]+)</a>', tr)
            if times and fora and res:
                r = res.group(1).strip()
                mm = re.match(r"(\d+):(\d+)", r)
                gm, gv = (int(mm.group(1)), int(mm.group(2))) if mm else (None, None)
                out.append(dict(data=data, m=html.unescape(times[0]), v=html.unescape(fora[0]), gm=gm, gv=gv, rodada=rodada, res=r))
    return out
if __name__ == "__main__":
    import sys
    js = ler(sys.argv[1]); print(len(js)); [print(j) for j in js[:5]]
