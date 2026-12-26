"""Lê as tabelas de classificação das páginas de temporada da Wikipédia russa (wikitext em cache).
tabelas(wikitext) -> lista de tabelas; cada tabela = (titulo_secao, [linhas]); linha = dict(pos, artigo, nome, j, v, e, d, gp, gc, pts, ajuste)"""
import re

RE_LINK = re.compile(r"\[\[([^\]|#]+)(?:\|([^\]]+))?\]\]")
RE_GOLS = re.compile(r"^(\d+)\s*(?:-|—|–|&minus;|−)\s*(\d+)$")


def limpa(c):
    c = re.sub(r"<ref[^>]*/>", "", c)
    c = re.sub(r"<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\{\{(?:nobr|nowrap|s)\|([^{}]*)\}\}", r"\1", c, flags=re.I)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"<[^>]+>", " ", c)
    c = c.replace("'''", "").replace("''", "")
    if '|' in c and not c.strip().startswith('[['):
        # atributos de célula: style="..." | valor
        partes = re.split(r"\|(?![^\[]*\]\])", c)
        if len(partes) > 1 and ('=' in partes[0] or partes[0].strip() == ''):
            c = partes[-1]
    return c.strip()


def celulas(linha):
    linha = linha.strip()
    if linha.startswith('|'):
        linha = linha[1:]
    # separa por || sem quebrar [[a|b]]
    out, nivel, buf, i = [], 0, '', 0
    while i < len(linha):
        if linha.startswith('[[', i) or linha.startswith('{{', i):
            nivel += 1; buf += linha[i:i + 2]; i += 2; continue
        if linha.startswith(']]', i) or linha.startswith('}}', i):
            nivel = max(0, nivel - 1); buf += linha[i:i + 2]; i += 2; continue
        if nivel == 0 and linha.startswith('||', i):
            out.append(buf); buf = ''; i += 2; continue
        buf += linha[i]; i += 1
    out.append(buf)
    return out


def num(c):
    c = limpa(c)
    m = re.match(r"^(\d+)", c)
    return int(m.group(1)) if m else None


def linha_tabela(cels):
    cl = [limpa(c) for c in cels]
    # célula de gols: a última que casa com "a-b"
    ig = None
    for i, c in enumerate(cl):
        if RE_GOLS.match(c.replace(' ', '')):
            ig = i
    ints = [bool(re.match(r"^\d+$", c)) for c in cl]
    if len(cl) >= 9 and all(ints[-6:]) and not ints[-7] and not (ig is not None and ig >= len(cl) - 3):
        # formato sem "И" e com gols em 2 colunas (1938): В Н П З П О no fim
        v, e, d, gp, gc, pts0 = [int(c) for c in cl[-6:]]
        cl = cl[:-6] + [str(v + e + d), str(v), str(e), str(d), '%d-%d' % (gp, gc), str(pts0)]
        cels = cels[:-6] + ['', '', '', '', '', '']
        ig = len(cl) - 2
    if ig is None:
        return None
    if ig < 5:
        return None
    try:
        nums = [int(re.match(r"\d+", cl[k]).group()) if re.match(r"^\d+", cl[k]) else None for k in range(max(0, ig - 6), ig)]
        j, v, e, d = [int(re.match(r"\d+", cl[k]).group()) for k in range(ig - 4, ig)]
        # 1973: И В Нв Нп П
        if ig >= 6 and re.match(r"^\d+$", cl[ig - 5]) and int(cl[ig - 5]) == j + v + e + d and j + v + e + d > 0:
            j, v, e, d = int(cl[ig - 5]), j, v + e, d
    except Exception:
        return None
    gp, gc = map(int, RE_GOLS.match(cl[ig].replace(' ', '')).groups())
    pts, aj = None, 0
    if ig + 1 < len(cl):
        mp = re.match(r"^(\d+)\s*(?:\((?:[^\d+−-]*)([+−-]?\s*\d+)\))?", cl[ig + 1])
        if mp:
            pts = int(mp.group(1))
            if mp.group(2):
                aj = int(mp.group(2).replace('−', '-').replace(' ', ''))
    # clube: a primeira célula com link que não é Файл
    art, nome = None, None
    for c in cels[:ig - 4]:
        for m in RE_LINK.finditer(c):
            if m.group(1).startswith(('Файл:', 'File:', 'Изображение:')):
                continue
            art, nome = m.group(1).strip(), (m.group(2) or m.group(1)).strip()
            break
        if art:
            break
    if not art:
        # sem link: texto da 2ª célula
        for c in cl[:ig - 4]:
            if c and not re.match(r"^\d+$", c):
                nome = c; break
    pos = None
    c0 = cels[0]
    if 'Gold' in c0 or 'Золот' in c0:
        pos = 1
    elif 'Silver' in c0:
        pos = 2
    elif 'Bronze' in c0:
        pos = 3
    else:
        pos = num(c0)
    return dict(pos=pos, artigo=art, nome=nome, j=j, v=v, e=e, d=d, gp=gp, gc=gc, pts=pts, ajuste=aj)


def tabelas(w):
    res = []
    secao = ''
    linhas = w.split('\n')
    i = 0
    while i < len(linhas):
        l = linhas[i]
        if re.match(r"^=+[^=].*=+\s*$", l):
            secao = l.strip('= ').strip()
        if l.startswith('{|'):
            tab, row, cor = [], '', ''
            i += 1
            nivel = 1
            while i < len(linhas) and nivel > 0:
                l2 = linhas[i]
                if l2.startswith('{|'):
                    nivel += 1
                if l2.startswith('|}'):
                    nivel -= 1
                    if nivel == 0:
                        break
                if l2.startswith('|-'):
                    if row:
                        tab.append((row, cor))
                    row = ''
                    cor = l2
                elif l2.startswith('|') and nivel == 1:
                    row += ('||' if row else '') + l2[1:]
                i += 1
            if row:
                tab.append((row, cor))
            out = []
            for r, co in tab:
                x = linha_tabela(celulas(r))
                if x:
                    x['cor'] = co
                    out.append(x)
            if len(out) >= 4:
                res.append((secao, out))
        i += 1
    return res
