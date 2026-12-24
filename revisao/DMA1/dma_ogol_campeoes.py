"""Revisão DMA1 (24/12/2026): campeão de cada edição pelo ogol (o nome depois de "Campeão" e antes de "Escale a sua equipe" na
página principal da edição, https://www.ogol.com.br/edicao/-/<id>, baixada pela revisão em data/cache/revisao/DMA1/ogol_ed_<id>.html;
lista das edições: data/cache/ogol-dma-1/edicoes.json, da coleta) x campeão do pacote, com os candidatos de temporada (o rótulo
do ogol é deslocado: "1964/65" etc.). Só leitura. Uso (raiz): python -I revisao/DMA1/dma_ogol_campeoes.py"""
import csv, html, json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/dma-1/pacote/'
ed = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
lista = json.load(open('data/cache/ogol-dma-1/edicoes.json', encoding='utf-8'))
for x in sorted(lista, key=lambda x: x['ano_inicio']):
    f = f"data/cache/revisao/DMA1/ogol_ed_{x['id']}.html"
    if not os.path.exists(f):
        print(x['nome'], '| (não baixada)'); continue
    b = open(f, 'rb').read()
    try:
        t = b.decode('utf-8')
    except UnicodeDecodeError:
        t = b.decode('latin-1')
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
    s = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
    m = re.search(r'Campe\S{1,3}o (.{2,80}?) Escale a sua equipe', s)
    camp = m.group(1).strip() if m else '?'
    jogos = 'com tabela' if 'ver classifica' in s else ''
    a = x['ano_inicio']
    cands = [k for k, r in ed.items() if int(r['ano_inicio']) in (a, a + 1) or int(r['ano_fim']) in (a, a + 1)]
    pk = '; '.join(f"{k}: {ed[k]['campeao'] or '-'}" + (f" / co {ed[k]['co_campeao']}" if ed[k]['co_campeao'] else '') for k in sorted(cands))
    print(f"{x['nome']} ({x['id']}) | ogol: {camp} {jogos} | pacote: {pk}")
