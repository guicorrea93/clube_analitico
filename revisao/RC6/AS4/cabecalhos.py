"""RC6/AS4: cabeçalhos de rodada com vários dias nas páginas da RSSSF (aus-1 e uzb-1), para conferir a D-228.

Lista cada cabeçalho "Round N [..]" (ou de fase) com mais de um dia, inclusive os que atravessam o mês
("[Sep 30, Oct 1]", "[Dec 30-Jan 1]"). Uso: python -I revisao/RC6/AS4/cabecalhos.py
"""
import glob, html, re, sys

sys.stdout.reconfigure(encoding="utf-8")
MES = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)"
out = []
for slug in ("aus-1", "uzb-1"):
    for f in sorted(glob.glob(f"data/coleta/{slug}/rsssf/*.html")):
        nome = f.replace("\\", "/").split("/")[-1]
        if nome in ("aushist.html", "auschamp.html", "oezchamp.html", "oezfound.html", "oez-names.html"):
            continue
        s = open(f, encoding="latin-1").read()
        s = html.unescape(re.sub(r"<[^>]+>", "", s))
        for m in re.finditer(r"(?m)^([^\n\[]{0,60})\[([^\]]+)\]\s*$", s):
            x = m.group(2)
            if not re.match(MES, x.strip()) and not re.match(r"\d{1,2} " + MES, x.strip()):
                continue
            if re.search(r"att|pen|aet|asdet|awd", x):
                continue
            varios = re.search(r"\d+\s*(?:-|,|&)\s*\d+", x) or len(re.findall(MES, x)) > 1
            if varios:
                out.append(f"{slug} {nome} | {m.group(1).strip()} [{x}]")
open("revisao/RC6/AS4/cabecalhos.txt", "w", encoding="utf-8").write("\n".join(out))
print("\n".join(out))
