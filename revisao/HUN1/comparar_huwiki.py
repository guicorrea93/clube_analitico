"""Revisão HUN1: amostra por década — matriz (kereszttáblázat) da Wikipédia húngara x jogos do pacote.
Uso (raiz): python -I revisao/HUN1/comparar_huwiki.py"""
import csv, json, re, sys, glob, os
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')

pk = defaultdict(dict)
for r in csv.DictReader(open('data/coleta/hun-1/pacote/partidas.csv', encoding='utf-8')):
    if r['fase'] in ('Liga',) or r['fase'].startswith('Fase regular'):
        pk[r['temporada']][(r['mandante'], r['visitante'])] = r

# alvo do link (ou nome exibido) -> clube do pacote
CHAVES = [('Ferencv', 'Ferencváros'), ('MTK', 'MTK'), ('Hungária', 'MTK'), ('Újpest', 'Újpest'), ('UTE', 'Újpest'),
          ('Kispest', 'Honvéd'), ('Honvéd', 'Honvéd'), ('Vasas', 'Vasas'), ('Csepel', 'Csepel'), ('Tatabány', 'Tatabánya'),
          ('Salgótarján', 'Salgótarján'), ('Diósgyőr', 'Diósgyőr'), ('Győr', 'Győri ETO'), ('Rába', 'Győri ETO'),
          ('Pécs', 'Pécsi MFC'), ('Videoton', 'Videoton'), ('Fehérvár', 'Videoton'), ('Haladás', 'Haladás'),
          ('Dorog', 'Dorog'), ('Komló', 'Komló'), ('Szegedi EAC', 'Szegedi EAC'), ('SZEOL', 'Szegedi EAC'),
          ('Dunaújváros', 'Dunaújváros FC'), ('Békéscsab', 'Békéscsaba'), ('Zalaegerszeg', 'Zalaegerszeg'),
          ('Volán', 'Volán'), ('Eger', 'Egri FC'), ('Debrecen', 'Debrecen'), ('Siófok', 'Siófok'),
          ('Magyar AC', 'Magyar AC'), ('Terézváros', 'Terézvárosi TC'), ('Törekvés', 'Törekvés'), ('Budapesti AK', 'BAK'),
          ('Budapesti TC', 'BTC'), ('33 FC', '33 FC'), ('Nemzeti', 'Nemzeti SC'), ('Postás', 'Postás'),
          ('Műegyetem', 'MAFC'), ('III. Kerület', 'III. Kerületi TVE'), ('Bocskai', 'Bocskai'), ('Szegedi AK', 'Szegedi AK'),
          ('Bástya', 'Szegedi AK'), ('Sabaria', 'Sabaria'), ('Attila', 'Miskolci AK'), ('Elektromos', 'Elektromos'),
          ('Soroks', 'Soroksár'), ('Szentlőrinc', 'Szentlőrinci AC'), ('MÁVAG', 'MÁVAG'), ('Gamma', 'Gamma FC'),
          ('MATEOSZ', 'Gamma FC'), ('MOGÜRT', 'FőTAXI'), ('FőTAXI', 'FőTAXI'), ('Erzsébet', 'Erzsébeti Spartacus'),
          ('Szolnok', 'Szolnoki MÁV'), ('Szegedi Honvéd', 'Szegedi Honvéd'), ('Bőripar', 'Duna SK'), ('Duna', 'Duna SK'),
          ('Lokomotív', 'Haladás'), ('Ózd', 'Ózd'), ('Nyíregyház', 'Nyíregyháza'), ('Kaposvár', 'Kaposvár'),
          ('Rákóczi', 'Kaposvár'), ('Tisza Volán', 'Szegedi EAC'), ('Eger SE', 'Eger SE'), ('Vasas ETO', 'Győri ETO'),
          ('Győri Vasas', 'Győri ETO'), ('Erzsébeti MTK', 'Erzsébeti Spartacus'), ('EMTK', 'Erzsébeti Spartacus'),
          ('Szombathely', 'Haladás'), ('Egri', 'Egri FC'), ('SZEOL', 'Szegedi EOL'), ('Phöbus', 'Phöbus'),
          ('Sztálin', 'Dunaújváros FC'), ('Textiles', 'MTK'), ('Vörös Lobogó', 'MTK'), ('Bp. Dózsa', 'Újpest'),
          ('Kinizsi', 'Ferencváros'), ('Pécsi Lokomotív', 'PVSK'), ('Pécsi Vasutas', 'PVSK'), ('Szegedi EOL', 'Szegedi EOL'), ('Lokomotív Szombathely', 'Haladás'), ('Szombathelyi Lokomotív', 'Haladás')]
CHAVES.sort(key=lambda kv: -len(kv[0]))


def mapa(alvo, exib, clubes):
    for txt in (exib, alvo):
        for k, v in CHAVES:
            if k.lower() in txt.lower() and v in clubes:
                return v
    return None


def parse(w):
    i = w.find('Kereszttáblázat')
    seg = w[i:]
    seg = seg[:seg.find('|}')]
    linhas = re.split(r'\n\|-[^\n]*\n', seg)
    rows = []
    for bl in linhas:
        m = re.match(r'\s*!\s*(?:align="left"\|)?\s*(?:style="[^"]*"\|)?\s*\[\[([^\]|]+)\|?([^\]]*)\]\]\s*\n?\|\|(.*)', bl, re.S)
        if not m:
            continue
        cells = [c.strip() for c in m.group(3).replace('\n', '').split('||')]
        rows.append((m.group(1), m.group(2) or m.group(1), cells))
    return rows


def main():
    tot_ok = tot_dif = 0
    for f in sorted(glob.glob('data/cache/revisao/HUN1/huwiki/*.json')):
        nome = os.path.basename(f)[:-5]
        a = re.match(r'(\d{4})(?:-(\d{4}))?', nome)
        t = f"{a.group(1)}/{a.group(2)[2:]}" if a.group(2) else a.group(1)
        w = json.load(open(f, encoding='utf-8'))['parse']['wikitext']
        rows = parse(w)
        clubes = {c for par in pk[t] for c in par}
        nomes = [mapa(al, ex, clubes) for al, ex, _ in rows]
        ok = dif = sem = 0
        difs = []
        for i, (al, ex, cells) in enumerate(rows):
            for j, c in enumerate(cells):
                mm = re.match(r"'*(\d+)\s*[-–:]\s*(\d+)", c)
                if i == j or not mm or j >= len(nomes):
                    continue
                h, v = nomes[i], nomes[j]
                r = pk[t].get((h, v))
                if not r:
                    sem += 1
                    continue
                if (r['gols_mandante'], r['gols_visitante']) == mm.groups():
                    ok += 1
                else:
                    dif += 1
                    difs.append(f"{h} x {v}: pacote {r['gols_mandante']}-{r['gols_visitante']} {r['resultado_especial']} | hu {c}")
        tot_ok += ok
        tot_dif += dif
        print(f'### {t}: {len(rows)} linhas; mapa {[(ex, n) for (al, ex, _), n in zip(rows, nomes) if not n]} ; iguais {ok}, diferentes {dif}, sem par {sem}')
        for d in difs:
            print('  ', d)
    print('TOTAL iguais', tot_ok, 'diferentes', tot_dif)


if __name__ == '__main__':
    main()
