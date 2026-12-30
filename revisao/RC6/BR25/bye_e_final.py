"""BR25: páginas da RSSSF (todas as 27 coletas) que falam de clube isento ("bye") E publicam a classificação final:
para ver como a página ordena o isento contra quem jogou a fase preliminar. Saída na tela."""
import re, html, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")
raiz = pathlib.Path(r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\coleta")
rx_final = re.compile(r"(?i)final\s+(standings|table|placings|classification)|classifica\S*\s+(final|geral)|overall\s+(standings|classification)")
for p in sorted(raiz.glob("bra-*-1/rsssfbrasil/*.htm*")):
    b = p.read_bytes()
    try: t = b.decode("utf-8")
    except UnicodeDecodeError: t = b.decode("cp1252", "replace")
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    if re.search(r"(?i)\bbyes?\b|isentos?\b", t) and rx_final.search(t):
        m = rx_final.search(t)
        print(p.name, "|", re.search(r"(?i).{0,60}\bbyes?\b.{0,80}", t).group(0).replace("\n", " ")[:140])
