"""Leitor simples de tabelas wiki: devolve linhas como listas de células (texto limpo)."""
import re


def limpar(c):
    c = re.sub(r'<ref[^>]*/>', '', c)
    c = re.sub(r'<ref[^>]*>.*?</ref>', '', c, flags=re.S)
    c = re.sub(r'\{\{efn[^{}]*\}\}', '', c)
    c = re.sub(r'\{\{(?:Bayraksimge|flagicon|fb|fbicon|Flagicon)\|[^{}]*\}\}', '', c)
    c = re.sub(r'\{\{(?:nowrap|küçük|small|sort)\|(?:[^{}|]*\|)?([^{}]*)\}\}', r'\1', c)
    c = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', c)
    c = re.sub(r'\{\{[^{}]*\}\}', '', c)
    c = re.sub(r"'''?", '', c)
    c = re.sub(r'<br\s*/?>', ' / ', c)
    c = re.sub(r'<[^>]+>', '', c)
    # tira atributos "style=... |"
    if '|' in c:
        partes = c.split('|')
        c = partes[-1]
    return re.sub(r'\s+', ' ', c).strip()


def tabelas(w):
    out = []
    for m in re.finditer(r'\{\|(.*?)\n\|\}', w, flags=re.S):
        corpo = m.group(1)
        linhas = []
        for bloco in re.split(r'\n\|-[^\n]*', corpo):
            cels = []
            for ln in bloco.split('\n'):
                ln = ln.rstrip()
                if not ln or ln.startswith('{|') or ln.startswith('|+'):
                    continue
                if ln.startswith('!') or ln.startswith('|'):
                    sep = '!!' if ln.startswith('!') else '||'
                    for c in ln[1:].split(sep):
                        cels.append(limpar(c))
                elif cels:
                    cels[-1] += ' ' + limpar(ln)
            if cels:
                linhas.append(cels)
        out.append((m.start(), linhas))
    return out
