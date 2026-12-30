"""Revisão TKM1 (30/12/2026): campeão, 2º e 3º do pacote (pasta dada, extraída do commit 330f3215b) contra a lista
"Все призёры" da Wikipédia ru (data/cache/revisao/TKM1/ruwiki_liga.json). Uso (raiz):
python -I revisao/TKM1/podio_ru.py <pasta do pacote>"""
import csv, json, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
t = json.load(open('data/cache/revisao/TKM1/ruwiki_liga.json', encoding='utf-8'))['parse']['wikitext']['*']
t = t[t.find('== Все призёры =='):]
t = t[:t.find('|}')]
RU = [('Копетдаг', 'Köpetdag'), ('Небитчи', 'Nebitçi'), ('Балкан', 'Nebitçi'), ('Ахал', 'Ahal'), ('Бюзмейин', 'Büzmeýin'),
      ('Ниса', 'Nisa'), ('Мерв', 'Merw'), ('Дагдан', 'Dagdan'), ('Экскаватор', 'Lebap'), ('Лебап', 'Lebap'),
      ('Шагадам', 'Şagadam'), ('ХТТУ', 'HTTU'), ('МТТУ', 'HTTU'), ('Газчы', 'Gazçy Gazojak'), ('Ашхабад»', 'FK Aşgabat'),
      ('Алтын Асыр', 'Altyn Asyr'), ('Аркадаг', 'Arkadag'), ('Энергетик', 'Energetik Mary'), ('Копетдаг', 'Köpetdag'),
      ('Туран', 'Turan Daşoguz'), ('Талып', 'Talyp Sporty'), ('Хазына', 'Hazyna'), ('Ашгабат', 'FK Aşgabat')]


def nome(cel):
    vis = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', cel)
    vis = re.sub(r"\[\[([^\]]*)\]\]", r'\1', vis).replace("'''", '')
    if '«Ашхабад»' in vis:
        return 'FK Aşgabat'
    for k, v in RU:
        if k in vis:
            return v
    return '?' + vis.strip()


linhas = []
for bloco in t.split('|-')[1:]:
    cels = [c.strip() for c in bloco.strip().split('\n') if c.strip().startswith('|')]
    cels = [re.sub(r'^\|\s*(align="center"\|)?\s*', '', c) for c in cels]
    if len(cels) < 5:
        continue
    m = re.search(r'(\d{4}(?:/\d{2,4})?)\]\]', cels[0])
    if not m:
        continue
    linhas.append((m.group(1), nome(cels[2]), nome(cels[3]), nome(cels[4])))

eds = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
cf = {}
for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
    cf.setdefault(r['temporada'], {})[int(r['posicao'])] = r['clube']
ok = dif = 0
for temp, c1, c2, c3 in linhas:
    tp = temp if '/' not in temp else temp[:4] + '/' + temp[-2:]
    e = eds.get(tp)
    if not e:
        print('sem edição no pacote:', temp)
        continue
    p = (e['campeao'], e['vice'], cf.get(tp, {}).get(3, ''))
    r = (c1, c2, c3)
    marca = ['ok' if a == b else 'DIF' for a, b in zip(p, r)]
    if 'DIF' in marca:
        dif += 1
        print(tp, 'pacote', p, '| ru', r, marca)
    else:
        ok += 1
print('edições conferidas:', len(linhas), 'iguais nos 3:', ok, 'com diferença:', dif)
