# Fontes avaliadas — CRO1 (cro-1), 16/12/2026

### hnl.hr (arquivo oficial da liga, HNS)
- endereço: https://hnl.hr/povijest/rezultati-i-poretci/?sid=N (N=1 para 1992 ... 35 para 2025/26); campeões: https://hnl.hr/povijest/pobjednici/
- cobre: todos os jogos de 1992 a 2025/26 (data, mandante, placar; "N. kolo" até 2014/15), as tabelas de cada fase (1995/96 com ligas A e B, Liga za prvaka, Liga za "A" e "B"; grupos do título e de rebaixamento; "završni dio" nos anos de 3 turnos), campeão e vice
- como baixar: em lote, uma página HTML por temporada (35 páginas); leitor em revisao/CRO1/hnl.py (algumas páginas vêm com UTF-8 duplo: `conserta`)
- amostra: 7.001 de 7.010 placares iguais ao pacote; 35 de 35 campeões e vices; 28 de 35 tabelas finais idênticas (as outras explicadas: CRO1-001, 002, 012). Datas: até 2014/15 muitas vezes é a data da RODADA (não serve para datas de jogos adiados); desde 2015/16, data do jogo
- serve a: coleta-europa; buscar: ordem oficial das tabelas (desempates), tabela de cada fase (D-74), placares e mandos, rodada 8 de 1995/96

### Wikipédia croata (1. HNL <temporada>)
- endereço: https://hr.wikipedia.org/wiki/1._HNL_1997./98. (desde 2022/23: "HNL 2022./23.")
- cobre: caixa com campeão, rebaixados ("degradirani") e artilheiro ("najbolji strijelac", falta em 1996/97-2003/04); tabelas (sports table) com punições e notas; resultados por rodada com a data da rodada; qualificações
- como baixar: em lote pela API (action=parse, wikitext); 429 frequente, esperar 60 s
- amostra: rebaixados iguais nas 35; ordem das tabelas igual à hnl.hr nas 4 temporadas de desempate; placares de 1992/93 e 1995/96 iguais à hnl.hr
- serve a: coleta-europa; buscar: rebaixados e motivos, punições (adjust_points/hth), ordem oficial

### transfermarkt (gesamtspielplan KR1)
- endereço: https://www.transfermarkt.com/1-hnl/gesamtspielplan/wettbewerb/KR1/saison_id/<ano de início>
- cobre: 2004/05 a 2025/26 (antes as páginas vêm vazias): data, rodada, placar; artilheiros em .../torschuetzenliste/wettbewerb/KR1/saison_id/<ano>
- como baixar: em lote, uma página por temporada; leitor revisao/CRO1/tm.py (cópia do HUN1)
- amostra: 4.236 jogos casados; 4.200 datas iguais; 4 placares diferentes, todos em 2006-05-10 e errados no transfermarkt (hnl.hr = pacote); rodada igual em 6.178 de 6.190
- serve a: coleta-europa; buscar: datas de jogos adiados (3ª opinião contra ogol/RSSSF), rodadas, artilheiros desde 2004/05

### hrnogomet.com
- endereço: http://www.hrnogomet.com/hnl/
- cobre: não testado (sem resposta em 16/12, erro de conexão)
- serve a: —

### Wikipédia en (já usada pela coleta para tabelas)
- uso novo: caixa "league topscorer" como 2ª fonte dos artilheiros (a coleta usou só a RSSSF): 33 de 35 iguais; 2012/13 e 1997/98 diferem (CRO1-009, 010)
