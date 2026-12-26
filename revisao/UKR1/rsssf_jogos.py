"""Revisão UKR1/BLR1: leitor simples dos jogos das páginas de temporada da RSSSF já baixadas pela coleta
(data/coleta/<slug>/rsssf/), só para desempatar data, mando e placar entre o pacote e o transfermarkt.
ler(slug, arquivo, ano_ini, ano_fim) -> lista de dict(data, m, v, gm, gv, linha). A data vem do cabeçalho da rodada
("Round 1, played on July 25th", "[Jul 7]", "[8 Jul]") ou da marca no fim da linha ("[November 16]")."""
import re

MESES = {m: i + 1 for i, m in enumerate(['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'])}
RX_D1 = re.compile(r'\[\s*([A-Za-z]{3})[a-z]*\.?\s+(\d{1,2})(?:st|nd|rd|th)?(?:\s*[,\-]\s*\d{1,2})*\s*\]')   # [Jul 7] [November 16] [Jul 19,20]
RX_D2 = re.compile(r'\[\s*(\d{1,2})(?:\s*[,\-]\s*\d{1,2})*\s+([A-Za-z]{3})[a-z]*\.?\s*\]')                     # [8 Jul] [8,9 Jul]
RX_D3 = re.compile(r'played on\s+([A-Za-z]{3})[a-z]*\s+(\d{1,2})', re.I)                    # played on July 25th
RX_J1 = re.compile(r'^\s*(?P<m>[^\[\]\d:]+?)\s+-\s+(?P<v>[^\[\]\d:]+?)\s+(?P<a>\d+):(?P<b>\d+)')   # A - B 2:0
RX_J2 = re.compile(r'^\s*(?P<m>[^\[\]\d]*?[^\s\d\[\]])\s+(?P<a>\d+)\s*-\s*(?P<b>\d+)\s+(?P<v>[^\[\]\(\d][^\[\]\(]*?)\s*(?:\(|\[|Att|$)')


def texto(caminho):
    raw = open(caminho, 'rb').read()
    if raw[:2] in (b'\xff\xfe', b'\xfe\xff'):
        return raw.decode('utf-16')
    if raw[:3] == b'\xef\xbb\xbf':
        return raw[3:].decode('utf-8', 'replace')
    try:
        return raw.decode('utf-8')
    except UnicodeDecodeError:
        return raw.decode('cp1252', 'replace')


def _data(mes, dia, ano_ini, ano_fim):
    m = MESES.get(mes[:3].lower())
    if not m:
        return None
    ano = ano_ini if (ano_ini == ano_fim or m >= 7) else ano_fim
    return f'{ano:04d}-{m:02d}-{int(dia):02d}'


def ler(caminho, ano_ini, ano_fim):
    out = []
    cur = cur_ult = None
    for l in texto(caminho).splitlines():
        l = re.sub(r'<[^>]+>', '', l)
        jm = RX_J1.match(l) or RX_J2.match(l)
        if jm and not re.match(r'\s*\d+\.', l):
            d = None
            fim = l[jm.end():]
            md = RX_D1.search(fim) or RX_D2.search(fim)
            if md:
                g = md.groups()
                d = _data(g[0], g[1], ano_ini, ano_fim) if g[0].isalpha() else _data(g[1], g[0], ano_ini, ano_fim)
            out.append(dict(data=d or cur, ult=d or cur_ult, m=jm.group('m').strip(), v=jm.group('v').strip(), gm=int(jm.group('a')),
                            gv=int(jm.group('b')), linha=l.strip(), propria=bool(d)))
            continue
        md = RX_D3.search(l) or RX_D1.search(l) or RX_D2.search(l)
        if not md and re.match(r'\s*(Round|Tour|Matchday)\s+\d+', l, re.I):   # rodada sem data: não herda a da anterior
            cur = cur_ult = None
        if md and not jm:
            g = md.groups()
            cur = _data(g[0], g[1], ano_ini, ano_fim) if g[0].isalpha() else _data(g[1], g[0], ano_ini, ano_fim)
            dias = re.findall(r'\d{1,2}', md.group(0))
            cur_ult = _data(g[0], dias[-1], ano_ini, ano_fim) if g[0].isalpha() else _data(g[1], dias[-1], ano_ini, ano_fim)
            if cur and cur_ult and cur_ult < cur:   # faixa que passa do mês: fica só o 1º dia
                cur_ult = cur
    return out
