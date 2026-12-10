"""RC5 BR3 (CL4-022): clubes brasileiros sem cidade nos pacotes bra-*, 03/12 (fd10782e) x hoje. Só leitura."""
import csv, glob, io, os, subprocess

SLUGS = sorted(os.path.basename(os.path.dirname(os.path.dirname(p))) for p in glob.glob('data/coleta/bra-*/pacote/clubes.csv'))


def atual(s):
    with open(f'data/coleta/{s}/pacote/clubes.csv', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def ref(s):
    r = subprocess.run(['git', 'show', f'fd10782e:data/coleta/{s}/pacote/clubes.csv'], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode('utf-8')))) if r.returncode == 0 else []


def contar(get):
    c = {}
    for s in SLUGS:
        for r in get(s):
            if r.get('pais', 'BRA') != 'BRA':
                continue
            c.setdefault(r['clube'], set()).add(r['cidade'])
    sem_algum = [k for k, v in c.items() if '' in v]
    sem_todos = [k for k, v in c.items() if v == {''}]
    return len(c), sem_algum, sem_todos


for nome, get in (('03/12', ref), ('hoje', atual)):
    n, a, t = contar(get)
    print(f'{nome}: {n} clubes BRA; sem cidade em algum pacote: {len(a)}; sem cidade em todos: {len(t)}')
n, a, t = contar(atual)
print('exemplos hoje:', sorted(t)[:40])
