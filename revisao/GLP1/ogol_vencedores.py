"""Revisão GLP1 (24/12/2026; cópia de revisao/LCA1/ogol_vencedores.py): campeão de cada edição pelo ogol (o nome que a página de calendário da edição mostra
entre "Playmakers (todas as equipes)" e "Todos os jogos"), nas páginas que a coleta baixou em data/cache/ogol-glp-1/
(e não usou para os campeões). Só leitura. Uso (raiz): python -I revisao/GLP1/ogol_vencedores.py"""
import csv, glob, html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
P = 'data/coleta/glp-1/pacote/'
ed = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
por_ano = {}
for f in sorted(glob.glob('data/cache/ogol-glp-1/calendario_*_p1.html')):
    ano = re.search(r'calendario_(\d{4})_', f).group(1)
    t = open(f, encoding='utf-8', errors='replace').read()
    s = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
    s = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
    m = re.search(r'Playmakers \(todas as equipes\)(.*?)Todos os jogos', s)
    por_ano[ano] = m.group(1).strip() if m else '?'
for ano, v in sorted(por_ano.items()):
    cands = [t for t in ed if t.startswith(ano) or (len(t) == 7 and t[:2] + t[5:] == ano)]
    pk = '; '.join(f"{t}: {ed[t]['campeao'] or '-'}" for t in cands)
    print(ano, '| ogol:', v or '(vazio)', '| pacote:', pk or '(sem edição)')
