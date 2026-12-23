"""Baixa um lote de páginas da Wikipédia (wikitext) para a revisão. Uso: python -I revisao/PERTI/lote.py <arquivo_lista>
Cada linha: PREFIXO|lang|Título"""
import sys, time
sys.path.insert(0, "revisao/PERTI")
from baixar import baixar
for l in open(sys.argv[1], encoding="utf-8"):
    l = l.strip()
    if not l or l.startswith("#"): continue
    p, lang, t = l.split("|", 2)
    r = baixar(p, f"wiki:{lang}:{t}")
    print(p, lang, t, "->", r, flush=True)
    time.sleep(2)
