"""Revisão THA1: nomes dos artigos de temporada da Wikipédia em tailandês (da lista de campeões do artigo "ไทยลีก") e
download (baixar_thwiki). Uso (raiz): python -I revisao/THA1/temporadas_th.py"""
import json, re, sys
sys.path.insert(0, 'revisao/THA1')
from baixar_thwiki import wikitext
sys.stdout.reconfigure(encoding='utf-8')
PACOTE = ['1996/97', '1997', '1998', '1999', '2000', '2001/02', '2002/03', '2003/04', '2004/05', '2006', '2007', '2008',
          '2009', '2010', '2011', '2012', '2013', '2014', '2015', '2016', '2017', '2018', '2019', '2020/21', '2021/22',
          '2022/23', '2023/24', '2024/25', '2025/26']


def artigos():
    w = wikitext('ไทยลีก')[1]
    sec = w[w.find('==ทำเนียบสโมสรชนะเลิศ=='):w.find('== จำนวนครั้งที่ชนะเลิศ')]
    nomes = re.findall(r"\|\[\[([^|\]]*ฤดูกาล[^|\]]*)\|", sec)
    return dict(zip(PACOTE, nomes))


if __name__ == '__main__':
    for tp, pg in artigos().items():
        t, w = wikitext(pg)
        print(tp, pg, '->', t, len(w) if w else None, flush=True)
