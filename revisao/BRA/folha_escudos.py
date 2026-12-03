"""Folha de contato dos escudos do painel para os clubes de uma competição (ordem: mais temporadas primeiro).
Uso: python -I revisao/BRA/folha_escudos.py <clubes_<slug>.tsv> <escudos_map.json> <saida.png>"""
import json, sys
from PIL import Image, ImageDraw, ImageFont
tsv, mapa, saida = sys.argv[1:4]
E = json.load(open(mapa, encoding="utf-8"))
linhas = [l.split("\t") for l in open(tsv, encoding="utf-8").read().splitlines()]
COL, W, H = 10, 150, 120
rows = (len(linhas) + COL - 1) // COL
img = Image.new("RGB", (COL * W, rows * H), "white")
d = ImageDraw.Draw(img)
try:
    f = ImageFont.truetype("arial.ttf", 12)
except OSError:
    f = ImageFont.load_default()
sem = []
for i, l in enumerate(linhas):
    nome = l[1]
    x, y = (i % COL) * W, (i // COL) * H
    arq = E.get(nome)
    if arq:
        try:
            e = Image.open("painel/" + arq).convert("RGBA")
            e.thumbnail((80, 80))
            img.paste(e, (x + (W - e.width) // 2, y + 5), e)
        except Exception as ex:  # noqa: BLE001
            d.text((x + 5, y + 30), "ERRO " + str(ex)[:20], fill="red", font=f)
    else:
        sem.append(nome)
        d.rectangle([x + 35, y + 5, x + 115, y + 85], outline="red")
    d.text((x + 3, y + 90), f"{nome[:22]}", fill="black", font=f)
    d.text((x + 3, y + 104), f"{(l[2] or '')[:16]} {l[4]}t", fill="gray", font=f)
img.save(saida)
print(saida, len(linhas), "sem escudo:", len(sem), sem)
