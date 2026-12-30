"""BR27: para cada 3º que mudou contra o site e cuja ordem vem da tabela da página (fonte RSSSF ... publicada), as linhas
3 e 4 de cada tabela "final" da página (cabeçalhos Final standings / Overall / Classificação final / Final division
standings / Classificação geral), para comparar com o 3º do pacote. Lê regressao.txt. Saída: terceiro_pagina.txt."""
import re, html, subprocess, csv, io
REV = "8e11eb4a8"
CAB = re.compile(r"final\s+stand|overall|classifica[cç][aã]o\s+(final|geral)|final\s+division|geral\s*$|final\s+classif|standings\s*:?\s*$", re.I)
def pagina(uf, ano):
    nomes = subprocess.run(["git", "ls-tree", "--name-only", f"{REV}:data/coleta/bra-{uf}-1/rsssfbrasil/"], capture_output=True,
                           text=True).stdout.split()
    arq = sorted(n for n in nomes if n.startswith(f"{uf}{ano}"))
    if not arq: return []
    b = subprocess.run(["git", "show", f"{REV}:data/coleta/bra-{uf}-1/rsssfbrasil/{arq[0]}"], capture_output=True).stdout
    try: t = b.decode("utf-8")
    except UnicodeDecodeError: t = b.decode("cp1252")
    t = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"(?is)<(script|style).*?</\1>", "", t))).replace("\r", "")
    return t.split("\n")
out = open("revisao/RC6/BR27/terceiro_pagina.txt", "w", encoding="utf-8")
for linha in open("revisao/RC6/BR27/regressao.txt", encoding="utf-8"):
    m = re.match(r"\[SITE \w+\] bra-(\w\w)-1 (\d{4}) 3º: (.+?) -> (.+?) \| fonte: RSSSF", linha)
    if not m: continue
    uf, ano, velho, novo = m.groups()
    ls = pagina(uf, ano)
    out.write(f"== {uf.upper()} {ano}: site {velho} -> pacote {novo}\n")
    for i, l in enumerate(ls):
        if CAB.search(l):
            achou = [x.strip() for x in ls[i + 1:i + 30] if re.match(r"\s*0?[34]\s*[\.\-°º)]", x)]
            if achou: out.write(f"   [{i}] {l.strip()[:60]} -> " + " | ".join(a[:45] for a in achou[:2]) + "\n")
out.close()
