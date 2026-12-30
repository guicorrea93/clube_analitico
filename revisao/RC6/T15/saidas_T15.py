"""RC6/T15 (30/12/2026): grava as 3 entregas em SAIDA: reconf_T15.csv, abertos_T15.csv (as linhas desses ids em
origin/main:docs/revisao/achados.csv, como estão) e novos_T15.csv (cabeçalho de achados.csv). Só leitura do repositório.
Uso: python -I -X utf8 revisao/RC6/T15/saidas_T15.py SAIDA"""
import csv, os, subprocess, sys
S = sys.argv[1]
ach = subprocess.run(['git', 'show', 'origin/main:docs/revisao/achados.csv'], capture_output=True).stdout.decode('utf-8')
linhas = ach.splitlines(keepends=True); cab = linhas[0]
reconf = [
    ('RC5-453', 'aberto',
     "abd276ea e 9f10f112 recarregaram nzl-copa e fij-copa, mas o index.html só mudou a VERSAO (eba54c78d9, 4b2653b470): a função duelo() "
     "segue igual; o texto sem adversário comum continua como no achado (no ar)."),
]
with open(os.path.join(S, 'reconf_T15.csv'), 'w', encoding='utf-8', newline='') as o:
    w = csv.writer(o); w.writerow(['id', 'situacao_nova', 'nota']); w.writerows(reconf)
ids = {r[0] for r in reconf}
with open(os.path.join(S, 'abertos_T15.csv'), 'w', encoding='utf-8', newline='') as o:
    o.write(cab); n = 0
    reg, buf = [], ''
    for l in linhas[1:]:
        buf += l
        if buf.count('"') % 2 == 0: reg.append(buf); buf = ''
    for l in reg:
        if l.split(',', 1)[0] in ids: o.write(l); n += 1
