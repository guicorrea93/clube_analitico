"""RC5 BR3: regressão pacote 03/12 (fd10782e) x pacote atual, e varreduras simples no pacote atual.
Uso: python revisao/RC5/BR3/regressao.py  (da raiz do projeto). Só leitura."""
import csv, io, subprocess, re, collections
REF = 'fd10782e'
SLUGS = ['bra-sp-1', 'bra-sp-2', 'bra-serie-c', 'bra-copa-do-brasil']
ARQS = ['edicoes.csv', 'partidas.csv', 'classificacao_final.csv', 'gols.csv', 'clubes.csv', 'artilheiros.csv']


def ler_atual(slug, arq):
    try:
        with open(f'data/coleta/{slug}/pacote/{arq}', encoding='utf-8') as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def ler_ref(slug, arq):
    r = subprocess.run(['git', 'show', f'{REF}:data/coleta/{slug}/pacote/{arq}'], capture_output=True)
    if r.returncode:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode('utf-8'))))


def resumo(ed, pa, cf, go):
    R = {}
    por = collections.defaultdict(list)
    for p in pa:
        por[p['temporada']].append(p)
    cfp = collections.defaultdict(list)
    for c in cf:
        cfp[c['temporada']].append(c)
    gop = collections.Counter(g['partida_id'].split('-')[0] for g in go)
    for e in ed:
        t = e['temporada']
        js = por.get(t, [])
        ai, af = int(e['ano_inicio']), int(e['ano_fim'])
        gols = 0
        for p in js:
            try:
                gols += int(p['gols_mandante'] or 0) + int(p['gols_visitante'] or 0)
            except ValueError:
                pass
        vazias = sum(1 for p in js if not p['data'])
        fora = [p for p in js if p['data'] and not (ai <= int(p['data'][:4]) <= af + 1)]
        terc = [c['clube'] for c in cfp.get(t, []) if c['posicao'] == '3']
        clubes = set(c['clube'] for c in cfp.get(t, [])) | set(p['mandante'] for p in js) | set(p['visitante'] for p in js)
        R[t] = dict(campeao=e.get('campeao', ''), vice=e.get('vice', ''), terceiro='/'.join(terc), jogos=len(js), gols=gols,
                    ncf=len(cfp.get(t, [])), num_clubes=e.get('num_clubes', ''), vazias=vazias, fora=len(fora),
                    fora_ex=[(p['data'], p['mandante'], p['visitante']) for p in fora[:3]], clubes=clubes,
                    gols_csv=gop.get(t, 0))
    return R


def varrer(ed, pa, cf, cl):
    out = []
    eds = {e['temporada']: e for e in ed}
    vistos = collections.Counter()
    dia = collections.defaultdict(list)
    for p in pa:
        if p['mandante'] == p['visitante']:
            out.append(f"clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} ({p['fase']})")
        if p['data']:
            k = (p['data'], frozenset((p['mandante'], p['visitante'])))
            vistos[k] += 1
            for c in (p['mandante'], p['visitante']):
                dia[(p['data'], c)].append(p)
        if p['data'][:4] == '0000':
            out.append(f"ano 0000: {p['temporada']} {p['mandante']} x {p['visitante']}")
        e = eds.get(p['temporada'])
        if e and p['data'] and p['data'][:4] != '0000':
            y = int(p['data'][:4])
            if not (int(e['ano_inicio']) <= y <= int(e['ano_fim']) + 1):
                out.append(f"data fora da temporada: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}")
    for k, n in vistos.items():
        if n > 1:
            out.append(f"jogo repetido (mesmo dia, mesmos clubes) x{n}: {k[0]} {' x '.join(sorted(k[1]))}")
    ex2 = []
    for (d, c), js in dia.items():
        if len(js) > 1:
            ks = set(frozenset((p['mandante'], p['visitante'])) for p in js)
            if len(ks) > 1:
                ex2.append(f"{d} {c}: " + '; '.join(f"{p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} [{p['fase']}]" for p in js))
    out.append(f"clube com 2 jogos (adversários diferentes) no mesmo dia: {len(ex2)} casos")
    out += ['   ' + x for x in sorted(ex2)]
    for e in ed:
        if e.get('vice') and not e.get('campeao'):
            out.append(f"vice sem campeão (D-31): {e['temporada']} vice={e['vice']}")
    nomes = set(c.get('nome') or c.get('clube') or '' for c in cl)
    nomes |= set(p['mandante'] for p in pa) | set(p['visitante'] for p in pa) | set(c['clube'] for c in cf)
    for n in sorted(nomes):
        if re.fullmatch(r'\d+', n.strip()) or '�' in n or 'Ã' in n or '□' in n or '???' in n:
            out.append(f"nome suspeito: {n!r}")
    return out


def main():
    linhas = []
    for slug in SLUGS:
        A = {a: ler_atual(slug, a) for a in ARQS}
        B = {a: ler_ref(slug, a) for a in ARQS}
        ra = resumo(A['edicoes.csv'], A['partidas.csv'], A['classificacao_final.csv'], A['gols.csv'])
        rb = resumo(B['edicoes.csv'], B['partidas.csv'], B['classificacao_final.csv'], B['gols.csv'])
        linhas.append(f"\n######## {slug}: edições {len(rb)} -> {len(ra)}; jogos {sum(v['jogos'] for v in rb.values())} -> {sum(v['jogos'] for v in ra.values())}; gols.csv {len(B['gols.csv'])} -> {len(A['gols.csv'])}")
        for t in sorted(set(ra) | set(rb)):
            a, b = ra.get(t), rb.get(t)
            if a is None:
                linhas.append(f"{t}: EDIÇÃO SUMIU")
                continue
            if b is None:
                linhas.append(f"{t}: EDIÇÃO NOVA campeão={a['campeao']} vice={a['vice']} jogos={a['jogos']} gols={a['gols']} cf={a['ncf']} vazias={a['vazias']} fora={a['fora']}")
                continue
            dif = []
            for k in ['campeao', 'vice', 'terceiro', 'jogos', 'gols', 'gols_csv', 'ncf', 'num_clubes', 'vazias', 'fora']:
                if a[k] != b[k]:
                    dif.append(f"{k} {b[k]!s}->{a[k]!s}")
            novos = a['clubes'] - b['clubes']
            sumidos = b['clubes'] - a['clubes']
            if novos:
                dif.append('clubes novos: ' + ', '.join(sorted(novos)))
            if sumidos:
                dif.append('clubes sumidos: ' + ', '.join(sorted(sumidos)))
            if a['fora']:
                dif.append(f"fora ex: {a['fora_ex']}")
            if dif:
                linhas.append(f"{t}: " + ' | '.join(dif))
        col = 'clube' if A['clubes.csv'] and 'clube' in A['clubes.csv'][0] else None
        if col:
            nca = set(c[col] for c in A['clubes.csv'])
            ncb = set(c[col] for c in B['clubes.csv'])
            linhas.append(f"clubes.csv: {len(ncb)} -> {len(nca)}; novos: {sorted(nca - ncb)}; sumidos: {sorted(ncb - nca)}")
        linhas.append(f"--- varreduras {slug}")
        linhas += varrer(A['edicoes.csv'], A['partidas.csv'], A['classificacao_final.csv'], A['clubes.csv'])
    s = '\n'.join(linhas)
    with open('revisao/RC5/BR3/regressao_saida.txt', 'w', encoding='utf-8') as f:
        f.write(s)


main()
