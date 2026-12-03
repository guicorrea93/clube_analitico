"""Rebaixados do pacote x campo 'relegated' da caixa de resumo da Wikipédia (en), temporada a temporada.
Lê os artigos que a coleta já guardou (data/coleta/<slug>/wikipedia/), só leitura."""
import sys, os, re, glob, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from carregar import pacote, RAIZ


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z]', '', s)


def infobox_relegated(w):
    m = re.search(r'\|\s*relegated\s*=(.*?)(?=\|\s*[a-z][a-z_0-9 ]*=)', w, flags=re.S)
    if not m:
        return None
    txt = m.group(1)
    txt = re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>', '', txt, flags=re.S)
    alvos = re.findall(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', txt)
    nomes = [b or a for a, b in alvos]
    limpo = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', txt)
    limpo = re.sub(r'<[^>]+>|\{\{[^{}]*\}\}', ' ', limpo)
    return nomes, re.sub(r'\s+', ' ', limpo).strip()


def main(slug):
    cl = pacote(slug, 'classificacao_final')
    reb = {}
    for r in cl:
        if r['situacao'] == 'rebaixado':
            reb.setdefault(r['temporada'], []).append(r['clube'])
    clubes = {r['clube'] for r in cl}
    pasta = os.path.join(RAIZ, 'data', 'coleta', slug, 'wikipedia')
    arts = {}
    for f in glob.glob(os.path.join(pasta, '*.wiki')):
        b = os.path.basename(f)
        m = re.match(r'(\d{4})(?:[–-](\d{2,4}))?', b)
        if not m:
            continue
        a = int(m.group(1))
        t = f'{a}/{str(a + 1)[-2:]}' if m.group(2) else str(a)
        arts.setdefault(t, []).append(f)
    temps = sorted({r['temporada'] for r in cl})
    for t in temps:
        if t not in arts:
            continue
        w = open(arts[t][0], encoding='utf-8').read()
        r = infobox_relegated(w)
        if r is None:
            continue
        nomes, limpo = r
        p = reb.get(t, [])
        # casa pelo começo do nome normalizado
        def casa(n):
            k = norm(n)
            for c in clubes:
                kc = norm(c)
                if kc[:5] and (kc[:6] in k or k[:6] in kc):
                    return c
            return n
        wl = sorted({casa(n) for n in nomes})
        if sorted(p) != wl:
            print(f'{t}\tpacote={sorted(p)}\twiki={wl}\t[{limpo[:160]}]')


if __name__ == '__main__':
    main(sys.argv[1])
