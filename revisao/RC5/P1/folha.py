import sys, os
from PIL import Image, ImageDraw
RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
saida = sys.argv[1]; arqs = sys.argv[2:]
W = 160; im = Image.new("RGB", (W * len(arqs), W + 20), "white"); d = ImageDraw.Draw(im)
for i, a in enumerate(arqs):
    p = os.path.join(RAIZ, "painel", "escudos", a)
    try:
        x = Image.open(p).convert("RGBA"); x.thumbnail((W - 10, W - 10)); im.paste(x, (i * W + 5, 5), x)
    except Exception as e: d.text((i * W + 5, 50), str(e)[:20], fill="red")
    d.text((i * W + 5, W + 3), a[:24], fill="black")
im.save(saida)
