"""Leituras comuns da 1ª revisão de bra-es-1, bra-to-1 e bra-ap-1 (23/12/2026): pacote (só leitura), Bola n@ Área
(campeões e vices), Wikipédia (listas). Usado pelos outros scripts de revisao/BRES1, BRTO1 e BRAP1."""
import csv, glob, html, json, os, re, sys, unicodedata

sys.stdout.reconfigure(encoding="utf-8")

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PREF = {'bra-es-1': 'BRES1', 'bra-to-1': 'BRTO1', 'bra-ap-1': 'BRAP1'}
UF = {'bra-es-1': 'es', 'bra-to-1': 'to', 'bra-ap-1': 'ap'}


def pacote(slug, arq):
    with open(os.path.join(RAIZ, 'data', 'coleta', slug, 'pacote', arq), encoding='utf-8') as f:
        return list(csv.DictReader(f))


def cache(slug):
    return os.path.join(RAIZ, 'data', 'cache', 'revisao', PREF[slug])


def ch(s):
    s = unicodedata.normalize('NFD', s or '').encode('ascii', 'ignore').decode().lower()
    s = re.sub(r'\(.*?\)|\[.*?\]', '', s)
    s = re.sub(r'-(es|to|ap)\b', '', s)
    return re.sub(r'[^a-z0-9]', '', s)


def texto(t):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'\s+', ' ', s).strip()


def bola_ranking(slug):
    f = glob.glob(os.path.join(cache(slug), 'www.bolanaarea.com_estaduais_%s_ranking*' % UF[slug]))[0]
    t = open(f, encoding='cp1252', errors='replace').read()
    out = {}
    for tr in re.split(r'<tr', t, flags=re.I)[1:]:
        tds = [texto(re.sub(r'^[^>]*>', '', x)) for x in re.split(r'<td', tr, flags=re.I)[1:]]
        tds = [x for x in tds if x and x != '.']
        if len(tds) >= 2 and re.fullmatch(r'\d{4}', tds[0]) and (len(tds) == 5 or not (len(tds) >= 4 and re.fullmatch(r'\d+', tds[-1]))):
            if tds[0] not in out:
                out[tds[0]] = (re.sub(r'\(\d\)$', '', tds[1]).strip(), (re.sub(r'\(\d\)$', '', tds[2]).strip() if len(tds) > 2 else ''))
    return out


def bola_artilheiros(slug):
    """Artilheiros da página de ranking da Bola: [(ano, jogador, clube, gols)] (linhas de 4 células com gols no fim; nas
    linhas de empate o ano vem vazio e herda o de cima)."""
    f = glob.glob(os.path.join(cache(slug), 'www.bolanaarea.com_estaduais_%s_ranking*' % UF[slug]))[0]
    t = open(f, encoding='cp1252', errors='replace').read()
    out, ano = [], None
    for tr in re.split(r'<tr', t, flags=re.I)[1:]:
        tds = [texto(re.sub(r'^[^>]*>', '', x)) for x in re.split(r'<td', tr, flags=re.I)[1:]]
        if len(tds) == 5 and re.fullmatch(r'\d{4}', tds[0]) and re.fullmatch(r'\d+', tds[4]):  # Amapá: ano, campeão, vice, artilheiro (clube), gols
            for nome in re.split(r',\s*|\s+e\s+(?=[A-ZÁÉÍÓÚ])', tds[3]):
                m = re.match(r'(.*?)\s*\(([^)]*)\)\s*$', nome)
                out.append((tds[0], m[1] if m else nome, m[2] if m else '', int(tds[4])))
            continue
        if len(tds) >= 4 and re.fullmatch(r'\d+', tds[-1] or 'x'):
            if re.fullmatch(r'\d{4}', tds[0]):
                ano = tds[0]
            elif tds[0]:
                continue
            out.append((ano, tds[-3], tds[-2], int(tds[-1])))
        elif len(tds) == 3 and ano and re.fullmatch(r'\d+', tds[-1] or 'x'):
            out.append((ano, tds[0], tds[1], int(tds[2])))
    return out


def wiki_tabela(arq):
    """Linhas de tabela wiki com um ano na 1ª ou 2ª célula: {ano: [células de texto depois do ano]} (a última vence)."""
    t = json.load(open(arq, encoding='utf-8'))['parse']['wikitext']['*']
    out = {}
    for row in t.split('|-'):
        r = re.sub(r'<ref.*?(</ref>|/>)', '', row, flags=re.S)
        cel = [c.strip() for c in re.split(r'\n\||\|\|', '\n' + r.strip()) if c.strip()]
        def txt(c):
            c = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', c)
            c = re.sub(r'\{\{(?:Futebol|Fb team|Fbaut|nowrap)[^|}]*\|?([^}]*)\}\}', r'\1', c, flags=re.I)
            c = re.sub(r'\{\{[^}]*\}\}', '', c)
            c = re.sub(r'^\s*(style|align|rowspan|colspan|bgcolor)[^|]*\|', '', c)
            return re.sub(r"\(\d+\)|'''?|\*", '', c).strip()
        cel = [re.sub(r'border\|\S*|<br ?/?>|<small>.*?</small>|\s+', ' ', txt(c)).strip() for c in cel]
        cel = [c for c in cel if not re.fullmatch(r'\d+\.ª|', c)]
        for i in range(min(2, len(cel))):
            m = re.fullmatch(r'(\d{4})(\s*\S*)?', cel[i])
            if m:
                if m[1] not in out and not any(c.startswith(('}', '{|', '=')) for c in cel[i + 1:i + 3]):
                    out[m[1]] = cel[i + 1:]
                break
    return out
