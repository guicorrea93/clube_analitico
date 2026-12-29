"""RC6/T11: junta, lado a lado e ampliados (300 px), os escudos de SAIDA/esc pedidos na linha de comando, com o nome do
arquivo. Só leitura. Uso: python -I -X utf8 revisao/RC6/T11/par_escudos.py SAIDA saida.png arq1.webp arq2.webp ..."""
import sys, os
from PIL import Image, ImageDraw, ImageFont
S, out, arqs = sys.argv[1], sys.argv[2], sys.argv[3:]
f = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 14)
im = Image.new("RGB", (320 * len(arqs), 340), "white"); d = ImageDraw.Draw(im)
for i, a in enumerate(arqs):
    e = Image.open(os.path.join(S, "esc", a)).convert("RGBA"); e = e.resize((300, int(300 * e.size[1] / e.size[0])) if e.size[0] >= e.size[1] else (int(300 * e.size[0] / e.size[1]), 300))
    bg = Image.new("RGBA", e.size, (255, 255, 255, 255)); bg.alpha_composite(e); im.paste(bg.convert("RGB"), (i * 320 + 10, 5))
    d.text((i * 320 + 10, 315), a, fill="black", font=f)
im.save(os.path.join(S, out))
