# Plano — grupo EUA (ned-1, sco-1, bel-1), 03/12/2026

Ordem de prioridade (gravidade x tamanho x custo). Correções só quando o Guilherme mandar.

## coleta-europa

### coleta/bel-1/importar.py
1. **BEL1-001** (alto, no ar): rebaixados — contar os clubes de EXCLUIDOS da temporada seguinte como presentes (Lommel 2001/02, Mouscron 2008/09). Custo: 1 linha + reimportar.
2. **BEL1-002** (médio): classificação sem os jogos da fase "Desempate" (2008/09; 1899/00, 1901/02, 1902/03). Fonte: tabela da Wikipédia en já guardada no pacote.
3. **BEL1-004** (médio): 5 datas (Gent x Anderlecht 2008/09; 4 jogos de 2002/03) em data/coleta/bel-1/correcoes/; regra: football-data + transfermarkt contra o ogol. Fonte nova: transfermarkt.
4. **BEL1-005** (baixo): artilheiros 1976/77, 2014/15 e antes de 1945/46; 6 números; 4 grafias (NOMES_ARTILHEIRO). Fonte nova: Wikipédia en, Belgian Pro League top scorers.

### coleta/sco-1/importar.py e coleta/comum-europa/ogol.py
5. **SCO1-004** (alto, no ar): NAO_REBAIXADOS[(2011, "Rangers")].
6. **SCO1-001** (médio): 674 datas com ano "0000" (ano pela temporada; "0000-00-00" pelo fitbastats); trava no pacote.py/testar_carga.py contra ano 0000. Fonte nova: fitbastats (resultados por clube). Custo: médio (88 datas jogo a jogo, ~45 páginas do fitbastats).
7. **SCO1-002** (médio): ~20 datas erradas do ogol (lista no achado) em data/coleta/sco-1/correcoes/; conferir os casos de 2 jogos no mesmo dia da varredura. Fonte nova: fitbastats, transfermarkt.
8. **SCO1-003** (médio): tirar as punições só da RSSSF (Celtic 1920/21, Dunfermline 1997/98); regra: punição da RSSSF só com a Wikipédia junto.
9. **SCO1-005** (médio): rebaixados de 1938/39 — depois da decisão SCO-A.
10. **SCO1-007** (baixo): 3 placares em dúvida — só anotar em EXPLICACOES (1891, 1924, 1938).

### coleta/ned-1/antigo.py e coleta/ned-1/importar.py
11. **NED1-001** (alto): títulos de 1892/93 e 1896/97 (e talvez 1888/89 e 1889/90) — depois da decisão NED-A.
12. **NED1-003** (médio): datas de PSV x Telstar 1969/70 (trocadas) e Twente x PEC Zwolle 1979/80. Fonte nova: transfermarkt.
13. **NED1-006** (baixo): ordem GVAV/Elinkwijk 1957/58 e texto de EXPLICACOES[1957].
14. **NED1-005** (baixo): nomes completos dos artilheiros e "ĳ" -> "ij". Fonte nova: Wikipédia en (List of Dutch football champions).
15. **NED1-004** (baixo): anotar as datas de 1 dia como limite de fonte (documentar.py, LIMITES).

### coleta/comum-europa/documentar.py
16. **BEL1-006** (baixo): seção de punições sem o ajuste dos play-offs e do desempate.

## banco-painel

### gerar_dashboard_v2.py
1. **SCO1-006** (médio): ED com co_campeao: vice vazio e 3º = o 3º da classificação (1890/91: Celtic 3º, sem vice).
2. **NED1-002** (baixo): edição sem campeão sem vice nem degraus no pódio (1892/93, 1896/97, 2019/20).
3. **BEL1-007** (baixo): mostrar a observação curta da edição também quando há campeão.

### painel/index.html
4. **BEL1-003** (médio): coluna Pts com os pontos oficiais nas edições com fases de liga (play-offs belgas e turcos).

### baixar_escudos.py
5. **NED1-007**, **BEL1-008**, **SCO1-008** (baixo): 34 + 20 + 2 escudos que faltam (Wikipédia nl/fr/en); escudos de sucessor já no CL4-033.

## Parar a coleta?

Não. A coleta Europa pode seguir. Antes da próxima liga, vale pôr três travas no código comum, porque os três erros podem
se repetir: data com ano "0000" vinda do ogol (SCO1-001), clube excluído no meio da temporada seguinte contado como
rebaixado (BEL1-001) e punição tirada só da RSSSF (SCO1-003).
