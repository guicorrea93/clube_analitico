"""Bola n@ Área: baixa as edições do estadual (2002 em diante, as que o site tem) e lê os jogos (data, mandante, placar,
visitante, fase). Grava revisao/<PREFIXO>/bola_jogos.json. Uso: python -I revisao/BRDF1/bola.py <slug>"""
import glob, html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from baixar import baixar, PREFIXO  # noqa: E402
RAIZ = Path(__file__).resolve().parents[2]
slug = sys.argv[1]
uf = slug.split('-')[1]
pref = PREFIXO[slug]


def anos():
    idx = glob.glob(str(RAIZ / 'data' / 'cache' / 'revisao' / pref / f'www.bolanaarea.com_estaduais_{uf}.htm_*'))[0]
    t = open(idx, encoding='cp1252', errors='replace').read()
    return sorted(set(re.findall(r'estaduais_%s_(\d{4})\.htm' % uf, t)))


def ler(t):
    s = html.unescape(re.sub(r'<[^>]+>', '|', t))
    tok = [re.sub(r'\s+', ' ', x).strip() for x in s.split('|')]
    tok = [x for x in tok if x]
    jogos, data, fase = [], None, ''
    for i, x in enumerate(tok):
        m = re.match(r'(\d\d/\d\d/\d{4})', x)
        if m:
            data = m[1]
            continue
        if re.fullmatch(r'[A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9ºª ]{6,}', x) and not re.search(r'\d', x):
            fase = x
        if re.fullmatch(r'\d+\s*x\s*\d+', x) and 0 < i < len(tok) - 1:
            m_, v_ = tok[i - 1], tok[i + 1]
            if re.match(r'\d\dh\d\d', m_) or len(m_) > 30:
                continue
            jogos.append({'fase': fase, 'data': data, 'mandante': m_, 'placar': x.replace(' ', ''), 'visitante': v_, 'nota': ''})
    return jogos


saida = {}
for ano in anos():
    url = f'https://www.bolanaarea.com/estaduais_{uf}_{ano}.htm'
    a, st = baixar(url, slug)
    if not a:
        print('falhou', url, st)
        continue
    j = ler(a.read_bytes().decode('cp1252', errors='replace'))
    saida[ano] = {'url': url, 'jogos': j}
    print(slug, ano, st, len(j), flush=True)
(RAIZ / 'revisao' / pref / 'bola_jogos.json').write_text(json.dumps(saida, ensure_ascii=False, indent=0), encoding='utf-8')
