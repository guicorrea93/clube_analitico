"""NZ: tabela da fase de liga na Wikipédia en (Sports table, win_/draw_/loss_/gf_/ga_) x tabelas_publicadas do pacote (RSSSF).
python -I revisao/OCE/nzl_wiki_tabelas.py"""
import csv, re, glob, os, unicodedata
def nk(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z]', '', s)
tab = {}
for r in csv.DictReader(open('data/coleta/nzl-1/pacote/tabelas_publicadas.csv', encoding='utf-8')):
    tab.setdefault(r['temporada'], []).append(r)
tot = ok = 0; difs = []
for f in sorted(glob.glob('data/coleta/nzl-1/wikipedia/*.wiki')):
    t = os.path.basename(f)[:-5].replace('-', '/')
    if t not in tab: continue
    w = open(f, encoding='utf-8').read()
    # só o primeiro Sports table (fase de liga / nacional)
    blocos = re.split(r'\{\{#invoke:\s*[Ss]ports table', w)[1:]
    if not blocos: continue
    for b in blocos[:1]:
        nomes = dict(re.findall(r'\|\s*name_(\w+)\s*=\s*([^|\n]+)', b))
        for code in re.findall(r'\|\s*win_(\w+)\s*=', b):
            def g(k):
                m = re.search(r'\|\s*' + k + '_' + code + r'\s*=\s*(-?\d+)', b); return int(m.group(1)) if m else None
            v, e, d, gf, ga = g('win'), g('draw'), g('loss'), g('gf'), g('ga')
            nome = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', nomes.get(code, code)).strip()
            # casa com a tabela do pacote (qualquer fase da temporada)
            cands = [r for r in tab[t] if nk(r['nome_fonte']).startswith(nk(nome)[:6]) or nk(nome).startswith(nk(r['nome_fonte'])[:6]) or nk(r['clube'])[:6] == nk(nome)[:6]]
            if not cands: difs.append((t, nome, 'sem par no pacote')); continue
            tot += 1
            alvo = (v, e, d, gf, ga)
            if any((int(r['vitorias']), int(r['empates']), int(r['derrotas']), int(r['gols_pro']), int(r['gols_contra'])) == alvo for r in cands):
                ok += 1
            else:
                r = cands[0]
                difs.append((t, nome, f"wiki {alvo} x pacote {(r['vitorias'], r['empates'], r['derrotas'], r['gols_pro'], r['gols_contra'])} ({r['fase']} {r['grupo']})"))
print('linhas casadas', tot, 'iguais', ok)
for d in difs: print(*d, sep=' | ')
