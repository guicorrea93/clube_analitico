"""Revisão JOR1 (30/12/2026): placares e datas do pacote (2024/25 e 2025/26) x o calendário do transfermarkt que a coleta
guardou só para a hora (data/cache/tm-jor-1/2024.html e 2025.html, competição JO1L). Uso: python -I revisao/JOR1/tm_jogos.py <pasta>"""
import csv, re, sys, html
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
MAPA = {'Al-Faisaly': 'Al-Faisaly de Amman', 'Al-Wehdat SC': 'Al-Wehdat', 'Al-Hussein SC': 'Al-Hussein de Irbid', 'Al-Ramtha SC': 'Al-Ramtha',
        'Al-Salt SC': 'Al-Salt', 'Al-Jazeera Club': 'Al-Jazeera de Amman', 'Al-Ahli': 'Al-Ahli de Amman', 'Shabab Al-Ordon': 'Shabab Al-Ordon',
        'Al-Sareeh SC': 'Al-Sareeh', 'Shabab Al-Aqaba': 'Shabab Al-Aqaba', "Ma'an SC": "Ma'an", 'Moghayer Al-Sarhan': 'Moghayer Al-Sarhan',
        'Al-Baqaa': "Al-Baqa'a", 'Al-Sarhan SC': 'Al-Sarhan', 'Al-Aqaba': 'Shabab Al-Aqaba', 'FC Maan': "Ma'an", 'Al-Aqaba Club': 'Shabab Al-Aqaba', "Shabab Al-Aqaba Club": 'Shabab Al-Aqaba'}
pac = {}
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['temporada'] in ('2024/25', '2025/26'): pac.setdefault((j['temporada'], j['mandante'], j['visitante']), []).append(j)
for ano, temp in (('2024', '2024/25'), ('2025', '2025/26')):
    t = open(f'data/cache/tm-jor-1/{ano}.html', encoding='utf-8').read()
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '|', t))).replace('\xa0', ' ')
    data = None; jogos = []
    for tok in re.finditer(r'(\d{2}/\d{2}/\d{2})|\|\s*(?:\(\d+\.\)\s*)?\|*\s*([A-Z][A-Za-z\'\- ]+?)\s*\|[\s|]*(\d+):(\d+)\s*\|[\s|]*([A-Z][A-Za-z\'\- ]+?)\s*\|', t):
        if tok.group(1):
            d, m, a = tok.group(1).split('/'); data = f'20{a}-{m}-{d}'
        else:
            jogos.append((data, tok.group(2).strip(), int(tok.group(3)), int(tok.group(4)), tok.group(5).strip()))
    ok = dif = sem = 0; difs = []
    for d, m, a, b, v in jogos:
        M, V = MAPA.get(m, m), MAPA.get(v, v)
        js = pac.get((temp, M, V))
        if not js: sem += 1; difs.append(f'sem par: {d} {m} {a}-{b} {v}'); continue
        j = min(js, key=lambda j: abs((int(j['data'].replace('-', '')) if j['data'] else 0) - int(d.replace('-', ''))))
        if (int(j['gols_mandante']), int(j['gols_visitante'])) == (a, b) and j['data'] == d: ok += 1
        else: dif += 1; difs.append(f"{d} {M} {a}-{b} {V} | pacote {j['data']} {j['gols_mandante']}-{j['gols_visitante']}")
    print(f'== {temp}: transfermarkt {len(jogos)} jogos lidos; {ok} iguais (data e placar), {dif} diferentes, {sem} sem par')
    for x in difs[:25]: print('  ', x)
