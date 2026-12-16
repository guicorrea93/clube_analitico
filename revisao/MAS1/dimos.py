"""Revisão MAS1: lê as páginas do arquivo malaysiafootball-dimos.blogspot.com (fonte nova; cache dimos_<ano>.html): os
jogos ("Selangor 1-0 Perak Std Merdeka", sob a data "Mei 05, 1990 (Sabtu)") e compara os de 1989 com o pacote.
Uso (raiz): python -I revisao/MAS1/dimos.py"""
import csv, html, re, sys
sys.stdout.reconfigure(encoding='utf-8')
MES = {'jan': 1, 'feb': 2, 'mac': 3, 'mar': 3, 'apr': 4, 'mei': 5, 'may': 5, 'jun': 6, 'jul': 7, 'ogo': 8, 'aug': 8,
       'sep': 9, 'okt': 10, 'oct': 10, 'nov': 11, 'dis': 12, 'dec': 12}
NOMES = {'Singapura': 'Singapore FA', 'Pulau Pinang': 'Penang', 'Kuala Lumpur': 'Kuala Lumpur City', 'Pahang': 'Sri Pahang',
         'Kedah': 'Kedah Darul Aman', 'Johor': 'Johor FA', 'Melaka': 'Melaka United', 'Brunei': 'Brunei FA'}


def texto(ano):
    s = open(f'data/cache/revisao/MAS1/dimos_{ano}.html', encoding='utf-8', errors='replace').read()
    i = s.find("class='post-body"); j = s.find("class='post-footer", i)
    t = re.sub(r'<br ?/?>', '\n', s[i:j]); t = re.sub(r'<[^>]+>', ' ', t)
    return html.unescape(re.sub(r'[ \t\xa0]+', ' ', t))


def jogos(ano):
    out, data, secao = [], None, ''
    for l in texto(ano).splitlines():
        l = l.strip()
        m = re.match(r'([A-Za-z]{3})[a-z]* (\d{1,2}), (\d{4})', l)
        if m and m.group(1).lower()[:3] in MES:
            data = f'{m.group(3)}-{MES[m.group(1).lower()[:3]]:02d}-{int(m.group(2)):02d}'
            continue
        if re.match(r'(?i)(divisyen|piala|suku|separuh|akhir|liga)', l):
            secao = l
        m = re.match(r"([A-Z][\w .'&-]*?) (\d+)-(\d+) ([A-Z][\w .'&-]*?)(?: Std| Stadium|$)", l)
        if m and data:
            out.append(dict(data=data, m=NOMES.get(m.group(1).strip(), m.group(1).strip()), v=NOMES.get(m.group(4).strip(), m.group(4).strip()),
                            g=(int(m.group(2)), int(m.group(3))), secao=secao))
    return out


if __name__ == '__main__':
    js = [j for j in jogos('1989') if 'Divisyen 1' in j['secao'] or j['secao'].startswith('Liga Semi-Pro')]
    print('dimos 1989, jogos lidos:', len(js), 'seções:', sorted({j['secao'] for j in js})[:5])
    pac = [j for j in csv.DictReader(open('data/coleta/mas-1/pacote/partidas.csv', encoding='utf-8')) if j['temporada'] == '1989']
    ok = 0
    for p in pac:
        c = [d for d in js if {d['m'], d['v']} == {p['mandante'], p['visitante']} and d['data'] == p['data']]
        if c and c[0]['m'] == p['mandante'] and c[0]['g'] == (int(p['gols_mandante']), int(p['gols_visitante'])):
            ok += 1
        else:
            print('DIF', p['data'], p['mandante'], p['gols_mandante'], p['gols_visitante'], p['visitante'], '| dimos', c[:1] or
                  [d for d in js if {d['m'], d['v']} == {p['mandante'], p['visitante']}])
    print('1989: pacote', len(pac), 'iguais (data, mando, placar)', ok)
    for a in ('1986', '1987', '1988', '1990', '1991', '1992'):
        print(a, 'jogos no dimos (todas as seções):', len(jogos(a)))
