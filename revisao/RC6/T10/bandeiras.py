"""RC6/T10 (de RC6/T9/bandeiras.py): bandeiras do 5a862453. (1) cada bandeira do seletor (CATALOGO do index.html) serve um país só; (2) o código
FIFA -> ISO2 do BANDEIRA (gerador) contra a tabela esperada (ISO 3166-1); (3) cada painel/bandeiras/<iso2>.png novo do commit
= o w320/<iso2>.png do flagcdn hoje (sha256). Só leitura. Uso: python -I -X utf8 revisao/RC6/T10/bandeiras.py SAIDA"""
import re, json, subprocess, hashlib, urllib.request, sys, os, ast, collections
S = sys.argv[1]; os.makedirs(os.path.join(S, 'flagcdn'), exist_ok=True)
git = lambda p: subprocess.run(['git', 'show', f'5a862453:{p}'], capture_output=True).stdout
idx = git('painel/index.html').decode('utf-8')
cat = json.loads(re.search(r'(\[\{"s":.*?\}\])', idx, re.S).group(1))
por = collections.defaultdict(set)
for x in cat:
    if x.get('band'): por[x['band'].split('?')[0]].add(x['pn'])
print('bandeira com 2+ países:', {k: v for k, v in por.items() if len(v) > 1} or 'nenhuma')
print('sem bandeira:', sorted({x['pn'] for x in cat if not x.get('band')}))
ger = git('gerar_dashboard_v2.py').decode('utf-8')
B = ast.literal_eval(re.search(r'^BANDEIRA = (\{.*?\})\n', ger, re.S | re.M).group(1))
ISO = {"AIA": "ai", "ARU": "aw", "ATG": "ag", "BAH": "bs", "BER": "bm", "BLZ": "bz", "BOE": "bq", "BRB": "bb", "CAY": "ky", "DMA": "dm",
       "GLP": "gp", "GRN": "gd", "GUF": "gf", "LCA": "lc", "MSR": "ms", "MTQ": "mq", "SKN": "kn", "SXM": "sx", "TCA": "tc", "VGB": "vg",
       "VIN": "vc", "VIR": "vi", "MTN": "mr", "CGO": "cg", "ZAM": "zm", "GUI": "gn", "BOT": "bw", "DOM": "do", "GUY": "gy", "PUR": "pr",
       "NCA": "ni", "LBY": "ly", "TGA": "to", "ASA": "as", "TUV": "tv", "KIR": "ki", "CUB": "cu", "SEN": "sn", "THA": "th", "MAS": "my", "AUS": "au", "UZB": "uz", "IRN": "ir", "JPN": "jp", "KOR": "kr", "KSA": "sa", "UAE": "ae", "QAT": "qa", "NZL": "nz", "TAH": "pf", "BRA": "br"}
print('código com ISO2 diferente do esperado:', {k: (B.get(k), v) for k, v in ISO.items() if B.get(k) != v} or 'nenhum')
print('ISO2 repetido no BANDEIRA:', {v: [k for k in B if B[k] == v] for v in set(B.values()) if list(B.values()).count(v) > 1})
novos = [l.split('\t')[1].split('/')[-1] for l in subprocess.run(['git', 'diff', '--name-status', '82cbcee8', '5a862453', '--', 'painel/bandeiras'],
         capture_output=True, text=True).stdout.splitlines()]
h = lambda b: hashlib.sha256(b).hexdigest()[:16]
for f in sorted(novos):
    a = git(f'painel/bandeiras/{f}')
    b = urllib.request.urlopen(urllib.request.Request(f'https://flagcdn.com/w320/{f}', headers={'User-Agent': 'clube-analitico-revisao/1.0'}), timeout=60).read()
    open(os.path.join(S, 'flagcdn', f), 'wb').write(b)
    print(f, 'igual ao flagcdn' if a == b else f'DIFERENTE git={len(a)} flagcdn={len(b)}', h(a))
