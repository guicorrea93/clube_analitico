"""Lê a matriz de resultados de um artigo da Wikipédia (módulo 'match_A_B=' ou tabela 'wikitable').
Devolve lista de (mandante_alvo, visitante_alvo, gm, gv) com o alvo do link de cada clube."""
import re


def _alvo(s):
    m = re.search(r'\[\[([^\]|]+)', s)
    return m.group(1).strip() if m else re.sub(r"[^\w .'-]", '', s).strip()


def _placar(c):
    c = re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>', '', c)
    c = re.sub(r'\{\{[^{}]*\}\}', '', c)
    c = re.sub(r"'''?|\[\[[^\]|]*\||\]\]|\[\[", '', c)
    m = re.search(r'(\d+)\s*[-–:]\s*(\d+)', c)
    return (int(m.group(1)), int(m.group(2))) if m else None


def modulo(w):
    """{{#invoke:...|match_A_B=1-0 ...}} com team/name."""
    nomes = {}
    for m in re.finditer(r'\|\s*name_([^\s=|]+)\s*=\s*([^\n|]*(?:\[\[[^\]]*\]\])?[^\n|]*)', w):
        nomes[m.group(1)] = _alvo(m.group(2))
    out = []
    for m in re.finditer(r'\|\s*match_([^\s=_|]+)_([^\s=_|]+)\s*=\s*([^|\n]*)', w):
        a, b, v = m.group(1), m.group(2), m.group(3)
        p = _placar(v)
        if p and a in nomes and b in nomes:
            out.append((nomes[a], nomes[b], p[0], p[1]))
    return out


def tabela(w, marca=None):
    """matriz em wikitable: cabeçalho com os clubes; cada linha começa pelo clube."""
    out = []
    ini = w.find(marca) if marca else 0
    for m in re.finditer(r'\{\|(.*?)\n\|\}', w[ini:], flags=re.S):
        corpo = m.group(1)
        blocos = re.split(r'\n\|-[^\n]*', corpo)
        cab = []
        linhas = []
        for b in blocos:
            b = b.strip('\n')
            if not b:
                continue
            if b.lstrip().startswith('!') and not cab:
                cels = []
                for ln in b.split('\n'):
                    if ln.startswith('!'):
                        cels += ln[1:].split('!!')
                cab = [_alvo(c) for c in cels if '[[' in c]
                continue
            cels = []
            for ln in b.split('\n'):
                if ln.startswith('|') or ln.startswith('!'):
                    cels += re.split(r'\|\||!!', ln[1:])
                elif cels:
                    cels[-1] += ln
            if cels:
                linhas.append(cels)
        if len(cab) < 4:
            continue
        linhas = [c for c in linhas if c and '[[' in c[0]]
        for i, cels in enumerate(linhas):
            casa = cab[i] if len(linhas) == len(cab) else _alvo(cels[0])
            resto = cels[1:]
            # célula de atributo + valor ("bgcolor=..| 2-1") vira uma só
            vals = []
            for c in resto:
                vals.append(c)
            if len(vals) != len(cab):
                # tenta juntar "align=..|" separado
                continue
            for j, c in enumerate(vals):
                p = _placar(c.split('|')[-1])
                if p:
                    out.append((casa, cab[j], p[0], p[1]))
        if out:
            return out, cab
    return out, []
