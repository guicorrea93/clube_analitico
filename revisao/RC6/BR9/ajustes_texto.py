"""BR9: para cada ajuste de pontos dos 14 estaduais antigos (log docs/coleta/bra-<uf>-1.md), diz se a página da edição
fala em pontos descontados/bônus (regex do coleta/comum/punicoes.py). Saída: ajustes_texto_saida.txt"""
import re, sys, os, glob
sys.path.insert(0, "coleta/comum")
DESCONTO = re.compile(r"(?i)points?\s+deduct|deduct\w*\s+\d+\s+points?|pontos?\s+descontad|descont\w+\s+\d+\s+pontos?|"
                      r"perde[ur]\s+\d+\s+pontos?|lost\s+\d+\s+points?|punid|punish|puniç")
BONUS = re.compile(r"(?i)\bbonus|bonifica|pontos?\s+extras?|extra\s+points?|\(\+\s*bp\)|ponto extra")
out = []
for uf in ["sp", "rj", "mg", "rs", "pr", "sc", "ba", "pe", "ce", "go", "pa", "am", "al", "mt"]:
    slug = f"bra-{uf}-1"
    ano = None
    for l in open(f"docs/coleta/{slug}.md", encoding="utf-8"):
        m = re.match(r"^### (\S+)", l)
        if m:
            ano = m.group(1)
        m = re.match(r"^- (.*?): (.+?) ([+-]\d+) ponto\(s\)(.*)$", l.strip())
        if not m or "sem ajuste" in l:
            continue
        d = int(m.group(3))
        pags = glob.glob(f"data/coleta/{slug}/rsssfbrasil/{uf}{ano[:4]}*.htm")
        txt = ""
        for p in pags:
            b = open(p, "rb").read()
            try: txt += b.decode("utf-8")
            except UnicodeDecodeError: txt += b.decode("latin-1")
        txt = re.sub(r"<[^>]+>", "", txt)
        tem = bool((DESCONTO if d < 0 else BONUS).search(txt)) if txt else None
        tipo = "geral" if "classificação geral" in m.group(1) else ("texto" if "a página fala" in l else "fase")
        out.append(f"{slug}\t{ano}\t{tipo}\t{m.group(2)}\t{d:+d}\tpagina_fala={tem}\t{l.strip()[:160]}")
open("revisao/RC6/BR9/ajustes_texto_saida.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
import collections
c = collections.Counter((o.split("\t")[0], o.split("\t")[2], o.split("\t")[5]) for o in out)
for k, v in sorted(c.items()): print(k, v)
