# conta gols com nome de jogador contendo dígito (minuto grudado), hoje x antes do a0222fa9 e x 22/11
import subprocess, csv, io, re
from base import *
def old(rev, slug):
    t = subprocess.run(['git', '-C', RAIZ, 'show', f'{rev}:data/coleta/{slug}/pacote/gols.csv'], capture_output=True).stdout.decode('utf-8')
    return list(csv.DictReader(io.StringIO(t)))
for s in ['chi-1','col-1','per-1','ecu-1']:
    hoje = [g for g in pac(s, 'gols') if re.search(r'\d', g['jogador'])]
    ant = [g for g in old('a0222fa9~1', s) if re.search(r'\d', g['jogador'])]
    v22 = [g for g in old('0b793baa', s) if re.search(r'\d', g['jogador'])]
    print(s, 'hoje', len(hoje), 'antes a0222fa9', len(ant), '22/11', len(v22), [g['jogador'] for g in hoje[:8]])
    if s == 'chi-1': print('  2Vargas:', sum('2Vargas' in g['jogador'] for g in pac(s,'gols')))
