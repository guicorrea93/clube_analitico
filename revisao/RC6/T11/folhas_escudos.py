"""RC6/T11: RC5-335. Folhas de contato dos escudos novos (SAIDA/esc/*.webp) com competição, clube, cidade e o nome do arquivo
do ogol (SAIDA/escudos_ogol.tsv), 40 por folha; primeiro tha-1, aus-1, uzb-1, mas-1, depois as outras. Só leitura.
Uso: python -I -X utf8 revisao/RC6/T11/folhas_escudos.py SAIDA -> SAIDA/folhas/folha_NN.png"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
S = sys.argv[1]; os.makedirs(os.path.join(S, "folhas"), exist_ok=True)
L = [l.rstrip("\n").split("\t") for l in open(os.path.join(S, "escudos_ogol.tsv"), encoding="utf-8")]
ordem = {"tha-1": 0, "aus-1": 1, "uzb-1": 2, "mas-1": 3}
L.sort(key=lambda x: (ordem.get(x[1], 9), x[1], x[2]))
f1 = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 12); f2 = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 10)
W, H, C, R = 190, 175, 8, 5
for k in range(0, len(L), C * R):
    im = Image.new("RGB", (W * C, H * R), "white"); d = ImageDraw.Draw(im)
    for i, x in enumerate(L[k:k + C * R]):
        cx, cy = (i % C) * W, (i // C) * H
        try:
            e = Image.open(os.path.join(S, "esc", x[7].split("/")[-1])).convert("RGBA"); e.thumbnail((115, 115))
            bg = Image.new("RGBA", e.size, (255, 255, 255, 255)); bg.alpha_composite(e)
            im.paste(bg.convert("RGB"), (cx + (W - e.size[0]) // 2, cy + 4))
        except Exception as ex: d.text((cx + 5, cy + 40), "ERRO " + str(ex)[:30], fill="red", font=f2)
        d.text((cx + 3, cy + 122), f"{k + i + 1}. {x[1]}", fill="black", font=f2)
        d.text((cx + 3, cy + 134), x[2][:30], fill="black", font=f1)
        d.text((cx + 3, cy + 149), ("ogol: " + x[5])[:34], fill="blue", font=f2)
        d.text((cx + 3, cy + 160), x[3][:34], fill="gray", font=f2)
        d.rectangle([cx, cy, cx + W - 1, cy + H - 1], outline="#ccc")
    im.save(os.path.join(S, "folhas", f"folha_{k // (C * R) + 1:02d}.png"))
print(len(L), (len(L) + C * R - 1) // (C * R))
