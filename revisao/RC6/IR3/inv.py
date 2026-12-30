"""Leitura do inventário em dois commits (IR3, reconferência de 30/12/2026). Só leitura."""
import csv, io, subprocess, sys, os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
NOVO, BASE = 'e7eb66540', 'fc675a484'

def show(commit, path):
    return subprocess.run(['git', '-C', REPO, 'show', f'{commit}:{path}'], capture_output=True, check=True).stdout.decode('utf-8')

def comp(commit):
    return list(csv.DictReader(io.StringIO(show(commit, 'docs/inventario/competicoes.csv')), delimiter=';'))

def ordem(commit):
    return list(csv.DictReader(io.StringIO(show(commit, 'docs/inventario/ordem-de-importancia.csv')), delimiter=';'))

def fmt(r, campos=None):
    campos = campos or list(r.keys())
    return ' | '.join(f'{k}={r[k]}' for k in campos if r.get(k))

if __name__ == '__main__':
    # uso: inv.py <commit> comp|ordem <substr1> [<substr2> ...]  -> linhas cujo id/nome/parte_de contém algum substr
    c, qual, *subs = sys.argv[1:]
    rows = comp(c) if qual == 'comp' else ordem(c)
    for r in rows:
        alvo = ' '.join([r.get('id', ''), r.get('nome', ''), r.get('parte_de', ''), r.get('slug', '')]).lower()
        if any(s.lower() in alvo for s in subs):
            print(fmt(r)); print()
