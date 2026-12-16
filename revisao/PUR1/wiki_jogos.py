"""Revisão PUR1 (16/12/2026): lê os jogos das páginas de temporada da Wikipédia en (predefinição {{football box}} e
{{Football box collapsible}}: date, team1, score, team2) no cache data/cache/revisao/PUR1/en_*.json e compara com o pacote da
pur-1. Casa por par de clubes + data (±1 dia). Só leitura. Uso (raiz): python -I revisao/PUR1/wiki_jogos.py"""
import csv, glob, json, os, re, sys
from collections import Counter, defaultdict
from datetime import date, datetime

sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/pur-1/pacote/'
NOMES = {  # nome da Wikipédia (sem [[ ]]) -> clube do pacote
    'metropolitan fa': 'Metropolitan FA', 'academia quintana': 'Academia Quintana', 'bayamón fc': 'Bayamón FC', 'bayamon fc': 'Bayamón FC',
    'bayamón fútbol club': 'Bayamón FC', 'caguas sporting fc': 'Caguas Sporting FC', 'puerto rico sol fc': 'Puerto Rico Sol', 'puerto rico sol': 'Puerto Rico Sol',
    'don bosco fc': 'Don Bosco (Porto Rico)', 'don bosco fc (puerto rico)': 'Don Bosco (Porto Rico)', 'guaynabo gol sc': 'Guaynabo Gol', 'guaynabo gol': 'Guaynabo Gol',
    'guayama fc': 'Guayama FC', 'guaynabo fc': 'Guaynabo FC', 'fc mayagüez': 'Mayagüez FC', 'mayagüez fc': 'Mayagüez FC', 'puerto rico surf sc': 'Puerto Rico Surf SC',
    'puerto rico surf': 'Puerto Rico Surf SC', 'ponce fc': 'Ponce FC', 'ds edusoccer': 'DS Edusoccer', 'ds edusoccer puerto rico': 'DS Edusoccer', 'san juan fc': 'San Juan FC',
    'taurinos de cayey': 'Taurinos de Cayey', 'escuela de futbol taurinos de cayey': 'Taurinos de Cayey', 'mk elite': 'MK Elite', 'caribe soccer': 'Caribe Soccer',
    'fraigcomar': 'Fraigcomar', 'club de fútbol fraigcomar': 'Fraigcomar', 'cf fraigcomar': 'Fraigcomar', 'mirabelli sa': 'Mirabelli Soccer Academy',
    'mirabelli soccer academy': 'Mirabelli Soccer Academy', 'criollos de caguas fc': 'Criollos de Caguas', 'quintana fc': 'Academia Quintana',
    'sevilla fc': 'Sevilla FC (Porto Rico)', 'sevilla fc puerto rico': 'Sevilla FC (Porto Rico)', 'alianza indios yaguez': 'Alianza Indios-Yagüez',
    'atléticos de levittown fc': 'Atléticos de Levittown', 'leones de maunabo': 'Leones de Maunabo', 'universitarios fc': 'Universitarios FC',
    'caguas sporting': 'Caguas Sporting FC', 'ef taurinos de cayey': 'Taurinos de Cayey', 'yabuco sual': 'Yabuco SUAL', 'yabuco fc': 'Yabuco SUAL',
    'guaynabo gol sc': 'Guaynabo Gol', 'puerto rico united': 'Puerto Rico United', 'river plate ponce': 'River Plate Ponce', 'fc leones': 'Leones FC (Ponce)',
    'tornados de humacao': 'Tornados de Humacao', 'atlético de san juan fc': 'Atlético San Juan FC', 'gigantes de carolina fc': 'Gigantes de Carolina',
    'guaynabo fluminense fc': 'Guaynabo Fluminense', 'caguas huracán': 'Huracanes de Caguas', 'huracán fc de caguas': 'Huracanes de Caguas',
    'club atlético river plate puerto rico': 'River Plate Ponce', 'ca river plate ponce': 'River Plate Ponce', 'puerto rico islanders': 'Puerto Rico Islanders',
}
MES = {m: i for i, m in enumerate(['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december'], 1)}


def limpa(t):
    t = re.sub(r'<ref[^>]*/>|<ref.*?</ref>', '', t, flags=re.S)
    t = re.sub(r'\{\{flag(icon)?\|[^}]*\}\}', '', t)
    m = re.search(r'\[\[(?:[^|\]]*\|)?([^\]]+)\]\]', t)
    if m:
        t = m.group(1)
    return re.sub(r"'''?|\{\{[^}]*\}\}", '', t).strip()


