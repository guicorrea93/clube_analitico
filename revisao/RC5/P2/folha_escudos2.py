"""Folha de contato dos escudos novos ou trocados ganhos na recarga de 10/12 (2ª folha) (saída no SCRATCH)."""
import sys
from comum import *
from PIL import Image, ImageDraw, ImageFont

SAIDA = sys.argv[1]
NOMES = ['Estudiantil Porteño', 'Porteño', 'Sportivo Barracas', 'Jorge Chávez N°1', 'Sport Juan Bielovucic', 'Atromitos Yeroskipou', 'Enosis Neon Trust', 'Haderslev FK', 'Necaxa de Tegucigalpa', 'Real Juventud', 'Social Sol', 'Puma Generaleña', 'Carchá', 'Juventud Escuintleca', 'USAC', 'CD Hércules', 'Nejapa FC', 'CA Marocain', 'Germania FV', 'Indios', 'Atlanta Chiefs', 'Bethlehem Steel', 'Dallas Tornado', 'Kansas City Spurs', 'Los Angeles Aztecs', 'Los Angeles Wolves', 'Oakland Clippers', 'Philadelphia Atoms', 'Rochester Lancers', 'Tulsa Roughnecks', 'Vancouver Whitecaps (NASL)', 'Santos Luganville', 'ASA de Luanda', 'Dukla Praga', 'Bay United', 'Bloemfontein Celtic', 'Omonia Nicosia', 'Fram Larvik', 'Freidig']
E = escudos()
W, H, C = 150, 150, 10
linhas = (len(NOMES) + C - 1) // C
img = Image.new('RGB', (W * C, H * linhas), 'white')
dr = ImageDraw.Draw(img)
for i, n in enumerate(NOMES):
    x, y = (i % C) * W, (i // C) * H
    a = E.get(n)
    if a:
        try:
            im = Image.open(os.path.join(RAIZ, 'painel', a)).convert('RGBA')
            im.thumbnail((110, 110))
            bg = Image.new('RGBA', im.size, 'white')
            bg.alpha_composite(im)
            img.paste(bg.convert('RGB'), (x + 20, y + 5))
        except Exception as ex:
            dr.text((x + 5, y + 50), 'ERRO ' + str(ex)[:20], fill='red')
    else:
        dr.text((x + 5, y + 50), 'SEM ESCUDO', fill='red')
    dr.text((x + 3, y + 122), n[:24], fill='black')
img.save(SAIDA)
print('ok', SAIDA, img.size)
