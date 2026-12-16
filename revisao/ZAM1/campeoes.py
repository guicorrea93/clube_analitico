"""Revisão ZAM1: campeões do pacote zam-1 x zedsoccer.com (lista 1962-2025/26) e x zambianfootball.co.zm ("60 years",
1962-2021/22), páginas em data/cache/revisao/ZAM1/. Só leitura. Uso (raiz): python -I revisao/ZAM1/campeoes.py"""
import csv, html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
EQ = {'zambia army (green buffaloes)': 'green buffaloes', 'zambia army': 'green buffaloes', 'nkana fc': 'nkana'}


def norm(s):
    s = s.strip().lower()
    return EQ.get(s, s)


def linhas(n):
    d = open('data/cache/revisao/ZAM1/' + n, 'rb').read().decode('utf-8', 'replace')
    d = re.sub(r'(?s)<script.*?</script>|<style.*?</style>', '', d)
    return [l.strip() for l in html.unescape(re.sub(r'<[^>]+>', '\n', d)).split('\n') if l.strip()]


def lista(n, inicio):
    ls = linhas(n)
    i = next(k for k, l in enumerate(ls) if inicio in l)
    out = {}
    for a, b in zip(ls[i:], ls[i + 1:]):
        if re.fullmatch(r'(19|20)\d\d(/\d\d)?', a) and a not in out:
            out[a] = b
    return out


pac = {e['temporada']: e['campeao'] for e in csv.DictReader(open('data/coleta/zam-1/pacote/edicoes.csv', encoding='utf-8'))}
for n, ini in (('zedsoccer_campeoes.html', 'Zambia Super League Champions'), ('zamfoot_60anos.html', 'LIST OF CHAMPIONS')):
    L = lista(n, ini)
    ok = [t for t in pac if t in L and norm(L[t]) == norm(pac[t])]
    dif = [(t, pac[t], L[t]) for t in pac if t in L and norm(L[t]) != norm(pac[t])]
    print(n, 'conferidas', len([t for t in pac if t in L]), 'iguais', len(ok), 'diferentes', dif, 'fora da lista', [t for t in pac if t not in L])
