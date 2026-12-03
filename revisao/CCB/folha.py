"""CL4: folhas de contato de escudos do painel. Uso: python -I folha.py <saida_prefixo> <lista.json: [[rotulo, nome_no_painel], ...]>"""
import sys, json, re, os
from PIL import Image, ImageDraw, ImageFont
t = open("painel/index.html", encoding="utf-8").read()
ESC = json.loads(re.search(r"const ESCUDOS = (\{.*?\});", t).group(1))
itens = json.load(open(sys.argv[2], encoding="utf-8"))
try:
    fonte = ImageFont.truetype("arial.ttf", 13)
except Exception:
    fonte = ImageFont.load_default()
W, H, COLS, POR = 160, 150, 10, 60
for p in range(0, len(itens), POR):
    bloco = itens[p:p + POR]
    rows = (len(bloco) + COLS - 1) // COLS
    img = Image.new("RGB", (W * COLS, H * rows), "white"); d = ImageDraw.Draw(img)
    for k, (rot, nome) in enumerate(bloco):
        x, y = (k % COLS) * W, (k // COLS) * H
        f = ESC.get(nome)
        if f and os.path.exists("painel/" + f):
            e = Image.open("painel/" + f).convert("RGBA"); e.thumbnail((100, 100)); img.paste(e, (x + 30, y + 4), e)
        else:
            d.rectangle((x + 30, y + 4, x + 130, y + 104), outline="red"); d.text((x + 45, y + 45), "SEM", fill="red", font=fonte)
        d.text((x + 4, y + 108), f"{p+k+1}. {nome}"[:24], fill="black", font=fonte)
        d.text((x + 4, y + 124), rot[:24], fill="gray", font=fonte)
    img.save(f"{sys.argv[1]}_{p // POR + 1}.png")
print("ok", len(itens))
