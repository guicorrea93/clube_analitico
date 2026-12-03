"""Lê as tabelas de campeões da Wikipédia en (HTML no cache) dos 5 estaduais: ano -> linha de células.
Uso: python -I revisao/BRB/wiki_en.py -> revisao/BRB/wiki_en.json"""
import glob, html, json, re, sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
CACHE = AQUI.parents[1] / "data" / "cache" / "revisao" / "BRB"
PAG = {"bra-ce-1": "Cearense", "bra-go-1": "Goiano", "bra-sc-1": "Catarinense", "bra-ba-1": "Baiano", "bra-pe-1": "Pernambucano"}


def limpo(s):
    s = re.sub(r"<sup.*?</sup>", "", s, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


saida = {}
for slug, p in PAG.items():
    arq = glob.glob(str(CACHE / ("en.wikipedia.org_wiki_Campeonato_%s_*.html" % p)))[0]
    t = open(arq, encoding="utf-8").read()
    anos = {}
    for tab in re.findall(r"<table[^>]*wikitable.*?</table>", t, flags=re.S):
        for tr in re.findall(r"<tr.*?</tr>", tab, flags=re.S):
            cel = [limpo(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, flags=re.S)]
            if cel and re.match(r"^(19|20)\d\d\b", cel[0]):
                anos.setdefault(cel[0][:4], []).append(cel)
    saida[slug] = anos
    print(slug, len(anos))
(AQUI / "wiki_en.json").write_text(json.dumps(saida, ensure_ascii=False, indent=0), encoding="utf-8")
