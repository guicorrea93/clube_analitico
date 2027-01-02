# partida_id da ven-3 e da ven-copa: fora os 4 nomes do RC5-564, o jogo é o mesmo (só leitura)
import csv, io, subprocess
M = {'Cenfemeca FC':'Cenfemaca FC','Atlético Córdova':'Atlético Córdoba (Venezuela)','Pacairigua':'Pacairigua SC','Marineros FC':'Marineros de Margarita'}
ler = lambda c, s: {r['id']: r for r in csv.DictReader(io.StringIO(subprocess.run(['git','show',f'{c}:data/coleta/{s}/pacote/partidas.csv'],capture_output=True,check=True).stdout.decode('utf-8')))}
for s in ('ven-3','ven-copa'):
    a, b = ler('d7c683376', s), ler('29166d9b6', s)
    dif = []
    for i, r in a.items():
        r2 = dict(r); r2['mandante'] = M.get(r['mandante'], r['mandante']); r2['visitante'] = M.get(r['visitante'], r['visitante'])
        if r2 != b.get(i): dif.append((i, {k:(r2[k], b[i][k]) for k in r if r2[k] != b[i][k]}))
    print(s, len(a), len(b), 'ids iguais:', set(a)==set(b), 'diferenças além dos nomes:', len(dif))
    for d in dif: print('  ', d[0], str(d[1])[:300])
