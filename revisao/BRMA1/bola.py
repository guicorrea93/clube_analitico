"""Revisão BRMA1/BRSE1 (copiado de revisao/BRC/bola.py em 23/12/2026): baixa as edições do Maranhense e do Sergipano na
Bola n@ Área (as que o site tem) e lê os jogos. Grava revisao/<PREFIXO>/bola_jogos.json no formato do fn_jogos.json.
Uso: python -I revisao/BRMA1/bola.py"""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import os, importlib  # noqa: E402

AQUI = Path(__file__).resolve().parent
UFS = {'bra-ma-1': 'ma', 'bra-se-1': 'se'}
PRE = {'bra-ma-1': 'BRMA1', 'bra-se-1': 'BRSE1'}


def anos(uf):
    CACHE = AQUI.parents[1] / 'data' / 'cache' / 'revisao' / PRE['bra-%s-1' % uf]
    idx = next(CACHE.glob('www.bolanaarea.com_estaduais_%s.htm_*' % uf))
    t = idx.read_text(encoding='cp1252', errors='replace')
    return sorted(set(re.findall(r'estaduais_%s_(\d{4})\.htm' % uf, t)))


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
            jogos.append({'fase': fase, 'data': data, 'mandante': m_, 'placar': x.replace(' ', ''), 'visitante': v_, 'nota': ''})
    return jogos


def main():
    for slug, uf in UFS.items():
        saida = {}
        os.environ['CACHE_PREFIXO'] = PRE[slug]
        import baixar as bx
        importlib.reload(bx)
        baixar = bx.baixar
        for ano in anos(uf):
            url = 'https://www.bolanaarea.com/estaduais_%s_%s.htm' % (uf, ano)
            a, st = baixar(url)
            if not a:
                print('falhou', url, st); continue
            j = ler(a.read_bytes().decode('cp1252', errors='replace'))
            saida.setdefault(slug, {})[ano] = {'url': url, 'jogos': j}
            print(slug, ano, st, len(j), flush=True)
        (AQUI.parent / PRE[slug] / 'bola_jogos.json').write_text(json.dumps(saida, ensure_ascii=False, indent=0), encoding='utf-8')


if __name__ == '__main__':
    main()
