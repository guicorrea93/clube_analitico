"""Campeão e vice de cada edição do pacote contra a Bola n@ Área (ranking), a Wikipédia en e pt (listas) e, no
Tocantinense, a lista da FTF (notícia de 22/01/2022, cópia do Internet Archive). Imprime só as edições em que alguma
fonte diverge do pacote (nomes comparados sem acento, sem UF e com os apelidos abaixo).
Uso (raiz): python -I revisao/BRES1/podio.py <slug> > SCRATCH/RC6/<PREFIXO>/podio.txt"""
import glob, gzip, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from comum import pacote, cache, ch, texto, bola_ranking, wiki_tabela

SLUG = sys.argv[1]
APELIDO = {  # nome normalizado da fonte -> nome normalizado do pacote
    'bra-es-1': {'riobrancovitoria': 'riobranco', 'riobrancovendanovadoimigrante': 'riobrancodevendanova',
                 'riobrancovendanova': 'riobrancodevendanova', 'riobrancovn': 'riobrancodevendanova',
                 'linharesec': 'linharesec', 'linharesfc': 'linharesfc', 'linhares': 'linharesec',
                 'espiritosanto': 'espiritosantofc', 'atleticoitapemirim': 'atitapemirim',
                 'novavenecia': 'novaveneciafc', 'comercialmuqui': 'comercialdemuqui', 'comercial': 'comercialdealegre',
                 'desportivaferroviaria': 'desportiva', 'americano': 'americano', 'cteclatina': 'ctecolatina',
                 'santoantonio': 'santoantonio', 'caxias': 'caxias', 'uniaocolatinense': 'uniaocolatinense'},
    'bra-to-1': {'uniaoaraguainense': 'uniaoatletico', 'uniao': 'uniaoatletico', 'tocantinsdemiracema': 'tocantinsmiracema',
                 'tocantinsec': 'tocantinsmiracema', 'tocantins': 'tocantinsmiracema', 'tocantinsdepalmas': 'tocantins',
                 'capital': 'capitalfc', 'sparta': 'sparta', 'alvorada': 'alvorada', 'tocantinopolisesporteclube': 'tocantinopolis',
                 'intercapdeparaiso': 'intercap', 'tocantinopolis': 'tocantinopolis', 'tocantinoplis': 'tocantinopolis'},
    'bra-ap-1': {'panair': 'macapa', 'panairatualmacapa': 'macapa', 'guarani': 'guarany', 'juventus': 'juventus',
                 'ceaclube': 'ceaclube', 'cea': 'ceaclube'},
}[SLUG]


def n(s):
    s = re.sub(r'\(([^)]*)\)', lambda m: m[1] if SLUG == 'bra-es-1' and 'Venda Nova' in m[1] else '', s or '')
    s = re.sub(r'border\|\S*|<br ?/?>|<small>.*?</small>', '', s)
    x = ch(s)
    return APELIDO.get(x, x)


def vazio(s):
    return not s or re.fullmatch(r'[-?.\s]*|n[aã]o houve.*|sem informa.*|\(\d\)|desconhecido', s.strip(), re.I)


def ftf():
    fs = glob.glob(os.path.join(cache(SLUG), 'web.archive*ftf*'))
    if not fs:
        return {}
    b = open(fs[0], 'rb').read()
    t = texto(gzip.decompress(b).decode('utf-8', 'replace') if b[:2] == b'\x1f\x8b' else b.decode('utf-8', 'replace'))
    return {m[1]: (m[2].strip(), m[3].strip()) for m in
            re.finditer(r'(\d{4}) Campeão ?: ?(.*?) Vice-campeão: (.*?)(?= \d{4} Campeão| Comentar)', t)}


fontes = {'bola': bola_ranking(SLUG)}
for f in glob.glob(os.path.join(cache(SLUG), '*wikipedia*')):
    w = wiki_tabela(f)
    if len(w) > 20:
        def limpa(v):
            v = [re.sub(r'^/>\s*', '', x).strip() for x in v]
            v = [x for x in v if not re.fullmatch(r'[\d–\-\s()pen]+|Pontos|\d+', x)]
            return (v[0] if v else '', v[1] if len(v) > 1 else '')
        fontes[('en' if f.split(os.sep)[-1].startswith('en.') else 'pt')] = {k: limpa(v) for k, v in w.items()}
if SLUG == 'bra-to-1':
    fontes['ftf'] = ftf()
print('fontes:', {k: len(v) for k, v in fontes.items()})
cont = {'camp_ok': 0, 'camp_dif': 0, 'vice_ok': 0, 'vice_dif': 0, 'vice_falta_pacote': 0}
for e in pacote(SLUG, 'edicoes.csv'):
    t = e['temporada']
    linha, dif = [], False
    for k, d in fontes.items():
        c, v = d.get(t, ('', ''))
        if vazio(c):
            continue
        okc = n(c) == n(e['campeao']) or n(c) == n(e['co_campeao'])
        cont['camp_ok' if okc else 'camp_dif'] += 1
        okv = None
        if not vazio(v):
            if not e['vice']:
                cont['vice_falta_pacote'] += 1
                okv = False
            else:
                okv = n(v) == n(e['vice'])
                cont['vice_ok' if okv else 'vice_dif'] += 1
        if not okc or okv is False:
            dif = True
        linha.append('%s=%s|%s%s' % (k, c, v, '' if okc and okv is not False else ' <<'))
    if dif:
        print('%s pacote %s | %s   ::  %s' % (t, e['campeao'], e['vice'] or '(sem vice)', ' ;; '.join(linha)))
print(cont)
