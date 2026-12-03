"""Leitura simples de wikitext: linhas de tabelas com o texto visível das células."""
import re


def limpar(c):
    c = re.sub(r"<ref[^>]*/>", "", c)
    c = re.sub(r"<ref.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"<!--.*?-->", "", c, flags=re.S)
    c = re.sub(r"\{\{(?:nowrap|Nowrap|nobr)\|(.*?)\}\}", r"\1", c)
    c = re.sub(r"\{\{(?:Calcio|Fodbold|Fotball) ([^{}|]*)(?:\|[^{}]*)?\}\}", r"\1", c)
    # {{fb|NOR}} etc
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:File|Fil|Datei|Bild|Image):[^\]]*\]\]", "", c)
    c = re.sub(r"\[\[([^\]|]*)\|([^\]]*)\]\]", r"\2", c)
    c = re.sub(r"\[\[([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"'''?", "", c)
    c = re.sub(r"<[^>]+>", " ", c)
    c = c.replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", c).strip()


def links(c):
    return [m.group(1) for m in re.finditer(r"\[\[([^\]|#]*)", c)]


def celulas_linha(bloco):
    """recebe o texto de uma linha (entre |-), devolve lista de (bruto, limpo)."""
    out = []
    for ln in bloco.split("\n"):
        ln = ln.strip()
        if not ln or ln.startswith("|-") or ln.startswith("{|") or ln.startswith("|}") or ln.startswith("|+"):
            continue
        if ln[0] in "|!":
            partes = re.split(r"\|\||!!", ln[1:])
            for p in partes:
                # tira atributos "style=...|"
                if "|" in p and not p.strip().startswith("[[") and re.match(r'^\s*[a-z-]+\s*=\s*"?[^|\[]*\|', p) :
                    p = p.split("|", 1)[1]
                elif re.match(r'^\s*(style|align|bgcolor|rowspan|colspan|class|width)[^|\[]*\|(?!\|)', p):
                    p = p.split("|", 1)[1]
                out.append((p, limpar(p)))
        elif out:
            b, l = out[-1]
            out[-1] = (b + "\n" + ln, limpar(b + "\n" + ln))
    return out


def tabelas(w):
    """lista de tabelas; cada tabela é uma lista de linhas; cada linha é lista de (bruto, limpo)."""
    res = []
    for m in re.finditer(r"\{\|(.*?)\n\|\}", w, flags=re.S):
        corpo = m.group(1)
        linhas = re.split(r"\n\|-[^\n]*", "\n" + corpo.split("\n", 1)[1] if "\n" in corpo else "")
        res.append([celulas_linha(l) for l in linhas if l.strip()])
    return res
