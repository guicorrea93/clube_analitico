"""Extrai as linhas (células com texto limpo) de uma tabela wiki a partir de um marcador. Uso: python -I revisao/CCB/wtabela.py arquivo.json marcador [n_tabela]"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
def limpa(s):
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{bandera[^}]*\}\}|\{\{flag[^}]*\}\}|\{\{flagicon[^}]*\}\}", "", s, flags=re.I)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\{\{[^{}]*\}\}", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("'''", "").replace("''", "")
    s = re.sub(r"^\s*(style|class|align|bgcolor|colspan|rowspan|width)=[^|]*\|", "", s.strip())
    return re.sub(r"\s+", " ", s).strip()
def tabelas(texto):
    out = []; i = 0
    while True:
        a = texto.find("{|", i)
        if a < 0: break
        # acha o fim balanceado
        n = 0; j = a
        while j < len(texto):
            if texto.startswith("{|", j): n += 1; j += 2; continue
            if texto.startswith("|}", j):
                n -= 1; j += 2
                if n == 0: break
                continue
            j += 1
        out.append((a, texto[a:j])); i = j
    return out
def linhas(tab):
    rows = []
    for bloco in re.split(r"\n\|-[^\n]*", tab)[1:]:
        cels = []
        for ln in bloco.split("\n"):
            ln = ln.strip()
            if not ln or ln.startswith("|}"): continue
            if ln[0] in "|!":
                for p in re.split(r"\|\||!!", ln[1:]):
                    cels.append(limpa(p))
            elif cels:
                cels[-1] += " " + limpa(ln)
        rows.append(cels)
    return rows
if __name__ == "__main__":
    t = json.load(open(sys.argv[1], encoding="utf-8"))["parse"]["wikitext"]["*"]
    a = t.find(sys.argv[2]); k = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    tabs = [x for x in tabelas(t) if x[0] > a]
    for r in linhas(tabs[k][1]): print(" | ".join(r))
