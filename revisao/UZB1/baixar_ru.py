"""Revisão UZB1: baixa os artigos de temporada da Wikipédia ru (Чемпионат Узбекистана по футболу <ano>), 1992 a 2026.
Uso (raiz): python -I revisao/UZB1/baixar_ru.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar_wiki import wikitext
sys.stdout.reconfigure(encoding='utf-8')
for a in range(1992, 2027):
    w = wikitext('ru', 'Чемпионат Узбекистана по футболу %d' % a)
    print(a, len(w) if w else 'FALHOU', flush=True)
