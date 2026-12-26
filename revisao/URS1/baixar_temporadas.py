"""Baixa as páginas de temporada da Wikipédia russa (URSS e Rússia) a partir das listas."""
import re, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ruwiki import wikitext
sys.stdout.reconfigure(encoding='utf-8')
def titulos_urs():
    t = wikitext('URS1', 'Чемпионат СССР по футболу')
    out = []
    for m in re.finditer(r'^!\s*\[\[(Чемпионат СССР по футболу 19\d\d[^|\]]*)\|([^\]]+)\]\]<br>', t, re.M):
        out.append((m.group(2), m.group(1)))
    return out
def titulos_rus():
    t = wikitext('RUS1', 'Чемпионат России по футболу')
    out = []
    for m in re.finditer(r'\[\[(Чемпионат России по футболу (?:19|20)\d\d(?:/\d\d(?:\d\d)?)?)\|([^\]]+)\]\]', t):
        if (m.group(2), m.group(1)) not in out: out.append((m.group(2), m.group(1)))
    return out
if __name__ == '__main__':
    qual = sys.argv[1]
    lst = titulos_urs() if qual == 'URS1' else titulos_rus()
    json.dump(lst, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', qual, 'titulos_ruwiki.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    for rot, tit in lst:
        w = wikitext(qual, tit)
        print(rot, tit, len(w or ''))
