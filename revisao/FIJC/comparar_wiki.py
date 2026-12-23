"""Revisão FIJC (23/12/2026): finais da fij-copa (pacote) x Wikipédia de e fr (fontes que a coleta não usou). Só leitura.
Uso (raiz): python -I revisao/FIJC/comparar_wiki.py"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/fij-copa/pacote/'
eds = {e['temporada']: e for e in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
fin = {}
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['fase'] == 'Final':
        fin[j['temporada']] = j
def n(s):
    s = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', s)
    s = re.sub(r"'''?", '', s).replace('Football Club', '').replace(' FC', '').replace('  ', ' ').strip()
    return {'Ba': 'Ba FC'}.get(s, s)
de = json.load(open('data/cache/revisao/FIJC/wiki_de.json', encoding='utf-8'))['parse']['wikitext']
fr = json.load(open('data/cache/revisao/FIJC/wiki_fr.json', encoding='utf-8'))['parse']['wikitext']
W = {}
for m in re.finditer(r'\|\s*(\d{4})\s*\|\|([^|]*(?:\|[^|]*\]\])?[^|]*)\|\|(.*?)\|\|(.*?)\|\|\s*style="text-align:center;"\s*\|\s*([^|]*)\|\|', de):
    W.setdefault(m.group(1), {})['de'] = (n(m.group(3)), n(m.group(4)), m.group(5).replace('&nbsp;', ' ').replace('<br />', ' ').strip())
for m in re.finditer(r"\* (\d{4}) : '''(.*?)'''\s*(\d+-\d+)?\s*(.*)", fr):
    resto = m.group(4)
    v = re.search(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', resto.split(')')[-1] if ')' in resto else resto)
    W.setdefault(m.group(1), {})['fr'] = (n(m.group(2)), n(v.group(1)) if v else '', (m.group(3) or '') + ' ' + resto.split('[[')[0].strip())
ok = dif = 0
for ano in sorted(set(eds) | set(W)):
    e = eds.get(ano); j = fin.get(ano)
    pk = (e['campeao'], e['vice'] or e['co_campeao']) if e else None
    plac = f"{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} pen {j['penaltis_mandante']}-{j['penaltis_visitante']} {j['resultado_especial']} {j['observacao'][:40]}" if j else '-'
    for l in ('de', 'fr'):
        w = W.get(ano, {}).get(l)
        if not w or not e:
            print(ano, l, 'FALTA', 'pacote' if not e else 'wiki', w); continue
        if (w[0], w[1]) == pk or (w[0].split(' + ')[0], w[0].split(' + ')[-1]) == pk:
            ok += 1
        else:
            dif += 1; print(ano, l, 'DIFERE', 'pacote', pk, '| wiki', w, '|', plac)
    print(ano, 'placar', plac, '| de', W.get(ano, {}).get('de', ('', '', ''))[2], '| fr', W.get(ano, {}).get('fr', ('', '', ''))[2])
print('iguais', ok, 'diferentes', dif)
