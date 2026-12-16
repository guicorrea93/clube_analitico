"""Revisão ATG1 (16/12/2026): folha de contato dos escudos já baixados (data/escudos/<nome sem acento>.png) dos clubes da atg-1.
Só leitura; grava a imagem no caminho dado. Uso (raiz): python -I revisao/ATG1/folha_escudos.py <saida.png>"""
import csv, os, re, sys, unicodedata
from PIL import Image, ImageDraw
sys.stdout.reconfigure(encoding='utf-8')
def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
cl = [r['clube'] for r in csv.DictReader(open('data/coleta/atg-1/pacote/clubes.csv', encoding='utf-8'))]
tem = [(c, f'data/escudos/{slug(c)}.png') for c in cl if os.path.exists(f'data/escudos/{slug(c)}.png')]
print('com escudo:', len(tem), 'de', len(cl)); print('sem:', [c for c in cl if not os.path.exists(f'data/escudos/{slug(c)}.png')])
W, H, N = 170, 150, 6
img = Image.new('RGB', (W * N, H * ((len(tem) + N - 1) // N)), 'white'); d = ImageDraw.Draw(img)
for i, (c, f) in enumerate(tem):
    x, y = (i % N) * W, (i // N) * H
    try:
        e = Image.open(f).convert('RGBA'); e.thumbnail((100, 100)); img.paste(e, (x + 35, y + 5), e)
    except Exception as ex:
        d.text((x + 5, y + 40), str(ex)[:30], fill='red')
    d.text((x + 5, y + 115), c[:28], fill='black')
img.save(sys.argv[1])
