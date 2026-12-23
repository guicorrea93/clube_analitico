"""Revisão BRMA1/BRSE1 (23/12/2026): campeão e vice de cada edição do pacote contra fontes que a coleta NÃO usou
(Wikipédia en, campeoesdofutebol.com.br e, no Maranhense, o almanaque da Bola n@ Área; o resumo do Futebol Nacional,
que a coleta usou como 3ª lista, entra só para conferir). Só leitura.
Uso (raiz): python -I revisao/BRMA1/podio_fontes.py bra-ma-1|bra-se-1  -> imprime a tabela e grava
revisao/<PREFIXO>/podio_fontes.txt"""
import csv, glob, html, json, re, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
RAIZ = Path(__file__).resolve().parents[2]
SLUG = sys.argv[1] if len(sys.argv) > 1 else 'bra-ma-1'
PRE = {'bra-ma-1': 'BRMA1', 'bra-se-1': 'BRSE1'}[SLUG]
UF = SLUG[4:6]
CACHE = RAIZ / 'data' / 'cache' / 'revisao' / PRE


def arq(padrao):
    a = glob.glob(str(CACHE / padrao))
    return Path(a[0]) if a else None


def tira(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\((aracaju|maruim|sao luis|lagarto|itabaianinha|itabaiana|estancia|propria|laranjeiras|bacabal|imperatriz)\)', '', s)
    s = re.sub(r'-(ma|se)\b', '', s)
    s = re.sub(r'\b(sc|ec|fc|ac|ad|se|sport club|esporte clube|futebol clube|atletico clube|associacao desportiva|clube)\b', ' ', s)
    return re.sub(r'[^a-z]', '', s)


# nome da fonte (já "tirado") -> nome do pacote (já "tirado"), quando a grafia difere de verdade
ALIAS = {
    'bra-ma-1': {'fac': 'footballathletic', 'facfootballathletic': 'footballathletic', 'footballathletic': 'footballathletic',
                 'sirio': 'sirio', 'tupan': 'tupan', 'vascodagama': 'vascodagama', 'fenix': 'fenix',
                 'sampaiocorrea': 'sampaiocorrea', 'motoclub': 'motoclub', 'motoclubdesaoluis': 'motoclub',
                 'maranhao': 'maranhao', 'santaquiteria': 'luminense', 'jvlideral': 'jvlideral', 'cordino': 'cordino'},
    'bra-se-1': {'olimpico': 'olimpico', 'ipiranga': 'ypiranga', 'ypiranga': 'ypiranga'},
}


def wiki_en():
    a = arq('en.wikipedia.org_*')
    if not a:
        return {}
    w = json.loads(a.read_text(encoding='utf-8'))['parse']['wikitext']['*']
    out = {}
    for bloco in w.split('\n|-'):
        cel = [c.strip() for c in re.split(r'\n\||\|\|', '\n' + bloco.strip()) if c.strip()]
        if not cel or not re.match(r'^\d{4}', cel[0]):
            continue
        ano = cel[0][:4]
        def nome(c):
            c = re.sub(r'\{\{[^}]*\}\}', '', c)
            c = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', c)
            c = re.sub(r"''+", '', c)
            c = re.sub(r'\(\d+\)', '', c)
            c = re.sub(r'<[^>]+>.*?</[^>]+>|<[^>]+/>', '', c)
            return re.sub(r'^.*\|', '', c).strip()
        camp = nome(cel[1]) if len(cel) > 1 else ''
        vice = nome(cel[2]) if len(cel) > 2 else ''
        out[ano] = (camp, vice)
    return out


def cdf():
    a = arq('www.campeoesdofutebol.com.br_%s.html_*' % {'ma': 'maranhao', 'se': 'sergipe'}[UF])
    t = a.read_text(encoding='utf-8', errors='replace')
    s = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '|', t)))
    tok = [x.strip() for x in s.split('|') if x.strip()]
    out = {}
    for i, x in enumerate(tok):
        m = re.fullmatch(r'(\d{4})( e (\d{4}))?', x)
        if m and i + 2 < len(tok) and not re.fullmatch(r'\d{4}.*', tok[i + 1]):
            if m[1] not in out:
                out[m[1]] = (tok[i + 1], tok[i + 2] if not re.fullmatch(r'\d{4}( e \d{4})?', tok[i + 2]) else '')
    return out


