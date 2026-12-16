"""Revisão VEN2: rebaixados da 2ª para a 3ª divisão pelas páginas da Wikipédia em espanhol (cache da coleta):
(a) a ficha ("Descendidos =") da própria temporada; (b) as tabelas "Descendidos a la Tercera División / Segunda División B"
da página da temporada SEGUINTE (quem caiu na anterior). Uso: python -I revisao/VEN2/descensos_wiki.py"""
import re, sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
W = pathlib.Path("data/coleta/ven-2/wikipedia")
lk = lambda s: [m.split("|")[-1].strip() for m in re.findall(r"\[\[([^\]]+)\]\]", s) if not m.startswith(("Archivo", "File"))]
for f in sorted(W.glob("es_20*.txt")):
    t = f.read_text(encoding="utf-8")
    m = re.search(r"\|\s*[Dd]escendidos\s*=([^\n]*)", t)
    ficha = lk(m.group(1)) if m else None
    tabs = []
    for h in re.finditer(r"Red Arrow Down[^\n]*\n", t):
        cab = h.group(0)
        if not re.search(r"Tercera|Segunda División B|\|Tercera", cab): continue
        corpo = t[h.end(): t.find("|}", h.end())]
        tabs.append(lk(corpo))
    print(f.name[3:-4], "| ficha (caíram nesta):", ficha, "| tabelas (caíram na anterior):", tabs)
