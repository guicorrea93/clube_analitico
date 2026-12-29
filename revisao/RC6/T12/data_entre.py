"""RC6/T12 (de RC6/T11/data_entre.py): RC5-382. No banco (só leitura), as partidas sem data com placar e 'data entre ' na
observação: o trecho que a regra de a46affd3 (gerar_dashboard_v2.data_entre) pega, se termina numa data (dd/mm[/aaaa]),
se tem palavra depois da 2ª data, e se casa a 1ª regex (a do formato '1 e 2/04'); nas competições do seletor, a dica
'Sem data: entre ...' de painel/dados (EDS.dn) de REF. Amostra de 30 ao acaso (semente 12). Só leitura.
Uso: python -I -X utf8 revisao/RC6/T12/data_entre.py REF > SAIDA/data_entre.txt"""
import sqlite3, re, sys, json, subprocess, random, collections
REF = sys.argv[1]
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
R1 = r"data entre (\d\d?(?:/\d\d?)?(?:/\d{2,4})? e \d\d?/\d\d?(?:/\d{2,4})?)"; R2 = r"data entre ([^;()]+)"
rows = db.execute("""SELECT c.slug, e.temporada, p.partida_id, p.observacao FROM partida p JOIN edicao e USING (edicao_id)
                     JOIN competicao c USING (competicao_id) WHERE p.data IS NULL AND p.gols_mandante IS NOT NULL AND p.observacao LIKE '%data entre %'""").fetchall()
conta = collections.Counter(); ruins = []
for slug, t, pid, obs in rows:
    m1 = re.search(R1, obs); m = m1 or re.search(R2, obs); x = m.group(1).strip() if m else None
    fim = bool(x and re.search(r"\d\d?/\d\d?(/\d{2,4})?$", x))
    conta['R1' if m1 else ('R2' if m else 'nada')] += 1; conta['termina_em_data' if fim else 'NAO_termina_em_data'] += 1
    if not fim: ruins.append((slug, t, x, obs[:200]))
print(len(rows), 'partidas', dict(conta)); [print('NAO-DATA', *r, sep='\t') for r in ruins[:40]]
idx = subprocess.run(['git', 'show', f'{REF}:painel/index.html'], capture_output=True).stdout.decode('utf-8')
sel = set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx))
dn = collections.Counter(); ruim_dn = []
for s in sorted(sel):
    js = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8')
    for d in re.findall(r'"Sem data: entre ([^"]*)"', js):
        dn[s] += 1
        if not re.fullmatch(r"\d\d?(/\d\d?)?(/\d{2,4})? e \d\d?/\d\d?(/\d{2,4})?", d): ruim_dn.append((s, d))
print('dicas no painel:', sum(dn.values()), 'em', len(dn), 'competições;', 'fora do formato "d[/m[/a]] e d/m[/a]":', len(ruim_dn))
[print('DICA-FORA', *r, sep='\t') for r in ruim_dn[:40]]
random.seed(12)
for slug, t, pid, obs in random.sample(rows, 30):
    m = re.search(R1, obs) or re.search(R2, obs)
    print('AMOSTRA', slug, t, pid, 'dica: Sem data: entre ' + m.group(1).strip(), '| obs: ' + obs[:220], sep='\t')
