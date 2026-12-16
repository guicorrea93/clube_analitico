"""Revisão CIV1: matrizes de resultados ({{Foot résultat |[[Clube]]|XXX|1-0|...}}) dos artigos de temporada da Wikipédia fr
x jogos do pacote civ-1 (mandante = linha, visitante = coluna; colunas na ordem das linhas da matriz). Só leitura.
Uso (raiz): python -I revisao/CIV1/comparar_frmatriz.py > revisao/CIV1/comparar_frmatriz.txt"""
import csv, json, re, glob, os, sys
from collections import defaultdict, Counter
sys.path.insert(0, 'revisao/CIV1')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from comparar_frwiki import NOME_FR, temp  # o módulo imprime a comparação ao ser importado
from fr_tabelas import limpa_nome
sys.stdout.reconfigure(encoding='utf-8')

pac = defaultdict(list)
for j in csv.DictReader(open('data/coleta/civ-1/pacote/partidas.csv', encoding='utf-8')):
    pac[j['temporada']].append(j)

tot = Counter()
for f in sorted(glob.glob('data/cache/revisao/CIV1/fr_[12]*.json')):
    rot = os.path.basename(f)[3:-5]
    t = temp(rot)
    txt = json.load(open(f, encoding='utf-8'))['parse']['wikitext']
    mats, cur = [], None
    # linhas da matriz partidas em duas (nome do clube numa linha, células na seguinte: 2014/15 a 2019/20)
    txt = re.sub(r"(\{\{Foot r.sultat\s*\|\[\[[^\]]*\]\])\s*\n\s*\|", r"\1|", txt)
    for ln in txt.split('\n'):
        if re.search(r"Foot r.sultat d.but", ln):
            cur = []
            mats.append(cur)
            continue
        m = re.match(r"\{\{Foot r.sultat\s*\|(.*)\}\}\s*$", ln.strip())
        if m and cur is not None:
            corpo = re.sub(r"\[\[([^\]|]*)\|([^\]]*)\]\]", r"[[\2]]", m.group(1))
            partes, prof, cur_p = [], 0, ''
            for ch in corpo:  # "|" fora de {{ }} (2018/19: "2-2<sup>{{rouge|a}}</sup>")
                prof += (ch == '{') - (ch == '}')
                if ch == '|' and prof == 0:
                    partes.append(cur_p.strip())
                    cur_p = ''
                else:
                    cur_p += ch
            partes.append(cur_p.strip())
            cur.append((NOME_FR.get(limpa_nome(partes[0]), '?' + limpa_nome(partes[0])), partes[1:]))
    for mat in mats:
        clubes = [c for c, _ in mat]
        for c, cel in mat:
            for k, v in enumerate(cel[:len(clubes)]):
                if v.upper() == 'XXX' or not v:
                    continue
                vis = clubes[k]
                g = re.match(r"^\s*(\d+)\s*[-–]\s*(\d+)", re.sub(r"<[^>]*>|\{\{[^}]*\}\}|\[\[|\]\]|'''?", '', v))
                cands = [j for j in pac[t] if j['mandante'] == c and j['visitante'] == vis]
                if not cands:
                    tot['sem jogo no pacote'] += 1
                    print(f'{t}\tSEM JOGO NO PACOTE\t{c} x {vis}\tfr {v}')
                    continue
                if not g:
                    tot['célula sem placar'] += 1
                    continue
                gf = (int(g.group(1)), int(g.group(2)))
                gps = [(int(j['gols_mandante']), int(j['gols_visitante'])) if j['gols_mandante'] != '' else None for j in cands]
                if gf in gps:
                    tot['igual'] += 1
                else:
                    tot['diferente'] += 1
                    print(f'{t}\tDIFERENTE\t{c} x {vis}\tfr {gf}\tpacote {[(j["data"], gp, j["resultado_especial"], j["fonte_id"]) for j, gp in zip(cands, gps)]}')
print(dict(tot))
