"""Revisão NZLC (23/12/2026): campeão, vice e placar da final de cada edição da nzl-copa (pacote atual) contra 3 fontes que a
coleta NÃO usou para o campeão: Wikipédia en "Chatham Cup" (lista de vencedores), Wikipédia fr "Coupe de Nouvelle-Zélande de
football" (palmarès: vencedor, placar, finalista, prorrogação, pênaltis) e Wikipédia de "Chatham Cup" (tabela das finais).
Cache em data/cache/revisao/NZLC/ (baixar.py). Só leitura. Uso (raiz): python -I revisao/NZLC/finais.py"""
import csv, json, re, sys, unicodedata
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
C = 'data/cache/revisao/NZLC/'
P = 'data/coleta/nzl-copa/pacote/'


def wt(f):
    return json.load(open(C + f, encoding='utf-8'))['parse']['wikitext']


def limpa(s):
    s = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", s)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\{\{(?:en|lang)[^}]*\}\}", "", s)
    s = s.replace("'''", "").replace("''", "").replace('&nbsp;', ' ')
    return s.strip()


def chave(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"\b(afc|fc|sc|a\.f\.c\.|association football club|football club|soccer club)\b", " ", s)
    return re.sub(r"[^a-z]+", " ", s).strip()


# nome da fonte -> nome do pacote (equivalências de grafia conferidas uma a uma; nada de identidade decidida aqui)
ALIAS = {
    'harbour board': 'auckland harbour board', 'habour board': 'auckland harbour board', 'ymca': 'wellington ymca',
    'tramways': 'tramways', 'thistle': 'auckland thistle', 'hospital': 'hospital', 'western': 'western',
    'waterside': 'waterside', 'christchurch technical old boys': 'christchurch technical', 'tech old boys': 'christchurch technical',
    'eden': 'eden', 'onehunga': 'onehunga', 'northern': 'northern', 'northern dunedin': 'northern',
    'hamilton technical old boys': 'hamilton technical old boys', 'mount roskill': 'mount roskill', 'mt roskill': 'mount roskill',
    'king edward technical college old boys': 'dunedin technical', 'university mount wellington': 'mount wellington',
    'mount wellington': 'mount wellington', 'tauranga city united': 'tauranga city', 'palmerston north marist': 'marist palmerston north',
    'rangers': 'christchurch rangers', 'mount maunganui': 'mount maunganui', 'wellington diamond united': 'wellington united',
    'petone': 'petone', 'ponsonby': 'ponsonby', 'seacliff': 'seacliff', 'christchurch city': 'christchurch city',
    'st kilda': 'st kilda', 'east coast bays': 'east coast bays', 'wellington olympic': 'wellington olympic',
    'waitakere city': 'waitakere city', 'dunedin technical': 'dunedin technical', 'lower hutt city': 'lower hutt city',
}


def norm(s):
    k = chave(s)
    return ALIAS.get(k, k)


def igual(fonte, pacote):
    a, b = norm(fonte), chave(pacote)
    return a == b or a in b or b in a


# ---- pacote
eds = {r['temporada']: r for r in csv.DictReader(open(P + 'edicoes.csv', encoding='utf-8'))}
finais = defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['fase'] == 'Final':
        finais[j['temporada']].append(j)

# ---- en: vencedores
en = {}
for l in wt('en_chatham.json').splitlines():
    m = re.match(r"\* \[\[(\d{4}) Chatham Cup\|\d{4}\]\] – (.*)", l)
    if m and m.group(1) not in en:   # só a lista de vencedores (a do Jack Batty Memorial Cup vem depois)
        en[m.group(1)] = limpa(m.group(2))

# ---- fr: palmarès
fr = {}
for l in wt('fr_chatham.json').splitlines():
    m = re.match(r"\* (\d{4})(?:<ref.*?</ref>)? : (.*)", l)
    if not m or 'annul' in l or 'Non disput' in l:
        continue
    txt = limpa(m.group(2))
    ap = '{{ap' in m.group(2)
    tab = re.search(r"\((\d+)-(\d+) \{\{tab", m.group(2))
    txt2 = re.sub(r"\{\{[^}]*\}\}", "", txt)
    mm = re.match(r"(.*?)\s+(\d+)\s*[-–]\s*(\d+)(.*)$", txt2)
    if not mm:
        print('fr não lido', m.group(1), txt2); continue
    resto = mm.group(4)
    resto = re.sub(r"\(\s*\)|\(rejoué\)|/|\(titre partagé\)|\d+\s*[-–]\s*\d+|\(\s*\)", " ", resto)
    fr[m.group(1)] = dict(venc=mm.group(1).strip(), placar=f'{mm.group(2)}-{mm.group(3)}', vice=resto.strip(' ()'), ap=ap,
                          tab=tab.groups() if tab else None, bruto=txt2)

