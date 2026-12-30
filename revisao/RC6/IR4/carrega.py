# Reconferência IR4 (30/12/2026): carrega competicoes/ordem do fc675a484 (old) e e7eb66540 (new) do SCRATCH/RC6/IR4.
import csv, sys, os
D = os.environ.get('IR4DIR')
def le(nome):
    with open(os.path.join(D, nome), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter=';'))
old = {r['id']: r for r in le('old_competicoes.csv')}
new = {r['id']: r for r in le('new_competicoes.csv')}
oold = {r['id']: r for r in le('old_ordem-de-importancia.csv')}
onew = {r['id']: r for r in le('new_ordem-de-importancia.csv')}
conf = {}
for o in (oold, onew):
    for r in o.values():
        conf.setdefault(r['pais'], r['conf'])
def cf(r):
    return conf.get(r['pais'], r['pais'])
