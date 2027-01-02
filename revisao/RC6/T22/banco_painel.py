"""RC6/T22 (02/01/2027; de RC6/T21, sem mudança de regra; REF 19c20a345). Antes: RC6/T21 (02/01/2027; de RC6/T20, sem mudança de regra). Antes: RC6/T20 (02/01/2027; de RC6/T19, sem mudança de regra). Antes: RC6/T19 (30/12/2026): banco (db/futebol.db, só leitura) x painel/dados/<slug>.js de REF, direto, por edição: campeão, vice,
3º (o 3º da classificação final quando o painel mostra um), nº de jogos com placar (j) e sem placar (sp), nº de edições.
Só leitura. Uso: python -I -X utf8 revisao/RC6/T20/banco_painel.py REF slug ..."""
import json, subprocess, sys, sqlite3, collections
REF = sys.argv[1]
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
nm = dict(db.execute('select clube_id, nome from clube'))
for s in sys.argv[2:]:
    t = subprocess.run(['git', 'show', f'{REF}:painel/dados/{s}.js'], capture_output=True).stdout.decode('utf-8'); P = json.loads(t[t.index('=') + 1:].strip().rstrip(';'))
    eds = {r[0]: r[1:] for r in db.execute('''select e.chave, e.campeao_id, e.vice_id, e.oficial, e.edicao_id from edicao e join competicao c using(competicao_id) where c.slug=?''', (s,))}
    jj = collections.Counter(); ss = collections.Counter()
    for ch, gm in db.execute('''select e.chave, p.gols_mandante from partida p join edicao e using(edicao_id) join competicao c using(competicao_id) where c.slug=?''', (s,)):
        (jj if gm is not None else ss)[ch] += 1
    dif = []; n3 = 0
    for i, e in enumerate(P['EDS']):
        ed = P['ED'][i]; b = eds.get(e['id'])
        if b is None: dif.append((e['id'], 'fora do banco')); continue
        c, v, of, eid = b
        if of == 0:
            if ed.get('campeao'): dif.append((e['id'], 'não oficial com campeão'))
        else:
            if (ed.get('campeao') or None) != nm.get(c): dif.append((e['id'], 'campeão', nm.get(c), ed.get('campeao')))
            if (ed.get('vice') or None) != (nm.get(v) if c else None): dif.append((e['id'], 'vice', nm.get(v), ed.get('vice')))
        if ed.get('terceiro'):
            n3 += 1
            r = db.execute('select clube_id from classificacao_final where edicao_id=? and posicao=3', (eid,)).fetchall()
            if ed['terceiro'] not in [nm[x] for (x,) in r]:
                r2 = [nm[x] for (x,) in db.execute('select clube_id from classificacao_final where edicao_id=? and posicao<=4 order by posicao', (eid,))]
                dif.append((e['id'], '3º', ed['terceiro'], 'banco pos3', [nm[x] for (x,) in r], 'pos<=4', r2))
        if e['j'] != jj[e['id']]: dif.append((e['id'], 'j', jj[e['id']], e['j']))
        if len(e.get('sp', [])) != ss[e['id']]: dif.append((e['id'], 'sp', ss[e['id']], len(e.get('sp', []))))
    so_banco = [k for k in eds if k not in {e['id'] for e in P['EDS']}]
    print(f"{s}: edições painel {len(P['EDS'])} banco {len(eds)} (só no banco: {so_banco[:6]}); jogos painel {sum(e['j'] for e in P['EDS'])} banco {sum(jj.values())}; 3º no painel {n3}; diferenças {len(dif)}")
    for d in dif[:12]: print('   ', d)