DUAS = False


def data(t, ano):
    t = limpa(t)
    m = re.search(r'(\d{4})-(\d\d)-(\d\d)', t)
    if m:
        return date(int(m[1]), int(m[2]), int(m[3]))
    m = re.search(r'([A-Za-z]+)\s+(\d{1,2})(?:,\s*(\d{4}))?', t) or None
    if m and m[1].lower() in MES:
        mm = MES[m[1].lower()]
        return date(int(m[3] or (ano + 1 if DUAS and mm < 7 else ano)), mm, int(m[2]))
    m = re.search(r'(\d{1,2})\s+([A-Za-z]+)(?:\s+(\d{4}))?', t)
    if m and m[2].lower() in MES:
        mm = MES[m[2].lower()]
        return date(int(m[3] or (ano + 1 if DUAS and mm < 7 else ano)), mm, int(m[1]))
    return None


wj = []
for f in sorted(glob.glob('data/cache/revisao/PUR1/en_20*.json')):
    d = json.load(open(f, encoding='utf-8'))
    if 'parse' not in d:
        continue
    w = d['parse']['wikitext']
    w = w['*'] if isinstance(w, dict) else w
    ano = int(re.search(r'en_(\d{4})', f)[1])
    DUAS = bool(re.search(r'en_\d{4}_\d\d_', f))
    for bloco in re.findall(r'\{\{\s*[Ff]ootball box.*?\n\}\}', w, flags=re.S):
        campos = {}
        for k, v in re.findall(r'\|\s*(\w+)\s*=\s*([^\n]*)', bloco):
            campos.setdefault(k.strip(), v)
        if not all(k in campos for k in ('team1', 'team2', 'score')):
            continue
        dt = data(campos.get('date', ''), ano)
        # data antes de julho numa página "AAAA-AA" é do ano seguinte, se a página não diz o ano
        sc = re.search(r'(\d+)\s*[–\-]\s*(\d+)', limpa(campos['score']))
        wj.append((os.path.basename(f), dt, limpa(campos['team1']), limpa(campos['team2']), sc and (int(sc[1]), int(sc[2]))))
pj = [j for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8'))]
idx = defaultdict(list)
for j in pj:
    idx[frozenset((j['mandante'], j['visitante']))].append(j)
res, dif, sem = Counter(), [], Counter()
for pg, dt, t1, t2, sc in wj:
    m, v = NOMES.get(t1.lower()), NOMES.get(t2.lower())
    if not m or not v:
        sem[(t1, t2)] += 1
        continue
    cands = [j for j in idx[frozenset((m, v))] if j['data'] and dt and abs((date.fromisoformat(j['data']) - dt).days) <= 1]
    if not cands:
        cands2 = [j for j in idx[frozenset((m, v))] if j['data'] and dt and abs((date.fromisoformat(j['data']) - dt).days) <= 400]
        res['sem par (±1 dia)'] += 1
        dif.append(('sem par', pg, dt, t1, t2, sc, [(j['temporada'], j['data'], j['mandante'], j['gols_mandante'], j['gols_visitante']) for j in cands2][:3]))
        continue
    j = min(cands, key=lambda j: abs((date.fromisoformat(j['data']) - dt).days))
    res['casados'] += 1
    res['data igual' if j['data'] == dt.isoformat() else 'data ±1'] += 1
    if sc is None:
        res['wiki sem placar'] += 1
        continue
    gm, gv = sc if j['mandante'] == m else sc[::-1]
    if j['mandante'] != m:
        res['mando trocado'] += 1
    if j['gols_mandante'] == '':
        res['pacote sem placar'] += 1
        continue
    if (int(j['gols_mandante']), int(j['gols_visitante'])) != (gm, gv):
        res['placar diferente'] += 1
        dif.append(('placar', pg, j['temporada'], j['data'], j['mandante'], j['visitante'], f"pacote {j['gols_mandante']}-{j['gols_visitante']}", f'wiki {gm}-{gv}', j['resultado_especial'], j['observacao']))
    else:
        res['placar igual'] += 1
print('jogos lidos na Wikipédia en:', len(wj))
print(dict(res))
print('nomes sem mapa:', sem.most_common(20))
por = Counter()
for x in dif:
    print(*x, sep=' | ')
