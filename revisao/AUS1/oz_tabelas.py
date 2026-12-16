"""Revisão AUS1: tabelas finais do ozfootball (1977 a 1993/94) x a tabela do pacote (tabelas_publicadas.csv, que é a
classificação de cada clube antes do campeão e do vice irem para cima). Nomes pela regra da própria coleta
(coleta/aus-1/clubes_aus.clube, só leitura) mais os nomes do ozfootball que ela não conhece (OZ abaixo).
Saída: revisao/AUS1/oz_tabelas.txt. Uso (raiz): python -I revisao/AUS1/oz_tabelas.py"""
import csv, sys
from collections import defaultdict
sys.path.insert(0, 'revisao/AUS1')
sys.path.insert(1, 'coleta/aus-1')
import oz
from clubes_aus import clube

OZ = {'eastern suburbs hakoah': 'Hakoah Sydney City East', 'st. george': 'St George', 'melita eagles': 'Parramatta FC',
      'parramatta melita eagles': 'Parramatta FC', 'canberra city olympians': 'Canberra City', 'adelaide hellas': 'West Adelaide',
      'melbourne city just': 'Footscray JUST', 'wollongong makedonia': 'Wollongong United', 'preston makedonia': 'Preston Lions',
      'morwell falcons': 'Falcons 2000', 'brunswick juventus': 'Brunswick Zebras', 'brisbane united': 'Brisbane Strikers',
      'sydney csc': 'Sydney United', 'melbourne csc': 'Melbourne Knights', 'mooroolbark united': 'Mooroolbark',
      'newcastle rosebud united': 'Newcastle Rosebud United', 'brunswick pumas': 'Brunswick Zebras',
      'west adelaide sharks': 'West Adelaide', 'marconi fairfield': 'Marconi Stallions', 'sunshine george cross': 'Sunshine George Cross',
      'canterbury marrickville': 'Canterbury-Marrickville', 'canterbury-marrickville': 'Canterbury-Marrickville',
      # erros de digitação do ozfootball
      'brusnwick juventus': 'Brunswick Zebras', 'brunswich juventus': 'Brunswick Zebras', 'brusnwick pumas': 'Brunswick Zebras',
      'footcray just': 'Footscray JUST', 'footscry just': 'Footscray JUST', 'sunchine george cross': 'Sunshine George Cross',
      'west adelaie hellas': 'West Adelaide', 'west adelaide pumas': 'West Adelaide', 'newcastke breakers': 'Newcastle Breakers',
      'nwcastle breakers': 'Newcastle Breakers', 'marconi farifield': 'Marconi Stallions', 'brisbne strikers': 'Brisbane Strikers',
      'sydney olympics': 'Sydney Olympic', 'newcastle rosebud': 'Newcastle Rosebud United', 'west adelaide hellas': 'West Adelaide'}
ARQ = {'1977': '1977/1977', '1978': '1978/1978', '1979': '1979/1979', '1980': '1980/1980', '1981': '1981/1981', '1982': '1982/1982',
       '1983': '1983/1983', '1984': '1984/1984', '1985': '1985/1985', '1986': '1986/1986', '1987': '1987/1987', '1988': '1988/1988',
       '1989': '1989/1989', '1989/90': '8990/198990', '1990/91': '9091/199091', '1991/92': '9192/199192', '1992/93': '9293/199293',
       '1993/94': '9394/199394'}


def nome(n, tp):
    k = n.lower().strip()
    if k in OZ:
        return OZ[k]
    try:
        return clube(n, tp) or n
    except StopIteration:
        return n


def main():
    pub = defaultdict(dict)
    for r in csv.DictReader(open('data/coleta/aus-1/pacote/tabelas_publicadas.csv', encoding='utf-8')):
        pub[r['temporada']][r['clube']] = r
    out, n_lin, n_ok = [], 0, 0
    for tp, a in ARQ.items():
        t = oz.tabela(f'ark_NSL_{a.replace("/", "_")}NSLTable.html')
        out.append(f'== {tp}: ozfootball {len(t)} linhas, pacote {len(pub[tp])}')
        vistos = set()
        for x in t:
            c = nome(x['nome'], tp)
            vistos.add(c)
            p = pub[tp].get(c)
            n_lin += 1
            if not p:
                out.append(f'   sem par no pacote: {x["nome"]} ({c})')
                continue
            dif = [f'{k} {p[q]}x{x[k]}' for k, q in (('j', 'jogos'), ('v', 'vitorias'), ('e', 'empates'), ('d', 'derrotas'),
                                                    ('gp', 'gols_pro'), ('gc', 'gols_contra'), ('pts', 'pontos'))
                   if str(x[k]) != (p[q] or '')]
            if dif:
                out.append(f'   {c}: pacote x oz: ' + ', '.join(dif))
            else:
                n_ok += 1
        for c in pub[tp]:
            if c not in vistos:
                out.append(f'   só no pacote: {c}')
    out.append(f'TOTAL linhas oz {n_lin}, iguais {n_ok}')
    open('revisao/AUS1/oz_tabelas.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
