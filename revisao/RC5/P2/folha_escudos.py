"""Folha de contato dos escudos novos ou trocados citados nos achados do P2 (saída no SCRATCH)."""
import sys
from comum import *
from PIL import Image, ImageDraw, ImageFont

SAIDA = sys.argv[1]
NOMES = ['River Plate de Montevideo', 'River Plate FC', 'Gimnasia de Jujuy', 'Belgrano Athletic', 'Lomas Athletic', 'Sportivo Dock Sud',
         'Presidente Hayes', '12 de Octubre', 'Olimpia', 'Everest', 'Atlético Chalaco', 'Unión Huaral', 'Defensor Lima', 'Centro Iqueño',
         'Lima Cricket', 'Chaco Petrolero', 'Unión SC', 'Unión Atlético Maracaibo', 'Atlético San Cristóbal', 'Eskişehirspor', 'Ankaraspor',
         'AO Kerkyra', 'PAE Kerkyra', 'Pierikos', 'Fostiras', 'Pezoporikos Larnaca', 'Çetinkaya', 'Sandefjord BK', 'Sandefjord', 'KB',
         'Étoile-Sporting', 'Nicholson Viena', 'FC Wien', 'Slovan Bratislava', 'Hispano', 'US Marocaine', 'RS Settat', 'Stade Marocain',
         'EJS Casablanca', 'Olympique de Casablanca', 'US Fès', 'Racing Club de Tunis', 'US Tunisienne', 'Sfax Railways Sports', 'Hamra Annaba',
         'Manning Rangers', 'Durban City', 'Highlands Park', 'Oryx Douala', 'Eleven Wise', 'BCC Lions', 'Stationery Stores', 'Mighty Jets',
         'New York Cosmos', 'Tampa Bay Rowdies', 'Chicago Sting', 'Tampa Bay Mutiny', 'Miami Fusion', 'Real Club España', 'Marte',
         'Zacatepec', 'Toros Neza', 'Reforma AC', 'Central United', 'North Shore United', 'Waitakere City', 'Manurewa', 'AS Arue',
         'Moaula United', 'Kula', 'Kula FC (Ilhas Salomão)', 'Uripiv', 'Torba United', 'Spirit 08', 'Santos de Guápiles', 'Orión',
         'Tipografía Nacional', 'Juventud Retalteca', 'Jalapa', 'Once Municipal', 'Vista Hermosa', 'Brujas de Escazú', 'Ramonense']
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
