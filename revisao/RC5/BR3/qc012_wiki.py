"""RC5 BR3 (QC-012): procura os 17 jogos 'fraco' de revisao/QC/saida_placar_4fontes.txt no wikitext da Wikipédia pt de cada
edição da Série C (cache em data/cache/revisao/RC5/BR3/pt_serie_c_<ano>.json). Mostra as linhas do wikitext que citam os
dois clubes, para leitura à mão. Rodar com python -I. Só leitura."""
import json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
CACHE = 'data/cache/revisao/RC5/BR3'
JOGOS = [  # ano, clube A, clube B (palavras para procurar)
    (1994, 'América', 'Vitória'), (1995, 'Sorocaba', 'Joinville'), (1995, 'Itumbiara', 'Planaltina'),
    (1997, 'Tocantinópolis', 'Palmas'), (1998, 'Icasa', 'Limoeiro'), (1998, 'Rio Branco', 'Villa Nova'),
    (1998, 'América', 'Anapolina'), (2003, 'Rio Negro', 'CFA'), (2003, 'Taveirópolis', 'CENE'),
    (2003, 'Uberlândia', 'Francana'), (2003, 'Rio Branco', 'Roraima'), (2004, 'Porto', 'Coruripe'),
    (2005, 'Operário', 'Cianorte'), (2007, 'Atlético', 'Central'), (2007, 'Rio Branco', 'Sampaio'),
]
for ano, a, b in JOGOS:
    t = json.load(open(f'{CACHE}/pt_serie_c_{ano}.json', encoding='utf-8'))['parse']['wikitext']['*']
    linhas = t.split('\n')
    achou = []
    for i, ln in enumerate(linhas):
        bloco = ' '.join(linhas[i:i + 4])
        if a.lower() in bloco.lower() and b.lower() in bloco.lower() and re.search(r'\d\s*[x×–-]\s*\d|score|placar|\|\s*\d', bloco):
            if a.lower() in ln.lower() or b.lower() in ln.lower():
                achou.append(re.sub(r'\s+', ' ', bloco)[:260])
    print(f'== {ano} {a} x {b}: {len(achou)} trechos')
    for x in achou[:4]:
        print('   ', x)
