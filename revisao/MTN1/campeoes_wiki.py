"""Revisão MTN1: campeões do pacote mtn-1 x listas da Wikipédia fr ("Championnat de Mauritanie de football", Palmarès) e en
("Super D1", Champions), baixadas pela revisão (data/cache/revisao/MTN1/). Só leitura.
Uso (raiz): python -I revisao/MTN1/campeoes_wiki.py"""
import csv, json, re, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'revisao/MTN1')
from comparar_frwiki import APELIDO, sa  # noqa (o import roda a comparação; a saída vai para o fim)


def nome(s):
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    s = re.sub(r'\{\{[^}]*\}\}|\(\d+\)|\'\'+', '', s)
    k = sorted([x for x in APELIDO if x in sa(s)], key=len, reverse=True)
    extra = {'sonalec': 'ASC Sonalec', 'trarza': 'SDPA Trarza'}
    for x in extra:
        if x in sa(s) and not k:
            return extra[x]
    return APELIDO[k[0]] if k else s.strip()


def lista(arq, lg):
    w = json.load(open(arq, encoding='utf-8'))['parse']['wikitext']['*']
    out = {}
    if lg == 'fr':
        w = w[w.find('almarès'):]
        for a, c in re.findall(r'\n\|\s*(\d{4}(?:[-–]\d{2,4})?)\s*\n\|([^\n]*)', w):
            out[a] = nome(c)
    else:
        i = w.find('==Champions'); w = w[i:] if i >= 0 else w
        for a, c in re.findall(r"\|\s*'*\[*(?:[^|\]]*\|)?(\d{4}(?:[-–]\d{2,4})?)\]*'*\s*\|\|?\s*([^\n|]*(?:\[\[[^\]]*\]\][^\n|]*)?)", w):
            out.setdefault(a, nome(c))
    return out


def chave_ano(t):
    return t[:4] if '/' not in t else t[:2] + t[-2:]


pac = {e['temporada']: e['campeao'] for e in csv.DictReader(open('data/coleta/mtn-1/pacote/edicoes.csv', encoding='utf-8'))}
fr = lista('data/cache/revisao/MTN1/fr_Championnat_de_Mauritanie_de_football.json', 'fr')
en = lista('data/cache/revisao/MTN1/en_Super_D1.json', 'en')
print('\n#### campeões: pacote x fr x en')
def acha(d, t):
    fim = chave_ano(t)
    for k, v in d.items():
        kk = re.sub(r'[–]', '-', k)
        if kk == fim or (('-' in kk) and (kk[:2] + kk[-2:] == fim or kk[-4:] == fim)) or kk == t.replace('/', '-'):
            return v
    return None
ig = 0
for t, c in pac.items():
    f, e = acha(fr, t), acha(en, t)
    ok = (f == c) and (e == c)
    ig += ok
    print(('   ' if ok else ' * ') + f'{t}: pacote {c} | fr {f} | en {e}')
print('iguais nas duas:', ig, 'de', len(pac))
print('anos só nas Wikipédias:', sorted(set(fr) - {k for k in fr if any(acha({k: 1}, t) for t in pac)}))
