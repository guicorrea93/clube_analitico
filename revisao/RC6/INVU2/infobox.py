# Revisão RC6 INVU2: extrai do wikitext em cache os campos de fundação/fim do infobox, para comparar com inicio/fim
import sys, os, re
tsv, cache = sys.argv[1], sys.argv[2]
CAMPOS = r'(founded|folded|abolished|first_season|current|organiser|organizer|levels|level|established|fundação|založen|gegründet|основан|упразднён|rok_založení|zrušen|aufgelöst|Gründung|Auflösung|perustettu|stofnuð|asutatud|dibentuk|data_fondazione|anno fondazione|fondazione|soppressione|anul fondării|fundació|įkurta|themeluar|année|saison|first|start|hasta|desde|year)'
for linha in open(tsv, encoding='utf-8'):
    id_, cam, div, ini, fim, sit, url = linha.rstrip('\n').split('\t')
    p = os.path.join(cache, id_ + '.txt')
    if not os.path.exists(p): print(id_, 'SEM CACHE'); continue
    t = open(p, encoding='utf-8', errors='replace').read()
    if t.lstrip().upper().startswith('#REDIRECT') or t.lstrip().startswith('#ПЕРЕНАПРАВЛЕНИЕ'):
        print(f'{id_} [{ini}-{fim} {sit}] REDIRECT: {t[:120]!r}'); continue
    achados = []
    for m in re.finditer(r'^\s*\|\s*' + CAMPOS + r'[^=\n]{0,20}=\s*([^\n]{0,90})', t, re.M | re.I):
        achados.append(m.group(1) + '=' + re.sub(r'\s+', ' ', m.group(2)).strip())
    print(f'{id_} [{ini}-{fim} {sit}] ' + ' ; '.join(achados[:7]))
