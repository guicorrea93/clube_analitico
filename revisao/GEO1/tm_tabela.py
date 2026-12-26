"""Lê a página 'tabelle' do transfermarkt: lista de dicts (pos, nome, j, v, e, d, gp, gc, pts)."""
import re, html


def ler(caminho):
    s = open(caminho, encoding='utf-8', errors='replace').read()
    out = []
    i = s.find('class="items"')
    if i < 0:
        return out
    corpo = s[i:s.find('</table>', i)]
    for tr in re.findall(r'<tr>(.*?)</tr>', corpo, re.S):
        nome = re.search(r'class="no-border-links hauptlink">\s*<a title="([^"]+)"', tr)
        tds = re.findall(r'<td class="(?:zentriert|zentriert grid-col-extended)">([^<]*)</td>', tr)
        pos = re.search(r'<td class="rechts hauptlink"[^>]*>\s*(\d+)', tr)
        if nome and len(tds) >= 7:
            gp, gc = tds[4].split(':')
            out.append(dict(pos=int(pos.group(1)) if pos else None, nome=html.unescape(nome.group(1)), j=int(tds[0]),
                            v=int(tds[1]), e=int(tds[2]), d=int(tds[3]), gp=int(gp), gc=int(gc), pts=int(tds[6].split(':')[0])))
    return out
