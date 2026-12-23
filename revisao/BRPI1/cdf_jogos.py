"""Revisão BRPI1/BRAC1 (23/12/2026): lê os jogos das páginas de edição do Campeões do Futebol (cache) no formato do
comparar_jogos.py ("dd/mm/aaaa" numa linha e "CLUBE NxM CLUBE" nas seguintes). Só leitura.
Uso (raiz): python -I revisao/BRPI1/cdf_jogos.py <P> <saída> <ano>=<padrão do arquivo> [...]"""
import html, json, re, sys
from glob import glob
P, out = sys.argv[1], sys.argv[2]
d = {}
for arg in sys.argv[3:]:
    ano, pad = arg.split('=')
    f = glob(f'data/cache/revisao/{P}/www.campeoesdofutebol.com.br_{pad}*')[0]
    t = open(f, encoding='utf-8', errors='replace').read()
    t = re.sub(r'(?is)<(script|style).*?</\1>', ' ', t)
    t = re.sub(r'(?i)<br\s*/?>|</(p|tr|div|li|h\d|td)>', '\n', t)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    js, data, fase = [], None, ''
    for ln in t.splitlines():
        ln = re.sub(r'\s+', ' ', ln).strip()
        m = re.fullmatch(r'(\d\d/\d\d/\d{4}).*', ln)
        if m:
            data = m[1]; continue
        m = re.fullmatch(r'(\d\d/\d\d)\s*-\s*(.*)', ln)   # "10/06- PIAUÍ 0 x 0 RIVER" (dia/mês, ano da edição)
        if m:
            data = f'{m[1]}/{ano[:4]}'
            ln = m[2]
            if not ln:
                continue
        if re.search(r'(?i)turno|fase|final|jogo-extra|extra', ln) and len(ln) < 40 and not re.search(r'\d+x\d+', ln):
            fase = ln
        m = re.fullmatch(r"([A-Za-zÀ-ú0-9 .'\-]+?) (\d+) ?x ?(\d+) ([A-Za-zÀ-ú0-9 .'\-]+?)(?: \(.*\))?(?: \|)?", ln)
        if m and data:
            js.append({'fase': fase, 'data': data, 'mandante': m[1].title(), 'placar': f'{m[2]}-{m[3]}', 'visitante': m[4].title()})
    d[ano] = {'url': f, 'jogos': js}
    print(ano, len(js))
json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
