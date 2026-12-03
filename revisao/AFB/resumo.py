"""Resumo por edição: pacote x banco x painel (grupo AFB, só leitura)."""
import csv, json, sqlite3, sys, collections
SLUGS = sys.argv[1:] or ['rsa-1', 'nga-1', 'gha-1', 'cmr-1']
db = sqlite3.connect('file:db/futebol.db?mode=ro', uri=True)
def painel(slug):
    s = open(f'painel/dados/{slug}.js', encoding='utf-8').read()
    return json.loads(s[s.index('=') + 1:].strip().rstrip(';'))
for slug in SLUGS:
    P = f'data/coleta/{slug}/pacote/'
    ed = list(csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8')))
    pa = list(csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')))
    cl = list(csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')))
    cb = list(csv.DictReader(open(P + 'clubes.csv', encoding='utf-8')))
    cid = db.execute('select competicao_id from competicao where slug=?', (slug,)).fetchone()[0]
    ned = db.execute('select count(*) from edicao where competicao_id=?', (cid,)).fetchone()[0]
    npa = db.execute('select count(*) from partida p join edicao e using(edicao_id) where competicao_id=?', (cid,)).fetchone()[0]
    ncl = db.execute('select count(distinct clube_id) from (select mandante_id clube_id from partida p join edicao e using(edicao_id) where competicao_id=? union select clube_id from classificacao_final c join edicao e using(edicao_id) where competicao_id=?)', (cid, cid)).fetchone()[0]
    d = painel(slug)
    print(f'== {slug}: pacote ed={len(ed)} jogos={len(pa)} clubes={len(cb)} | banco ed={ned} jogos={npa} clubes={ncl} | painel ED={len(d["ED"])} EDS={len(d["EDS"])} jogos_painel={sum(e["j"] for e in d["EDS"])}')
    # classificação: 1º = campeão? 2º = vice? pontos = conta?
    porT = collections.defaultdict(list)
    for r in cl: porT[r['temporada']].append(r)
    jogosT = collections.Counter(r['temporada'] for r in pa)
    for e in ed:
        t = e['temporada']; rows = sorted(porT[t], key=lambda r: int(r['posicao']))
        pv = int(e['pontos_vitoria'] or 0); pe = int(e['pontos_empate'] or 1) if e['pontos_empate'] else 1
        p1 = rows[0]['clube'] if rows else ''
        p2 = rows[1]['clube'] if len(rows) > 1 else ''
        flag = []
        if e['campeao'] and p1 and e['campeao'] != p1: flag.append(f'1º={p1}')
        if e['vice'] and p2 and e['vice'] != p2: flag.append(f'2º={p2}')
        for r in rows:
            try:
                V, E, D, J = (int(r[k]) for k in ('vitorias', 'empates', 'derrotas', 'jogos'))
            except ValueError:
                continue
            aj = int(r['ajuste_pontos'] or 0)
            if V + E + D != J: flag.append(f'VED!=J {r["clube"]}')
            if r['pontos'] and pv * V + pe * E + aj != int(r['pontos']): flag.append(f'pts {r["clube"]} {pv*V+pe*E+aj}!={r["pontos"]}')
        print(f'{t:10} n={e["num_clubes"]:>3} pv={pv} j={jogosT[t]:>4} cl={len(rows):>3} C={e["campeao"]!s:28.28} V={e["vice"]!s:28.28} {"oficial="+e.get("oficial","") if e.get("oficial") else ""} | {e["formato"][:60]} {" ; ".join(flag)}')
