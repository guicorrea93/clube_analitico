"""Linhas de data da RSSSF que o leitor comum da África recusa ("[May 14, replay]", "[Feb 16?]", "[Aug 9, Rand Stadium]",
"[Sep 17]   nota..."): o jogo seguinte herda a data de cima. Compara com a data gravada no pacote. Só leitura.
Uso: python -I revisao/AFB/datas_rejeitadas.py"""
import re, sys, glob, csv, collections
from pathlib import Path
sys.path.insert(0, str(Path('coleta/comum-africa').resolve()))
sys.stdout.reconfigure(encoding='utf-8')
import rsssf_africa as R
MES = r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?'
tot = collections.Counter(); errados = collections.Counter()
for slug in ['rsa-1', 'nga-1', 'gha-1', 'cmr-1']:
    jogos = collections.defaultdict(dict)
    for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
        for fid in j['fonte_id'].split():
            if fid.startswith('rsssf:'):
                _, pag, ln = fid.split(':'); jogos[pag][int(ln)] = j
    for f in sorted(glob.glob(f'data/coleta/{slug}/rsssf/*.html')):
        pag = Path(f).stem
        if 'champ' in pag: continue
        L = R.texto(Path(f))
        for i, l in enumerate(L, 1):
            s = l.strip()
            if not re.match(rf'^\[{MES} \d{{1,2}}\b|^\[\d{{1,2}} {MES}', s) or R._linha_de_data(l) or R._jogo(l):
                continue
            md = R.achar_data(s)
            if not md: continue
            seguintes = [jogos[pag][k] for k in range(i, i + 7) if k in jogos[pag]]
            if not seguintes: continue
            tot[slug] += 1
            mes, dia = md[0], md[1]
            prim = seguintes[0]
            ok = prim['data'] and int(prim['data'][5:7]) == mes and int(prim['data'][8:10]) == dia
            if not ok:
                errados[slug] += 1
                print(f"{slug}\t{prim['temporada']}\t{pag}:{i}\t{s[:60]!r}\t{prim['mandante']} {prim['gols_mandante']}-{prim['gols_visitante']} {prim['visitante']}\tno pacote: {prim['data'] or 'sem data'}")
print('linhas recusadas com jogo logo depois:', dict(tot), 'data diferente no pacote:', dict(errados), file=sys.stderr)