# ---- de: tabela das finais
de = {}
t = wt('de_chatham.json')
t = t[t.find('Die Endspiele'):t.find('Rangliste der Sieger')]
for bloco in t.split('|-')[1:]:
    cel = [limpa(c) for c in re.split(r"\n\|", '\n' + bloco.strip()) if c.strip()]
    if not cel:
        continue
    ano = re.search(r"(\d{4})", cel[0])
    if not ano or len(cel) < 4:
        continue
    res = re.sub(r"\{\{Center\|(.*)\}\}", r"\1", cel[2])
    de[ano.group(1)] = dict(venc=cel[1], placar=res, vice=cel[3])

print(f'pacote: {len(eds)} edições | en {len(en)} | fr {len(fr)} | de {len(de)}')
cont = defaultdict(int)
for ano, e in sorted(eds.items()):
    camp, vice = e['campeao'], e['vice']
    fs = finais[ano]
    pl = '; '.join(f"{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}"
                   + (f" ({j['penaltis_mandante']}-{j['penaltis_visitante']} pên.)" if j['penaltis_mandante'] else '')
                   + (' [prorr.]' if 'prorroga' in j['observacao'] else '') for j in fs)
    linha = []
    if ano in en:
        ok = igual(en[ano].split(' and ')[0], camp or (fs[0]['mandante'] if fs else ''))
        cont['en_ok' if ok else 'en_dif'] += 1
        if not ok:
            linha.append(f'EN campeão: {en[ano]}')
    if ano in fr:
        f = fr[ano]
        okc = igual(f['venc'], camp) if camp else True
        okv = igual(f['vice'], vice) if vice else True
        cont['fr_ok' if okc and okv else 'fr_dif'] += 1
        if not (okc and okv):
            linha.append(f"FR: {f['bruto']}")
        # placar do último jogo da final (sem a ida e volta de 1986-1988)
        ult = [j for j in fs if j['observacao'].find('jogo repetido') >= 0 and 'houve' not in j['observacao']] or fs[:1]
        if fs and ano not in ('1986', '1987', '1988', '1929'):
            j = fs[0]
            gm, gv = j['gols_mandante'], j['gols_visitante']
            a, b = f['placar'].split('-')
            if sorted((gm, gv)) != sorted((a, b)):
                linha.append(f"FR placar {f['placar']} x pacote {gm}-{gv} (1º jogo da final)"); cont['fr_placar_dif'] += 1
            else:
                cont['fr_placar_ok'] += 1
            if f['ap'] != ('prorroga' in j['observacao']):
                linha.append(f"FR prorrogação {f['ap']} x pacote {'prorroga' in j['observacao']}"); cont['fr_ap_dif'] += 1
            if f['tab'] and sorted(f['tab']) != sorted((j['penaltis_mandante'], j['penaltis_visitante'])):
                linha.append(f"FR pênaltis {f['tab']} x pacote {j['penaltis_mandante']}-{j['penaltis_visitante']}"); cont['fr_tab_dif'] += 1
    if ano in de:
        d = de[ano]
        okc = igual(d['venc'], camp) if camp else True
        okv = igual(d['vice'], vice) if vice else True
        cont['de_ok' if okc and okv else 'de_dif'] += 1
        if not (okc and okv):
            linha.append(f"DE: {d['venc']} {d['placar']} {d['vice']}")
        if fs and ano not in ('1986', '1987', '1988', '1929'):
            j = fs[0]
            m = re.match(r"(\d+):(\d+)", d['placar'])
            if m and sorted((j['gols_mandante'], j['gols_visitante'])) != sorted(m.groups()):
                linha.append(f"DE placar {d['placar']} x pacote {j['gols_mandante']}-{j['gols_visitante']}"); cont['de_placar_dif'] += 1
            if ('n. V.' in d['placar'] or 'n.V.' in d['placar']) != ('prorroga' in j['observacao']):
                linha.append(f"DE prorrogação '{d['placar']}' x pacote {'prorroga' in j['observacao']}"); cont['de_ap_dif'] += 1
    print(f"{ano} | campeão {camp or '(sem)'} | vice {vice or '(sem)'} | co {e['co_campeao']} | final: {pl}")
    for x in linha:
        print('      ', x)
print(dict(cont))
