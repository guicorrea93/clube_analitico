"""Revisão NZLC (23/12/2026): identidades de clubes da nzl-copa x nzl-1 x nzl-2 (pacotes atuais). Agrupa nomes por uma
chave normalizada (Mt = Mount, Utd = United, sem pontuação/sufixos AFC FC) e lista grupos com grafias diferentes (dentro
da copa ou entre as três), e os anos de cada nome. Só leitura. Uso (raiz): python -I revisao/NZLC/identidades.py"""
import csv, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')


def chave(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"\bmt\b", "mount", s); s = re.sub(r"\butd\b", "united", s); s = re.sub(r"\bpalm\b", "palmerston", s)
    s = re.sub(r"\b(afc|fc|a f c|sc|association football club|football club|ob|old boys)\b", " ", s)
    return re.sub(r"[^a-z]+", "", s)


anos = defaultdict(lambda: defaultdict(set))
for slug in ('nzl-copa', 'nzl-1', 'nzl-2'):
    for j in csv.DictReader(open(f'data/coleta/{slug}/pacote/partidas.csv', encoding='utf-8')):
        for c in (j['mandante'], j['visitante']):
            anos[c][slug].add(int(j['temporada'][:4]))
grupos = defaultdict(set)
for c in anos:
    grupos[chave(c)].add(c)
fmt = lambda c: ', '.join(f"{s} {min(a)}-{max(a)} ({len(a)})" for s, a in anos[c].items())
print('== grafias diferentes com a mesma chave')
for k, cs in sorted(grupos.items()):
    if len(cs) > 1:
        print(f'  [{k}] ' + ' | '.join(f'{c}: {fmt(c)}' for c in sorted(cs)))
print('\n== clubes da copa com nome de outra liga? (só na copa, mas a chave contida em nome da nzl-1/nzl-2)')
liga = {c for c in anos if 'nzl-1' in anos[c] or 'nzl-2' in anos[c]}
for c in sorted(anos):
    if set(anos[c]) == {'nzl-copa'} and len(chave(c)) > 5:
        par = [l for l in liga if chave(c) != chave(l) and (chave(c) in chave(l) or chave(l) in chave(c)) and len(chave(l)) > 5]
        if par:
            print(f'  {c}: {fmt(c)}  ~  ' + ' | '.join(f'{l}: {fmt(l)}' for l in par[:4]))