print('abertos', n)
col = next(csv.reader([cab]))
N = [
 ['T15-N01', 'arg-2', 'A pódio (3º) / B classificação: jogo anulado contado como W.O.', '1932', '25 de Mayo; Sportivo Acassuso',
  "Site (no ar, abd276ea; igual no 5044675b, não mudou neste commit): 3º 25 de Mayo, 26 J 15-5-6 35 pts, acima do Sportivo Acassuso (24 J 34). "
  "O pacote 95cd0159e grava 1932-0033 25 de Mayo x Sportsman como 'wo' ('W.O.: vitória do 25 de Mayo (a tabela conta a vitória sem gols); annulled'): "
  "a vitória anulada entra na soma (+1 J, +1 V, +2 pts) e o 25 de Mayo empata com o vice Sportivo Balcarce (35)",
  "RSSSF arg2-32 (data/coleta/arg-2/rsssf/arg2-32.html): '25 de Mayo wp-lp Sportsman [annulled]' e a nota 'Sportsman lost affiliation and forfeited 25 matches'; "
  "a Table da página: 3. Acassuso 24 15-4-5 46:25 34; 4. 25 de Mayo 25 14-5-6 52:34 33 (D-263: a tabela da página quando houver) | SUGESTÃO: 1932-0033 como n/p "
  "(jogo anulado, fora da soma), como os outros '[annulled]' da página; 3º Sportivo Acassuso; conferir as outras 'wp-lp ... [annulled]' (nos 42 pacotes só este, "
  "fora a arg-1 1926 Asociación 0021 e a uru-1 1908-0042, que batem com a página); mexer em: coleta/comum-sulamerica (leitura 'wp-lp' com '[annulled]') ou coleta/arg-2/explicacoes.py",
  'https://www.rsssf.org/tablesa/arg2-32.html ; revisao/RC6/T15/ordem_x_pagina.py', 'alta', 'coleta-sulamerica', 'aberto'],
 ['T15-N02', 'arg-1; arg-2', 'A pódio (3º) contra a tabela da página (desempate)', 'arg-1 1919 Amateurs; arg-2 1959', 'River Plate; Atlanta; All Boys; Unión',
  "Site (no ar, abd276ea; igual no 5044675b): arg-1 1919 Amateurs 3º River Plate (13 J 16 pts, 16:11), Atlanta 4º (13 J 16, 29:17), com a classificação marcada 'RSSSF (arg19)'; "
  "arg-2 1959 3º All Boys (34 J 40, 69:54), Unión 4º (34 J 40; no pacote 63:50, calculado dos jogos)",
  "RSSSF arg19 (Table, l.321-340 e 506-525): '3.Atlanta 13 7 2 4 29:17 16 / 4.River Plate 13 6 4 3 16:11 16' e 'Note: Ties defined by goal-average'; "
  "RSSSF arg2-59 (Table): '3. Unión (Santa Fe) 34 15 10 9 63 48 40 / 4. All Boys 34 16 8 10 69 54 40' (média de gols e saldo da página dão o Unión). "
  "D-263: desempate oficial e a tabela da página quando houver (D-74) | SUGESTÃO: 3º Atlanta (arg-1 1919 Amateurs) e Unión (arg-2 1959), pela ordem da tabela da página; "
  "ver por que a ordem da arg-1 1919 Amateurs não é a da página que ela cita; mexer em: coleta/arg-1 e coleta/arg-2 (ordem da classificação com a tabela da página)",
  'data/coleta/arg-1/rsssf/arg19.html ; data/coleta/arg-2/rsssf/arg2-59.html ; revisao/RC6/T15/ordem_x_pagina.py', 'alta', 'coleta-sulamerica', 'aberto'],
 ['T15-N03', 'per-1', 'A pódio (3º) sem os pontos de bônus da tabela da página (pergunta)', '1931; 1933', 'Atlético Chalaco; Alianza Frigorífico; Mariscal Sucre; Ciclista Lima',
  "Site (no ar, abd276ea; igual no 5044675b): 1931 3º Atlético Chalaco (25 pts), 4º Alianza Frigorífico (25); 1933 3º Mariscal Sucre (19), Ciclista Lima 5º (17). "
  "A coleta deixa de fora, de propósito, os bônus da liga de reservas (documentacao/per-1.md: 'as ligas de reservas (que davam pontos de bônus de 1931 a 1934)')",
  "RSSSF peru31 e peru33 ('Final Table' com PT + bonus = PTS; 'Bonus points are the quarter part of the points of Reserve League teams'): 1931 3. Alianza Frigorífico 25 + 6.75 = 31.75, "
  "5. Atlético Chalaco 25 + 3 = 28.00; 1933 3. Ciclista Lima 17 + 5.50 = 22.50, 4. Sucre 19 + 3.25 = 22.25, 5. Sport Boys 22. Campeões e vices iguais; em 1932 e 1934 o pódio bate | "
  "SUGESTÃO: levar ao Guilherme: se a tabela oficial (com bônus) vale para a ordem (D-74/D-263), 3º Alianza Frigorífico (1931) e Ciclista Lima (1933), com o bônus em ajuste_pontos e a nota; "
  "mexer em: coleta/per-1 (classificação 1931-1934)",
  'https://www.rsssf.org/tablesp/peru31.html ; https://www.rsssf.org/tablesp/peru33.html', 'media', 'coleta-sulamerica', 'aberto'],
 ['T15-N04', 'arg-2', 'B classificação (ordem abaixo do pódio contra a página)', '1971', 'Almirante Brown; Deportivo Morón',
  "Site (no ar, abd276ea): 1971 7º Deportivo Morón (28 J 27, 26:27), 8º Almirante Brown (28 J 27, 32:35). O 3º San Telmo (novo no ar) está certo: veio dos -14 do Nueva Chicago (14º)",
  "RSSSF arg2-71 (Table, l.25): '7. Almirante Brown 28 8 11 9 32 35 27 / 8. Deportivo Morón 28 9 9 10 26 27 27' (D-263: a tabela da página quando houver) | SUGESTÃO: a ordem da página; "
  "mexer em: coleta/arg-2 (ordem da classificação com a tabela da página)",
  'data/coleta/arg-2/rsssf/arg2-71.html', 'baixa', 'coleta-sulamerica', 'aberto'],
]
with open(os.path.join(S, 'novos_T15.csv'), 'w', encoding='utf-8', newline='') as o:
    w = csv.writer(o); w.writerow(col); w.writerows(N)
print('novos', len(N), 'colunas', len(col), [len(x) for x in N])
