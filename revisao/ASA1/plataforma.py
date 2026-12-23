"""Revisão ASA1 (23/12/2026): lê a página de uma competição da plataforma de resultados (Comet) hospedada no site da
federação de Fiji (https://www.fijifootball.com.fj/competition-list/<competição>/ ; cópia em
data/cache/revisao/<P>/fiji_<ano>.html) e compara os jogos com o pacote (mesma temporada, mesmo par de clubes, data
mais próxima). Só leitura.
Uso (raiz): python -I revisao/ASA1/plataforma.py <slug> <PREFIXO> <ano> [temporada do pacote]"""
import csv, html, re, sys
from datetime import date
sys.stdout.reconfigure(encoding='utf-8')
SLUG, PR, ANO = sys.argv[1], sys.argv[2], sys.argv[3]
TEMP = sys.argv[4] if len(sys.argv) > 4 else ANO
NOMES = {'Royal Puma FC': 'Royal Puma', 'Utulei Youth FC': 'Utulei Youth', 'Vaiala Tonga SC': 'Vaiala Tongan', 'PanSa FC': 'PanSa',
         'Pago Youth FC': 'Pago Youth', 'Lion Heart FC': 'Lion Heart', 'Black Roses FC': 'Black Roses',
         'Tafuna Jets FC': 'Tafuna Jets', 'Green Bay FC': 'Green Bay', 'Vaiala Tongan SC': 'Vaiala Tongan', 'Pansa FC': 'PanSa',
         'Taputimu Youth FC': 'Taputimu Youth', 'Tupulaga Fagasa FC': 'Tupulaga Fagasa',
         "Ilaoa & To'omata FC": "Ilaoa & To'omata", 'Ilaoa & Toomata': "Ilaoa & To'omata"}
t = open(f'data/cache/revisao/{PR}/fiji_{ANO}.html', encoding='utf-8', errors='replace').read()
rx = re.compile(r'<span class="match-number">Match (\d+)</span>\s*<span class="date">(\d\d)\.(\d\d)\.(\d{4})\.</span>.*?'
                r'<span class="team1">(.*?)</span>.*?<td class="result">(.*?)</td>.*?<span class="team2">(.*?)</span>', re.S)
jogos, vistos = [], set()
for m in rx.finditer(t):
    n, d, mo, a, m_, res, v_ = m.groups()
    if (n, d, mo, m_, v_) in vistos:   # a página repete os jogos em mais de uma aba; em 2025 o número do jogo se repete
        continue
    vistos.add((n, d, mo, m_, v_))
    res = re.sub(r'<[^>]+>', '', html.unescape(res)).strip()
    gm, _, gv = [s.strip() for s in res.partition(':')]
    nm = lambda s: NOMES.get(html.unescape(s).strip(), html.unescape(s).strip())
    jogos.append((date(int(a), int(mo), int(d)), nm(m_), gm, gv, nm(v_), n))
print(f'{SLUG} {TEMP}: jogos na plataforma: {len(jogos)} | com placar: {sum(1 for j in jogos if j[2] != "")}')
pac = [j for j in csv.DictReader(open(f'data/coleta/{SLUG}/pacote/partidas.csv', encoding='utf-8')) if j['temporada'] == TEMP]
print('jogos no pacote:', len(pac))
usados = set()
iguais = 0
dif = {'placar': 0, 'data': 0, 'mando': 0, 'so_plat': 0, 'so_plat_sem_placar': 0}
for d, m, gm, gv, v, n in sorted(jogos):
    cands = [(i, p) for i, p in enumerate(pac) if i not in usados and {p['mandante'], p['visitante']} == {m, v}]
    if not cands:
        k = 'so_plat' if gm != '' else 'so_plat_sem_placar'
        dif[k] += 1
        print(f'  só na plataforma: {d} {m} {gm}-{gv} {v} (jogo {n})'); continue
    i, p = min(cands, key=lambda c: abs((date.fromisoformat(c[1]['data']) - d).days) if c[1]['data'] else 999)
    usados.add(i)
    pm = (p['gols_mandante'], p['gols_visitante']) if p['mandante'] == m else (p['gols_visitante'], p['gols_mandante'])
    dd = (date.fromisoformat(p['data']) - d).days if p['data'] else None
    ok_pl = pm == (gm, gv) or (gm == '' and p['resultado_especial'])
    if ok_pl and dd == 0 and p['mandante'] == m:
        iguais += 1; continue
    dif['placar'] += not ok_pl; dif['data'] += dd != 0; dif['mando'] += p['mandante'] != m
    print(f'  {d} {m} {gm}-{gv} {v} | pacote {p["data"]} {p["mandante"]} {p["gols_mandante"]}-{p["gols_visitante"]} '
          f'{p["visitante"]} {p["resultado_especial"]} [{p["fase"]}]'
          + ('' if ok_pl else '  <- PLACAR') + ('' if dd == 0 else f'  <- DATA {dd:+d}' if dd is not None else '  <- SEM DATA')
          + ('' if p['mandante'] == m else '  <- MANDO'))
for i, p in enumerate(pac):
    if i not in usados:
        print(f'  só no pacote: {p["data"]} {p["mandante"]} {p["gols_mandante"]}-{p["gols_visitante"]} {p["visitante"]} [{p["fase"]}]')
print('iguais (data, mando e placar):', iguais, '|', dif, '| só no pacote:', len(pac) - len(usados))
