"""BR7: linhas de tabela da Bola n@ Área (cache das revisões) para os clubes com ajuste sem nota na página."""
import glob, re, sys
sys.stdout.reconfigure(encoding="utf-8")
CASOS = [("BRDF1", "df", "2002", "Candango"), ("BRDF1", "df", "2004", "Sobradinho"), ("BRDF1", "df", "2007", "Luzi"),
         ("BRMS1", "ms", "2002", "Ponta Por"), ("BRMS1", "ms", "2002", "Moreninhas"), ("BRMS1", "ms", "2008", "Misto"),
         ("BRMS1", "ms", "2021", "Costa Rica"), ("BRRR1", "rr", "2009", "Atl"), ("BRRO1", "ro", "2008", "Uni"),
         ("BRRO1", "ro", "2018", "Guajar")]
for pre, uf, ano, clube in CASOS:
    fs = glob.glob(f"data/cache/revisao/{pre}/www.bolanaarea.com_estaduais_{uf}_{ano}.htm_*.html")
    if not fs:
        print(pre, ano, clube, "sem Bola no cache"); continue
    t = open(fs[0], "rb").read().decode("utf-8", "replace")
    t = re.sub(r"<[^>]+>", " ", t).replace("&nbsp;", " ")
    t = re.sub(r"\s+", " ", t)
    linhas = re.findall(r"\d+\S?\s+(" + re.escape(clube) + r"[^\d]{0,25}?)\s+(-?\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)", t)
    print(pre, ano, clube, "| Bola (P J V E D GP GC):", [" ".join(x) for x in linhas])
    for m in re.finditer(r"(?i)(perd\w+|punid\w*|puni\w+|bonifica\w+|b[oô]nus)", t):
        print("   nota:", t[max(0, m.start()-120):m.start()+120])
