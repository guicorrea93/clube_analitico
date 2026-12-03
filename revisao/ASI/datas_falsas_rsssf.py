"""Acha nas páginas da RSSSF (ksa-1, uae-1, irn-1) as linhas de autores que o _data() dos leitores da coleta lê como
data ("[Junior 6, ...]", "[Latif Janami 62]", "[Robert Markosi 52]"): viram a data dos jogos seguintes e os autores se perdem."""
import re, sys, glob, html
sys.stdout.reconfigure(encoding="utf-8")
MESES = "jan feb mar apr may jun jul aug sep oct nov dec".split()
NOMES_MES = set(MESES) | {"january","february","march","april","june","july","august","sept","september","october","november","december"}
VELHO = re.compile(r"\[(?:[A-Za-z]+,?\s+)?(([A-Za-z]{3})[a-z]*)\.?\s+(\d{1,2})\b[^\]]*\]")
for slug in sys.argv[1:]:
    n = 0
    for f in sorted(glob.glob(f"data/coleta/{slug}/rsssf/*.html")):
        raw = open(f, "rb").read()
        t = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("latin-1")
        t = html.unescape(re.sub(r"<[^>]+>", "", t))
        for k, linha in enumerate(t.splitlines()):
            m = VELHO.search(linha)
            if m and m.group(2).lower() in MESES and m.group(1).lower() not in NOMES_MES:
                n += 1
                print(slug, re.split(r"[\/]", f)[-1], k + 1, "| lido como", m.group(2), m.group(3), "|", linha.strip()[:90])
    print(f"== {slug}: {n} linhas de autores lidas como data")
