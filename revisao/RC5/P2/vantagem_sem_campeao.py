"""Edições em que o cartão 'Vantagem do campeão' (index.html: if (e.cor)) aparece com quem não é o campeão:
edição sem campeão (sc) ou campeão oficial fora do 1º da tabela (of), ou título dividido (co)."""
import glob
from comum import *
for f in sorted(glob.glob(os.path.join(RAIZ, 'painel', 'dados', '*.js'))):
    slug = os.path.basename(f)[:-3]
    d = dados(slug)
    for i, e in enumerate(d['EDS']):
        if not e.get('cor') or not e.get('tab'):
            continue
        camp = d['ED'][i].get('campeao')
        t0 = e['tab'][0][0]
        if e.get('sc') or (camp and camp != t0):
            print(f"{slug}\t{e['id']}\tsc={e.get('sc')}\tcampeao={camp}\t1º tabela={t0}")
