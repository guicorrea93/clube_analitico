"""RC5 AS: datas que mudaram entre o pacote de 03/12 (fd10782e) e o atual, por edição, com o tipo da mudança
(ano +1/-1 com mesmo mês e dia, data apagada, data nova, outra). Uso: python -I revisao/RC5/AS/datas_mudadas.py slug..."""
import csv, io, subprocess, collections, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
def L(slug, rev):
    if rev:
        t = subprocess.run(['git', 'show', f'{rev}:data/coleta/{slug}/pacote/partidas.csv'], capture_output=True).stdout.decode('utf-8-sig')
    else:
        t = open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8-sig').read()
    return list(csv.DictReader(io.StringIO(t)))
out = []
for slug in sys.argv[1:]:
    a, b = L(slug, 'fd10782e'), L(slug, None)
    def k(p): return (p['temporada'], p['fase'], p['grupo'], p['rodada'], p['mandante'], p['visitante'])
    ka = collections.defaultdict(list); kb = collections.defaultdict(list)
    for p in a: ka[k(p)].append(p['data'])
    for p in b: kb[k(p)].append(p['data'])
    tipos = collections.defaultdict(collections.Counter); ex = collections.defaultdict(list)
    for key in ka:
        if key in kb and len(ka[key]) == len(kb[key]) == 1 and ka[key] != kb[key]:
            x, y = ka[key][0], kb[key][0]
            if x and y and x[4:] == y[4:]:
                t = f"ano {int(y[:4]) - int(x[:4]):+d}"
            elif x and not y: t = 'apagada'
            elif y and not x: t = 'nova'
            else: t = 'outra'
            tipos[key[0]][t] += 1; ex[(key[0], t)].append(f"{key[4]} x {key[5]} R{key[3]} {x}->{y}")
    out.append(f"#### {slug}")
    for ed in sorted(tipos):
        out.append(f"{ed}: {dict(tipos[ed])}")
        for t in tipos[ed]:
            if t.startswith('ano') or t == 'apagada':
                out.append("   " + t + ": " + "; ".join(ex[(ed, t)][:4]))
txt = "\n".join(out); print(txt)
Path('revisao/RC5/AS/datas_mudadas.txt').write_text(txt, encoding='utf-8')
