"""Revisão CRO1: leitor do arquivo oficial hnl.hr (povijest/rezultati-i-poretci/?sid=N).
ler(n) -> {'jogos': [dict(fase, rodada, data, m, v, gm, gv)], 'tabelas': [(fase, [dict(pos, clube, j, v, e, d, gp, gc, pts)])]}"""
import html, re

TEMPS = ['1992'] + [f'{a}/{str(a+1)[2:]}' for a in range(1992, 2026)]
SID = {t: i + 1 for i, t in enumerate(TEMPS)}


def conserta(s):
    if 'Ĺ' in s or 'Ä' in s or 'Â' in s:
        try:
            return s.encode('cp1250').decode('utf-8')
        except Exception:
            return s
    return s


def limpa(s):
    s = re.sub(r'<[^>]+>', '', s)
    return conserta(html.unescape(s)).replace('\xa0', ' ').strip()


def num(x):
    x = x.replace('+', '').strip()
    return int(x) if re.fullmatch(r'-?\d+', x) else None


def linha(cs):
    if len(cs) >= 10 and cs[7] == '' and num(cs[8]) is not None:  # 2011/12: coluna vazia entre G+ e G-
        cs = cs[:7] + [cs[8], '', cs[9]] + cs[10:]
    return dict(pos=cs[0], clube=cs[1], j=num(cs[2]), v=num(cs[3]), e=num(cs[4]), d=num(cs[5]),
                gp=num(cs[6]), gc=num(cs[7]), pts=num(cs[9]), extra=cs[10:], cru=cs)


def ler(t):
    n = SID[t]
    tx = open(f'data/cache/revisao/CRO1/hnlhr_{n}.html', encoding='utf-8').read()
    a = tx.find('id="tabContent1"'); b = tx.find('id="tabContent2"'); c = tx.find('id="pnlRightAfter"')
    res, tab = tx[a:b], tx[b:c]
    jogos = []
    fase = ''
    rodada = None
    for m in re.finditer(r'<h2[^>]*>(.*?)</h2>|<th colspan="6">(.*?)</th>|<tr><td>([^<]*)</td><td>(.*?)</td><td>(.*?)</td><td>\s*:\s*</td><td>(.*?)</td><td>(.*?)</td>', res, re.S):
        if m.group(1) is not None:
            fase = limpa(m.group(1)); continue
        if m.group(2) is not None:
            rodada = limpa(m.group(2)); continue
        d = limpa(m.group(3))
        dm = re.match(r'(\d\d)\.(\d\d)\.(\d{4})', d)
        jogos.append(dict(fase=fase, rodada=rodada, data=f'{dm.group(3)}-{dm.group(2)}-{dm.group(1)}' if dm else d,
                          m=limpa(m.group(4)), gm=limpa(m.group(5)), gv=limpa(m.group(6)), v=limpa(m.group(7))))
    tabelas = []
    for m in re.finditer(r'<h2[^>]*>(.*?)</h2>\s*<div id="ljestvica"[^>]*>\s*<table class="table1">(.*?)</table>', tab, re.S):
        linhas = []
        for r in re.finditer(r'<tr>(.*?)</tr>', m.group(2), re.S):
            cs = [limpa(x) for x in re.findall(r'<td[^>]*>(.*?)</td>', r.group(1), re.S)]
            if len(cs) >= 10:
                linhas.append(linha(cs))
        tabelas.append((limpa(m.group(1)), linhas))
    if not tabelas:  # páginas sem h2 na tabela
        for m in re.finditer(r'<table class="table1">(.*?)</table>', tab, re.S):
            linhas = []
            for r in re.finditer(r'<tr>(.*?)</tr>', m.group(1), re.S):
                cs = [limpa(x) for x in re.findall(r'<td[^>]*>(.*?)</td>', r.group(1), re.S)]
                if len(cs) >= 10:
                    linhas.append(linha(cs))
            tabelas.append(('', linhas))
    return dict(jogos=jogos, tabelas=tabelas)