def bola():
    a = arq('www.bolanaarea.com_estaduais_%s_ranking.htm_*' % UF)
    if not a:
        return {}
    t = a.read_text(encoding='cp1252', errors='replace')
    s = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '|', t)))
    tok = [x.strip() for x in s.split('|') if x.strip()]
    out = {}
    for i, x in enumerate(tok):
        if re.fullmatch(r'(19|20)\d\d', x) and i + 2 < len(tok) and x not in out:
            out[x] = (tok[i + 1], tok[i + 2])
    return out


def fn():
    a = RAIZ / 'revisao' / PRE / 'fn_resumo.json'
    if not a.exists():
        return {}
    out = {}
    for r in json.loads(a.read_text(encoding='utf-8')):
        if r['competicao'] in ('Campeonato Maranhense', 'Campeonato Sergipano') and r['temporada'][:4].isdigit():
            # 1927-1929 têm duas linhas ("1927 (FMS)" e "1927 (AMEA)"): vale a que tem campeão
            if r['temporada'][:4] not in out or out[r['temporada'][:4]][0] in ('', '-'):
                out[r['temporada'][:4]] = (r['campeao'], r['vice'])
    return out


def main():
    eds = list(csv.DictReader(open(RAIZ / 'data' / 'coleta' / SLUG / 'pacote' / 'edicoes.csv', encoding='utf-8')))
    fontes = {'en': wiki_en(), 'cdf': cdf(), 'bola': bola(), 'fn': fn()}
    al = ALIAS[SLUG]
    def k(s):
        x = tira(s)
        return al.get(x, x)
    linhas, cont = [], {}
    for e in eds:
        t = e['temporada']
        pc, pv, cc = k(e['campeao']), k(e['vice']), k(e['co_campeao'])
        lin = [t, e['campeao'] + (' / ' + e['co_campeao'] if e['co_campeao'] else ''), e['vice'] or '-']
        marcas = []
        for nf, f in fontes.items():
            if t not in f:
                lin.append('%s: (sem)' % nf); continue
            c, v = f[t]
            kc, kv = k(c), k(v)
            okc = kc and (kc == pc or kc == cc or (len(kc) > 4 and (kc in pc or pc in kc)))
            okv = (not kv or kv in ('', 'nao', 'naohouve')) or kv == pv or (pv and len(kv) > 4 and (kv in pv or pv in kv))
            cont.setdefault(nf, [0, 0, 0, 0])
            cont[nf][0] += 1; cont[nf][1] += bool(okc)
            if kv and pv:
                cont[nf][2] += 1; cont[nf][3] += bool(okv)
            if not okc:
                marcas.append('CAMPEÃO≠' + nf)
            if kv and not okv:
                marcas.append('vice≠' + nf)
            if kv and not pv:
                marcas.append('pacote sem vice; ' + nf + ' dá')
            lin.append('%s: %s / %s' % (nf, c, v or '-'))
        linhas.append('\t'.join(lin + [' '.join(marcas)]))
    saida = '\n'.join(linhas) + '\n\n' + '\n'.join(
        '%s: campeão %d de %d; vice %d de %d (onde as duas têm vice)' % (nf, c[1], c[0], c[3], c[2]) for nf, c in cont.items())
    (RAIZ / 'revisao' / PRE / 'podio_fontes.txt').write_text(saida, encoding='utf-8')
    print(saida)


if __name__ == '__main__':
    main()
