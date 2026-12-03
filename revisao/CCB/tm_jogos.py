"""Lê a página 'gesamtspielplan' do transfermarkt (todos os jogos de uma temporada) -> lista (data, mandante, gm, gv, visitante, id).
Uso: python -I revisao/CCB/tm_jogos.py arquivo.html"""
import re, sys, html
def ler(caminho):
    t = open(caminho, encoding="utf-8").read()
    out = []; data = None
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
        m = re.search(r'datum/(\d{4}-\d{2}-\d{2})"', tr)
        if m: data = m.group(1)
        r = re.search(r'class="ergebnis-link"[^>]*id="(\d+)"[^>]*>\s*(\d+):(\d+)', tr)
        if not r: continue
        nomes = re.findall(r'<td class="[^"]*hauptlink[^"]*"><a title="([^"]+)"', tr)
        times = re.findall(r'<a title="([^"]+)" href="/[^"]+/spielplan/verein/', tr)
        nomes = list(dict.fromkeys(times))
        if len(nomes) < 2: continue
        out.append((data, html.unescape(nomes[0]), int(r.group(2)), int(r.group(3)), html.unescape(nomes[-1]), r.group(1)))
    return out
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    js = ler(sys.argv[1]); print(len(js))
    for j in js[:5]: print(j)
