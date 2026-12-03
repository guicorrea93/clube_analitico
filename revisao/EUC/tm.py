"""Leitor do 'gesamtspielplan' do transfermarkt (uma página por temporada: rodada, data, mandante, placar, visitante).
Uso: python -I -X utf8 revisao/EUC/tm.py <slug> <codigo_tm> <saison_id> <temporada_no_banco> [url-slug]
ex.: python -I -X utf8 revisao/EUC/tm.py gdr-1 DDR 1975 1975/76 ddr-oberliga"""
import html, re, sys
sys.path.insert(0, "revisao/EUC")
from baixar import get
from comparar import comparar, imprimir


def ler(t):
    jogos = []
    for bloco in re.split(r'<div class="content-box-headline">', t)[1:]:
        md = re.match(r"\s*(\d+)\.\s*Matchday", bloco)
        data = None
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", bloco, re.S):
            d = re.search(r'<td class="hide-for-small">\s*\w*\s*<a href="/aktuell/waspassiertheute/aktuell/new/datum/(\d{4}-\d\d-\d\d)"', tr)
            if d:
                data = d.group(1)
            r = re.search(r'<td class="zentriert hauptlink">(?:&nbsp;)?<a [^>]*spielbericht[^>]*>\s*(?:<span[^>]*>)?\s*(\d+):(\d+)', tr)
            nomes = re.findall(r'<td class="[^"]*hauptlink[^"]*">(?:<span class="tabellenplatz">[^<]*</span>(?:&nbsp;)*)?<a title="([^"]*)" href="/[^"]*/spielplan/verein/(\d+)', tr)
            if r and len(nomes) >= 2:
                jogos.append((data, html.unescape(nomes[0][0]) + "#" + nomes[0][1], html.unescape(nomes[-1][0]) + "#" + nomes[-1][1],
                              int(r.group(1)), int(r.group(2))))
    return jogos


if __name__ == "__main__":
    slug, cod, sid, temp = sys.argv[1:5]
    us = sys.argv[5] if len(sys.argv) > 5 else "x"
    t = get(f"https://www.transfermarkt.com/{us}/gesamtspielplan/wettbewerb/{cod}/saison_id/{sid}")
    js = ler(t)
    r = comparar(slug, temp, js)
    imprimir(r)
