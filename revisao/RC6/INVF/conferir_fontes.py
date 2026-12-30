"""INVF (30/12/2026): confere, no texto da fonte guardado, o nome, o ano de início e o último ano de cada linha."""
import csv, sys, os, re, hashlib, io, unicodedata
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
C = r'C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\cache\revisao\RC6\INVF'
ordem, lista = sys.argv[1], sys.argv[2]
rows = {x['id']: x for x in csv.DictReader(open(ordem, encoding='utf-8'), delimiter=';')}
def sa(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
for i in [l.strip() for l in open(lista, encoding='utf-8') if l.strip()]:
    x = rows[i]; u = x['fonte']
    f = os.path.join(C, hashlib.md5(u.encode()).hexdigest()[:12] + '.txt')
    if not os.path.exists(f): print(i, 'SEM CACHE'); continue
    t = sa(open(f, encoding='utf-8').read())
    toks = [w for w in re.findall(r'[a-z0-9]+', sa(x['nome'])) if len(w) > 3 and w not in ('league','ligue','premier','championnat','national','nacional','campeonato','division','football','soccer','coupe','copa','cup','super','first')]
    nome_ok = sum(1 for w in toks if w in t), len(toks)
    anos = sorted({int(a) for a in re.findall(r'(?<!\d)(1[89]\d\d|20[0-2]\d)(?!\d)', t)})
    ini = x['inicio']
    ini_ok = ini in t if ini else None
    nxt = str(int(ini) + 1) if ini.isdigit() else ''
    ini_ok2 = (ini + '/' in t or ini + '-' in t or nxt in t) if ini.isdigit() else None
    mn = anos[0] if anos else None; mx = anos[-1] if anos else None
    flag = []
    if ini.isdigit() and mn and abs(mn - int(ini)) > 1 and mn < int(ini): flag.append(f'ano_menor_na_fonte={mn}')
    if ini.isdigit() and not ini_ok: flag.append('inicio_nao_aparece')
    if x['fim'] == 'atual' and mx and mx < 2024: flag.append(f'ultimo_ano_fonte={mx}')
    if toks and nome_ok[0] == 0: flag.append('nome_nao_aparece')
    print(f"{x['pos_conf']}|{i}|{x['inicio']}-{x['fim']}|fonte {mn}-{mx}|nome {nome_ok[0]}/{nome_ok[1]}|{' '.join(flag)}")
