"""Revisão SKN1/BER1/BRB1 (24/12/2026): notas de várias linhas da página da RSSSF que não chegaram inteiras à observação
do jogo (o 56be6d25 diz juntar "nota de várias linhas recuadas"). Para cada jogo do pacote, olha as linhas da página logo
abaixo da linha do jogo (fonte_id rsssf:<página>:<linha>, numeração de rsssf_concacaf.texto): se uma nota que não é lista de
autores abre "[" e o fecho "]" está numa linha de baixo, confere se o texto das linhas de baixo está na observação.
Só leitura. Uso (raiz): python -I revisao/SKN1/cc_notas.py <slug>"""
import csv, html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
S = sys.argv[1]
pag = {}


def texto(caminho):
    """Cópia de coleta/comum-concacaf/rsssf_concacaf.texto (mesma numeração de linhas do fonte_id)."""
    b = open(caminho, 'rb').read()
    try:
        t = b.decode('utf-16') if b[:2] in (b'\xff\xfe', b'\xfe\xff') else b.decode('utf-8')
    except UnicodeDecodeError:
        t = b.decode('cp1252', 'ignore')
    t = re.sub(r'<br\s*/?>', '\n', t, flags=re.I)
    t = re.sub(r'</?(p|h\d|tr|div)\b[^>]*>', '\n', t, flags=re.I)
    t = html.unescape(re.sub(r'<[^>]+>', '', t)).replace('\xa0', ' ').replace('\r\n', '\n').replace('\r', '\n')
    return [l.expandtabs(8).rstrip() for l in t.split('\n')]


def linhas(p):
    if p not in pag:
        pag[p] = texto(f'data/coleta/{S}/rsssf/{p}.html')
    return pag[p]


AUT = re.compile(r"^\s*\[?[A-Z][\w'.-]+(?: [\w'.-]+)* \d+")   # lista de autores ("[Nome 12, ...")
n = ruim = 0
for j in csv.DictReader(open(f'data/coleta/{S}/pacote/partidas.csv', encoding='utf-8')):
    m = re.fullmatch(r'rsssf:([^:]+):(\d+)', j['fonte_id'])
    if not m:
        continue
    L = linhas(m.group(1)); i = int(m.group(2))
    if i >= len(L):
        continue
    bloco = [L[i]]
    k = i + 1
    abre = L[i].count('[') - L[i].count(']')
    if abre <= 0 and k < len(L) and re.match(r'\s+\[', L[k]):
        bloco.append(L[k]); abre = L[k].count('[') - L[k].count(']'); k += 1
    while abre > 0 and k < len(L) and k < i + 8:
        bloco.append(L[k]); abre += L[k].count('[') - L[k].count(']'); k += 1
    if len(bloco) < 2:
        continue
    resto = ' '.join(x.strip() for x in bloco[1:])
    if AUT.match(resto) and not re.search(r'abandon|award|replay|protest|suspend|forfeit|walk|not played|postpon|ineligible', resto, re.I):
        continue   # só autores
    n += 1
    palavras = re.findall(r"[A-Za-z]{4,}", resto)[-3:]
    obs = j['observacao']
    if palavras and not all(w in obs for w in palavras):
        ruim += 1
        print(f"{j['temporada']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} [{j['fonte_id']}]\n   página: {' / '.join(x.strip() for x in bloco)}\n   obs: {obs}")
print('jogos com nota (não autores) de várias linhas:', n, '| incompletas na observação:', ruim)
