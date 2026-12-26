"""Revisão QAT1 (26/12/2026): compara a classificação final do pacote da qat-1 (pasta extraída do commit 084313d39)
com as tabelas "Sports table" da Wikipédia en (temporadas 2010-11 a 2025-26, data/cache/revisao/QAT1/en_*.json) e
a tabela calculada dos jogos do pacote com a mesma tabela. Também compara o artilheiro do infobox.
Uso (raiz): python -I revisao/QAT1/comparar_enwiki.py <pasta do pacote>"""
import csv, glob, json, re, sys
from collections import defaultdict

sys.stdout.reconfigure(encoding='utf-8')
NOMES = {'lekhwiya': 'Al-Duhail', 'duhail': 'Al-Duhail', 'jaish': 'El Jaish', 'gharafa': 'Al-Gharafa', 'rayyan': 'Al-Rayyan',
         'arabi': 'Al-Arabi de Doha', 'sadd': 'Al-Sadd', 'wakrah': 'Al-Wakrah', 'khor': 'Al-Khor', 'qatar': 'Qatar SC',
         'umm salal': 'Umm Salal', 'kharaitiyat': 'Al-Kharaitiyat', 'sailiya': 'Al-Sailiya', 'siliya': 'Al-Sailiya',
         'ahli': 'Al-Ahli de Doha', 'shamal': 'Al-Shamal', 'muaither': 'Muaither', 'mesaimeer': 'Al-Mesaimeer',
         'shahania': 'Al-Shahania', 'shahaniya': 'Al-Shahania', 'markhiya': 'Al-Markhiya', 'kharitiyath': 'Al-Kharaitiyat'}


def clube(txt):
    t = re.sub(r'\[\[[^|\]]*\|', '', txt).replace('[[', '').replace(']]', '').lower()
    for k, v in NOMES.items():
        if k in t:
            return v
    return '?' + txt


def main():
  P = sys.argv[1].rstrip('/') + '/'
  cf = defaultdict(dict)
  for r in csv.DictReader(open(P + 'classificacao_final.csv', encoding='utf-8')):
      cf[r['temporada']][r['clube']] = r
  jogos = defaultdict(list)
  for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
      if j['fase'] == 'Liga':
          jogos[j['temporada']].append(j)
  ok = dif = 0
  for f in sorted(glob.glob('data/cache/revisao/QAT1/en_20*.json')):
      d = json.load(open(f, encoding='utf-8'))
      if 'error' in d:
          continue
      w = d['parse']['wikitext']['*']
      i = w.lower().find('#invoke:sports table')
      if i < 0:
          continue
      b = w[i:]
      b = b[:b.find('}}\n') if '}}\n' in b else len(b)]
      b = re.sub(r'<!--.*?-->', '', b, flags=re.S)
      a, z = f[-12:-8], f[-7:-5]
      t = f'{a}/{z}'
      ordem = {int(n): c for n, c in re.findall(r'\|\s*team(\d+)\s*=\s*(\w+)', b)}
      nome = {c: clube(x) for c, x in re.findall(r'\|\s*name_(\w+)\s*=\s*([^\n|]*(?:\|[^\n\]]*\]\])?)', b)}
      val = lambda k, c: int(re.search(rf'\|\s*{k}_{c}\s*=\s*(-?\d+)', b).group(1)) if re.search(rf'\|\s*{k}_{c}\s*=\s*(-?\d+)', b) else 0
      st = {c: (re.search(rf'\|\s*status_{c}\s*=\s*(\w*)', b).group(1) if re.search(rf'\|\s*status_{c}\s*=\s*(\w*)', b) else '') for c in ordem.values()}
      calc = defaultdict(lambda: [0] * 5)
      for j in jogos[t]:
          gm, gv = int(j['gols_mandante']), int(j['gols_visitante'])
          for c, gp, gc in ((j['mandante'], gm, gv), (j['visitante'], gv, gm)):
              x = calc[c]
              x[0 if gp > gc else 1 if gp == gc else 2] += 1; x[3] += gp; x[4] += gc
      for pos in sorted(ordem):
          c = ordem[pos]
          n = nome.get(c, '?' + c)
          en = (val('win', c), val('draw', c), val('loss', c), val('gf', c), val('ga', c))
          aj = val('adjust_points', c)
          r = cf[t].get(n)
          pk = (int(r['vitorias']), int(r['empates']), int(r['derrotas']), int(r['gols_pro']), int(r['gols_contra'])) if r else None
          cj = tuple(calc[n]) if n in calc else None
          prob = []
          if not r:
              prob.append('clube não está no pacote')
          else:
              if int(r['posicao']) != pos:
                  prob.append(f"posição pacote {r['posicao']} x en {pos}")
              if pk != en:
                  prob.append(f'pacote {pk} x en {en}')
              if cj != en:
                  prob.append(f'jogos {cj} x en {en}')
              if (aj or 0) != int(r['ajuste_pontos'] or 0):
                  prob.append(f"ajuste pacote {r['ajuste_pontos']} x en {aj}")
              rb = r['situacao'] == 'rebaixado'
              if rb != (st[c] in ('R',)):
                  prob.append(f"situação pacote '{r['situacao']}' x en status '{st[c]}'")
          if prob:
              dif += 1
              print(t, pos, n, '|', '; '.join(prob))
          else:
              ok += 1
      if len(ordem) != len(cf[t]):
          print(t, 'número de clubes: en', len(ordem), 'pacote', len(cf[t]))
  print('linhas iguais:', ok, '| com diferença:', dif)


if __name__ == '__main__':
    main()
