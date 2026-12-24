"""Revisão BER1 (24/12/2026): classificação do pacote da ber-1 contra as tabelas ("sports table") das páginas de temporada da
Wikipédia en (2010-11 a 2020-21, cache data/cache/revisao/BER1/wiki_en_<aaaa>_<aa>.json): ordem, V/E/D, gols e marca de
rebaixado (status R). Só leitura. Uso (raiz): python -I revisao/BER1/wiki_tabelas.py"""
import csv, json, re, sys, glob, os
sys.stdout.reconfigure(encoding='utf-8')
cl = {}
for r in csv.DictReader(open('data/coleta/ber-1/pacote/classificacao_final.csv', encoding='utf-8')):
    cl.setdefault(r['temporada'], []).append(r)
def norm(n):
    n = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", n).replace('�', "'").replace('’', "'")
    k = n.lower()
    for a, b in [('north village', 'North Village Community Club'), ('phc', 'PHC Zebras'), ('dandy', 'Dandy Town Hornets'),
                 ('cougars', 'Devonshire Cougars'), ('devonshire colts', 'Devonshire Colts'), ("george", "St. George's Colts"),
                 ('southampton', 'Southampton Rangers'), ('boulevard', 'Boulevard Blazers'), ("david", "St. David's"),
                 ('somerset eagles', 'Somerset Eagles'), ('trojans', 'Somerset Trojans'), ('robin', 'Robin Hood FC'),
                 ('wolves', 'Wolves SC'), ('rh', 'Robin Hood FC'), ('flanagan', "Flanagan's Onions"), ('hamilton', 'Hamilton Parish'),
                 ('roads', "X'roads Warriors"), ('ymsc', "Young Men's Social Club"), ('young men', "Young Men's Social Club"),
                 ('paget', 'Paget Lions'), ('baa', 'BAA'), ('wanderers', 'BAA')]:
        if a in k:
            return b
    return '?' + n
tot = [0, 0]
for f in sorted(glob.glob('data/cache/revisao/BER1/wiki_en_20??_??.json')):
    y = os.path.basename(f)[8:15]; t = f"{y[:4]}/{y[5:]}"
    w = json.load(open(f, encoding='utf-8'))['parse']['wikitext']['*']
    wl = w.lower()
    if 'sports table' not in wl:
        print('==', t, 'sem sports table'); continue
    s = w[wl.index('sports table'):]
    s = s[:s.find('}}') + 2] if '}}' in s else s
    ordem = re.findall(r"\|team\d+=(\w+)", s)
    nomes = dict(re.findall(r"\|name_(\w+)=([^|\n]*(?:\|[^|\n=]*\]\])?)", s))
    val = lambda k, c: (re.search(rf"\|{k}_{c}=\s*(-?\d+)", s) or [None, ''])[1]
    st = dict(re.findall(r"\|status_(\w+)=(\w+)", s))
    pac = cl.get(t, [])
    print('==', t, f'wiki {len(ordem)} linhas, pacote {len(pac)}')
    for i, c in enumerate(ordem):
        nome = norm(nomes.get(c, c))
        w_ = [val('win', c), val('draw', c), val('loss', c), val('gf', c), val('ga', c)]
        p = next((r for r in pac if r['clube'] == nome), None)
        tot[0] += 1
        if not p:
            print('   SEM NO PACOTE', i + 1, nome, w_); continue
        pv = [p['vitorias'], p['empates'], p['derrotas'], p['gols_pro'], p['gols_contra']]
        rw = 'R' in st.get(c, ''); rp = p['situacao'] == 'rebaixado'
        if int(p['posicao']) == i + 1 and pv == w_ and rw == rp:
            tot[1] += 1
        else:
            print(f'   DIF {i + 1} {nome}: wiki {w_} R={rw} | pacote {p["posicao"]}º {pv} {p["situacao"]}')
print(f'linhas iguais (posição, V/E/D, gols, rebaixado): {tot[1]} de {tot[0]}')
