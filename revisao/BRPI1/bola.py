"""Revisão BRPI1/BRAC1 (23/12/2026; leitor copiado de revisao/BRC/bola.py): baixa as edições do Bola n@ Área do PI e do AC
(as que o índice liga) e grava revisao/<P>/bola_jogos.json {ano: {url, jogos: [fase, data, mandante, placar, visitante]}}.
Uso (raiz): python -I revisao/BRPI1/bola.py pi|ac"""
import html, json, re, sys
from pathlib import Path
uf = sys.argv[1]
P = 'BRPI1' if uf == 'pi' else 'BRAC1'
AQUI = Path(__file__).resolve().parents[1] / P
sys.path.insert(0, str(AQUI))
from baixar import baixar, CACHE  # noqa: E402


def ler(t):
    s = html.unescape(re.sub(r'<[^>]+>', '|', t))
    tok = [re.sub(r'\s+', ' ', x).strip() for x in s.split('|')]
    tok = [x for x in tok if x]
    jogos, data, fase = [], None, ''
    for i, x in enumerate(tok):
        m = re.match(r'(\d\d/\d\d/\d{4})', x)
        if m:
            data = m[1]; continue
        if re.fullmatch(r'[A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9ºª ]{6,}', x) and not re.search(r'\d', x):
            fase = x
        if re.fullmatch(r'\d+\s*x\s*\d+', x) and i > 0 and i + 1 < len(tok):
            m_, v_ = tok[i - 1], tok[i + 1]
            if re.match(r'\d\dh\d\d', m_) or len(m_) > 30:
                continue
            jogos.append({'fase': fase, 'data': data, 'mandante': m_, 'placar': x.replace(' ', ''), 'visitante': v_})
    return jogos


idx = next(CACHE.glob(f'www.bolanaarea.com_estaduais_{uf}.htm_*'))
anos = sorted(set(re.findall(r'estaduais_%s_(\d{4})\.htm' % uf, idx.read_text(encoding='cp1252', errors='replace'))))
saida = {}
for ano in anos:
    url = f'https://www.bolanaarea.com/estaduais_{uf}_{ano}.htm'
    a, st = baixar(url)
    if not a:
        print('falhou', url, st); continue
    j = ler(a.read_bytes().decode('cp1252', errors='replace'))
    saida[ano] = {'url': url, 'jogos': j}
    print(ano, st, len(j), flush=True)
(AQUI / 'bola_jogos.json').write_text(json.dumps(saida, ensure_ascii=False, indent=0), encoding='utf-8')
