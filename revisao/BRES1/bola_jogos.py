"""Bola n@ Área: lê os jogos das edições baixadas (data, mandante, placar, visitante, fase) do Capixaba, Tocantinense e
Amapaense (2002 em diante, as que o site tem; leitor copiado de revisao/BRC/bola.py). Grava revisao/<PREFIXO>/bola_jogos.json
no formato {slug: {ano: {url, jogos}}}. Uso (raiz): python -I revisao/BRES1/bola_jogos.py <slug>"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import cache, UF, PREF, RAIZ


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
        if re.fullmatch(r'\d+\s*x\s*\d+', x) and i > 0 and i + 1 < len(tok):
            m_, v_ = tok[i - 1], tok[i + 1]
            if re.match(r'\d\dh\d\d', m_) or len(m_) > 30:
                continue
            jogos.append({'fase': fase, 'data': data, 'mandante': m_, 'placar': x.replace(' ', ''), 'visitante': v_, 'nota': ''})
    return jogos


if __name__ == '__main__':
    slug = sys.argv[1]
    uf = UF[slug]
    saida = {}
    for f in sorted(glob.glob(os.path.join(cache(slug), 'www.bolanaarea.com_estaduais_%s_2*' % uf))):
        ano = re.search(r'_%s_(\d{4})' % uf, f)[1]
        j = ler(open(f, 'rb').read().decode('cp1252', errors='replace'))
        saida[ano] = {'url': 'https://www.bolanaarea.com/estaduais_%s_%s.htm' % (uf, ano), 'jogos': j}
        print(slug, ano, len(j))
    json.dump({slug: saida}, open(os.path.join(RAIZ, 'revisao', PREF[slug], 'bola_jogos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
