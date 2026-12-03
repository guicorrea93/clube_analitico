# lê o mapa de escudos do painel/index.html e diz quais clubes de cada liga não têm escudo
import re, json, os, sys
from base import *
t = open(os.path.join(RAIZ, 'painel', 'index.html'), encoding='utf-8').read()
i = t.index('escudos/')
# acha o objeto JSON que contém o 1º 'escudos/'
a = t.rfind('{', 0, i)
while True:
    try:
        obj, _ = json.JSONDecoder().raw_decode(t[a:]); 
        if isinstance(obj, dict) and any(isinstance(v, str) and v.startswith('escudos/') for v in obj.values()): break
    except Exception: pass
    a = t.rfind('{', 0, a)
ESC = obj
print('escudos no mapa:', len(ESC))
for s in sys.argv[1:]:
    cl = [r['clube'] for r in pac(s, 'clubes')]
    sem = [c for c in cl if c not in ESC]
    print(s, len(cl), 'sem escudo', len(sem), sem)
