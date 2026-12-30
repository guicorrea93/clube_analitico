"""D-271: para cada parte nova (não existia na base) acha a linha da lista do mesmo nome e confere a sobreposição de anos."""
import sys, re, os, csv; sys.path.insert(0, os.path.dirname(__file__)); import inv
n = inv.comp(inv.NOVO); b = inv.comp(inv.BASE); o = inv.ordem(inv.NOVO)
B = {r['id'] for r in b}; O = {r['id']: r for r in o}; N = {r['id']: r for r in n}
confs = sys.argv[1:]
def ano(x):
    try: return int(x)
    except: return None
def pac(slug):
    p = os.path.join(inv.REPO, 'data', 'coleta', slug, 'pacote', 'edicoes.csv')
    if not os.path.exists(p): return None
    return [(int(r['ano_inicio']), r['nome_oficial']) for r in csv.DictReader(open(p, encoding='utf-8')) if r['ano_inicio'].isdigit()]
for r in n:
    if not r['parte_de'] or r['id'] in B: continue
    m = re.match(r'(.*) \((\d{4})(?:-(\d{4}))?\)$', r['nome'])
    if not m: continue
    base_id = re.sub(r'-\d{4}(-\d{4})?$', '', r['id'])
    lista = O.get(base_id)
    conf = lista['conf'] if lista else (O.get(r['parte_de'], {}).get('conf', '?'))
    if confs and conf not in confs: continue
    pi, pf = int(m.group(2)), int(m.group(3) or m.group(2))
    flag = ''
    if lista:
        li, lf = ano(lista['inicio']), (9999 if lista['fim'] == 'atual' else ano(lista['fim']))
        if li is None or lf is None or not (lf < pi or li > pf): flag = 'SOBREPOE'
        txt = f"lista {lista['inicio']}-{lista['fim']} cam {lista['camada']} marca '{lista['marca']}'"
    else:
        txt = 'SEM LINHA NA LISTA com o id base'
        flag = 'SEMLISTA'
    pk = pac(r['slug']) if r['slug'] else None
    pkt = ''
    if pk is not None:
        anos = [a for a, _ in pk if pi <= a <= pf]
        pkt = f"pacote {r['slug']}: {len(anos)} ed. em {pi}-{pf} (pacote {min(a for a,_ in pk)}-{max(a for a,_ in pk)})"
    else: pkt = f"slug '{r['slug']}' sem pacote" if r['slug'] else 'SEM SLUG'
    print(f"{flag:9}|{conf}|{r['id']} parte_de {r['parte_de']} | {txt} | {pkt}")
