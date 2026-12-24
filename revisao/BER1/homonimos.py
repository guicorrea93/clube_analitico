"""Revisão BER1 (24/12/2026): cada um dos 34 clubes do pacote da ber-1 (nome de exibição e cada grafia de nomes_fonte) contra
o banco inteiro (db/futebol.db, só leitura): nome igual (sem caixa e sem acento) em clube.nome ou clube_nome.nome, e nomes
parecidos (a palavra principal sem "FC/SC/CC", ex.: "Wolves", "Rangers", "Zebras"). Uso (raiz): python -I revisao/BER1/homonimos.py"""
import csv, re, sqlite3, sys, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
c = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
def k(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9 ]', '', s).strip()
banco = {}
for cid, nome, pais in c.execute('select c.clube_id, c.nome, p.codigo from clube c left join pais p on p.pais_id=c.pais_id'):
    banco[cid] = (nome, pais)
alias = {}
for cid, nome in c.execute('select clube_id, nome from clube_nome'):
    alias.setdefault(k(nome), set()).add(cid)
por_nome = {}
for cid, (nome, pais) in banco.items():
    por_nome.setdefault(k(nome), set()).add(cid)
comps = {}
for cid, slug in c.execute('select distinct p.mandante_id, co.slug from partida p join edicao e on e.edicao_id=p.edicao_id join competicao co on co.competicao_id=e.competicao_id'):
    comps.setdefault(cid, set()).add(slug)
STOP = {'fc', 'sc', 'cc', 'club', 'the', 'st', 'saint', 'de', 'da', 'united', 'community', 'social', 'mens', 'young', 'sports', 'rc', 'cf'}
for r in csv.DictReader(open('data/coleta/ber-1/pacote/clubes.csv', encoding='utf-8')):
    nomes = {r['clube']} | {nf.split(':')[1] for nf in r['nomes_fonte'].split('|') if ':' in nf}
    exatos = set()
    for n in nomes:
        exatos |= por_nome.get(k(n), set()) | alias.get(k(n), set())
    print(f"== {r['clube']}  (grafias: {sorted(nomes)})")
    for cid in sorted(exatos):
        print(f"   NOME IGUAL: {banco[cid][0]} [{banco[cid][1]}] id {cid} em {sorted(comps.get(cid, []))[:6]}")
    palavras = {w for n in nomes for w in k(n).split() if w not in STOP and len(w) > 3}
    for w in sorted(palavras):
        perto = [cid for cid, (nome, pais) in banco.items() if w in k(nome).split() and cid not in exatos]
        if perto and len(perto) <= 12:
            print(f"   palavra '{w}': " + '; '.join(f"{banco[x][0]} [{banco[x][1]}]" for x in perto))
        elif perto:
            print(f"   palavra '{w}': {len(perto)} clubes no banco (ex.: " + '; '.join(f"{banco[x][0]} [{banco[x][1]}]" for x in perto[:5]) + ')')
