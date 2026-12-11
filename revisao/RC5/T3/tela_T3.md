# RC5, etapa 3, grupo T3: varredura de tela e conferência visual no site (11/12/2026)

Site: https://clubeanalitico.pages.dev (index.html igual ao `painel/index.html` do HEAD c208f36f: conferi de novo com `cmp`).
Telas abertas no Chrome sem janela (Playwright, `channel="chrome"`, perfil próprio em `SCRATCH/RC5/T3/chrome-perfil*`).
Só leitura: nada corrigido. Scripts e saídas em `revisao/RC5/T3/`; prints e textos das telas em `SCRATCH/RC5/T3/`.

## Resumo

- **Varreduras:** `varredura.py` 143 linhas (144 com a contagem) e `datas_repetidas.py` 197, iguais ao agente 1. Das 340:
  (a) 90 com id aberto, (b) 22 não são erro, (c) 228 novas, agrupadas em 4 achados (T3-N01, N02, N03, N07).
  As 189 linhas de datas das coletas estão iguais no pacote (a carga não criou nenhuma).
- **Altos na tela:** 112 ids, 59 competições, 705 telas (Pódio da História, Resumo e Classificação de até 8 edições por id;
  o pódio e a tabela comparados com o pacote por script e, nos casos especiais, lidos um a um). **110 ok, 2 não ok**
  (BRARS1-012: os co-campeões de 1918 não aparecem, T3-N04; SDN1-003: o aviso da D-44 não aparece, T3-N05).
  Em todas as edições citadas (sem o limite de 8), os dados do painel (= site) batem com o pacote (`altos_dados.txt`).
- **Telas gerais:** 10 competições, 102 telas x 2 larguras (1400 e 420) = 204: 0 erro de JavaScript, nenhum
  "undefined/null/NaN/[object", nenhuma página que role de lado no celular. Achados de tela: "Grupo Grupo" no ar (T3-N07),
  rótulos com parêntese aberto no Pódio por clube (T3-N06).
- **Novos:** 7 (`SCRATCH/RC5/novos_T3.csv`): T3-N01 (baixa, coleta-brasil), T3-N02 e T3-N03 (média, coleta-brasil),
  T3-N04, T3-N05 e T3-N07 (média, banco-painel), T3-N06 (baixa, banco-painel).

## 1. Varreduras no banco atual (db/futebol.db de 10/12, 16:41)

Rodei sem mudar nada `revisao/tela/varredura.py` e `revisao/tela/datas_repetidas.py` (só `bra-*`, como o agente 1).
Saídas: `revisao/RC5/T3/varredura_atual.txt` (143 linhas + a linha de contagem no stderr = as 144 do agente 1) e
`revisao/RC5/T3/datas_repetidas_atual.txt` (197 linhas, igual ao agente 1). Classificação linha a linha em
`revisao/RC5/T3/classificacao_linhas.txt` (script `classificar_final.py`); os jogos de cada linha em `classificar_datas.txt`;
banco x pacote em `datas_pacote.txt`.

**Banco x pacote:** nas 189 linhas de `datas_repetidas` que têm pacote de coleta (estaduais, Série C, A2), o pacote tem
exatamente o mesmo número de jogos com clube em 2 jogos no dia (`datas_pacote.py`: 189 "IGUAL"). A carga não criou nenhuma;
são todas da coleta. As 8 das Séries A e B (sem pacote de coleta) são do banco-painel e já têm id.

**Comparação com 03/12 (`revisao/PN4/datas_repetidas_saida.txt`, 248 linhas bra-):** saíram 66 linhas, 36 baixaram, 1 subiu
(pr-1 1961: 3 -> 42 jogos) e 15 são novas (ba-1 1923, 1924, 1926; pa-1 2006, 2007, 2012; pe-1 1991, 1993; pr-1 1962, 1964,
1969, 1992; rs-1 1978, 1979; sc-1 1964). Quase todas as novas vêm de datas que entraram desde 03/12 (antes eram jogos sem data).
Na `varredura.py`, as linhas novas desde 03/12 (`revisao/PN4/varredura_saida.txt`) são: A 1987 (Módulo Amarelo entrou),
A 1999 Grêmio, B 1981, 1989, 1991, B 2000 'Grupo Grupo', B 2026 'Playoff', C 1988 Anápolis.

### datas_repetidas.py: 197 linhas

| classe | linhas | o quê |
|---|---|---|
| (a) id aberto | 64 | SP-021 (22 do Paulista), TL-002 (A 1963, 1989, 1994, 1999), TL-003 + QA-012 (B 1981, 1989), RC-001 + SB-017 (B 1991, 1998), RC4-011 (C 1987 Branco), BRAL1-005 (6), BRABA1-003 (1943, 1949), BRACE1-006 (1961, 2018), RC5-011 (go 2018), BRAMG1-001 (1937, 1959, 1985; 1973 e 1982 com RC5-004), RC5-018 (mt 2018), BRPA1-002/003 (2004, 2006, 2007, 2012, 2015), RC5-009 (pr 1961, 1962: Operário-PR; o resto de 1961 vai no T3-N01/T3-N03), BRARJ1-007 (1913, 1919, 1993, 2000 com RC5-002, 2007), BRARS1-007 (1977), BRARS1-008 (1993, 1995), RC5-010 (sc 1988) |
| (b) não é erro | 16 | sp-2 1985, 1986, 1988: a RSSSF dá as duas datas iguais (A2-027, fechado em 03/12 com "deixar e anotar"); 13 linhas em que todo par tem um W.O. de desistência ou jogo não disputado (n/p) na data marcada: al-1 1983, ba-1 1923, 1924, 1926, 1937, go-1 1970, mg-1 1933, mt-1 1977, 1995, pa-1 1976, 1981, pe-1 1934, pr-1 1974 |
| (c) novo | 117 | T3-N01 (114 linhas, 662 jogos, 15 competições, coleta-brasil), T3-N02 (rs-1 1979, 68 jogos: o 14 de Julho em dobro), T3-N03 (pr-1 1963 e 1964: dois Guarani num cadastro; também a parte Guarani-PR de 1961) |

### varredura.py: 143 linhas

| classe | linhas | o quê |
|---|---|---|
| (a) id aberto | 26 | "clube 2 jogos no mesmo dia": TL-002 (A 1963, 1989, 1994, 1999: 10 linhas), TL-003 + QA-012 (B 1981, 1989: 4), RC-001 + SB-017 (B 1991, 1998: 12) |
| (b) não é erro | 6 | A 1961 "fase fora de ordem" (Zona Norte e Zona Sul da Taça Brasil em paralelo). A 1987 "fase fora de ordem" e "semifinalista fora do top 4": o Módulo Amarelo entrou (SA-031); as fases dos dois módulos correm em paralelo e Sport e Guarani (Final CBF) ficam em 1º-2º, então os semifinalistas da Copa União caem para 5º-6º, como explica a nota do Pódio na tela (31 clubes: Sport e Guarani, os 16 do Verde, os outros 13 do Amarelo). B 2001 "Quartas depois da Repescagem do rebaixamento": ordem por nível de fase, classificação certa (SB-003 corrigido); na tela a Repescagem aparece entre a Primeira fase e as Quartas, só cosmético. B 2026 "fase em inglês": "Playoff de acesso" é o nome em português da CBF. D 2026 "Semifinal depois da Repescagem": jogadas nas mesmas semanas |
| (c) novo | 111 | 109 "'Grupo Grupo'": **o erro está no ar** -> T3-N07 (ver abaixo); C 1988 Anápolis e Comercial-MS em 23/11/1988 (2 linhas, vão no T3-N01) |

Sobre o "'Grupo Grupo'": o código do painel parece certo (`/^grupo\b/i.test(sg) ? '' : 'Grupo '`), mas no
`painel/index.html` (= site) o `\b` é um caractere backspace (0x08): a string JS do `gerar_dashboard_v2.py` (linha 2317) não é
raw e o Python troca `\b` por backspace. A regex nunca casa e o site mostra "GRUPO GRUPO A" (conferido na tela: Série B 1971 e
2000, aba Jogos, Primeira fase; print `SCRATCH/RC5/T3/prints/serie-b_jogos_1971_primeira_fase.png`). TL-001, CB-014 e SLV1-008
estão fechados como corrigidos; a varredura de 03/12 já listava 383 dessas linhas.

Observação: o site não mostra a data dos jogos (a aba Jogos lista rodada/fase, clubes e placar; `EDS.jogos` não tem data),
então nenhuma dessas datas aparece hoje no site; o que aparece é o efeito delas (ordem de fases) e os clubes duplicados do
T3-N02 e T3-N03, que mudam a Classificação.

## 2. Telas dos altos corrigidos (entrada SCRATCH/RC5/altos_T3.csv: 112 ids)

Como conferi:
1. `altos_alvos.py`: para cada id, as edições citadas no `edicao` e na RECONF que existem no painel (até 8 por id na tela).
2. `tela.py`: abriu no site, por competição, História > Pódio e, por edição, Resumo e Classificação (705 telas, 0 erro de
   JavaScript; textos em `SCRATCH/RC5/T3/altos_site.jsonl`).
3. `altos_comparar.py` -> `altos_comparar.txt`: compara o que a tela mostra com o pacote: Pódio do Resumo (1º, 2º, 3º) x
   `edicoes.csv` (campeão, vice) e 3º da `classificacao_final.csv`; JOGOS do Resumo x jogos do pacote; Classificação (as 20
   linhas que a tela mostra antes do botão "Ver todos os N clubes": posição, clube, PTS, J) x `classificacao_final.csv`.
   Resultado: pódio igual ao pacote em 340 das 346 edições abertas (id x edição); as 6 restantes são edições sem campeão, em que o site não pinta
   pódio (D-31: col-1 1989, slv-1 2020 Clausura, mex-1 1930/31 e 2020 Clausura, cuw-1 2023/24) e ecu-1 1972 (RC5-023, aberto);
   Classificação sem diferença nenhuma, fora as edições sem jogos (o site monta a linha do campeão/vice: bra-rs-1 1918,
   bra-pa-1 1971). JOGOS do Resumo: igual ao pacote sem contar W.O. e n/p (as 17 diferenças são todas W.O./n/p).
4. `altos_dados.py` -> `altos_dados.txt`: a mesma conta nos dados do painel (= site) em TODAS as edições citadas: igual ao
   pacote em todas, fora as mesmas edições sem campeão.
5. Rebaixados (`altos_rebaixados.txt`): o site não tem marca de "rebaixado" na Classificação; só a faixa vermelha da Corrida
   (edições com tabela rodada a rodada) e o "Caíram para" de Participantes nas competições com divisão de baixo no painel.
   Onde há Corrida, a faixa bate com os rebaixados do pacote (gre-1 2004/05, nor-1 1980/83/87/88, sui-1 1943/44, aut-1 1984/85
   e 1993/94, sco-1 2011/12, bel-1 2001/02 e 2008/09); nas outras edições a tela não mostra a situação, e a Classificação
   (ordem e números) está igual ao pacote. Contei esses ids como ok.
6. Casos especiais lidos um a um no texto das telas (notas na tabela).

**Resultado: 112 altos conferidos na tela; 110 ok; 2 não ok (BRARS1-012 e SDN1-003).** Todos os de campeão/vice/pódio
conferidos (o pódio da História e o do Resumo de cada edição aberta).

Uma linha por id (a URL é a primeira edição aberta; as outras estão em `altos_comparar.txt`):

| id | competição | tela (URL) | o que a tela mostra | ok? |
|---|---|---|---|---|
| AR-005 | arg-1 | https://clubeanalitico.pages.dev/?c=arg-1#campeonato/resumo/2008/09%20Apertura | 2008/09 Apertura: Pódio 1º Boca Juniors / 2º Tigre / 3º San Lorenzo; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| AR-010 | arg-1 | https://clubeanalitico.pages.dev/?c=arg-1#campeonato/resumo/1912%20Asociaci%C3%B3n | 1912 Asociación: Pódio 1º Quilmes / 2º San Isidro / 3º Racing Club; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| AR-012 | arg-1 | https://clubeanalitico.pages.dev/?c=arg-1#campeonato/resumo/1895 | 1895: Pódio 1º Lomas Athletic / 2º Lomas Academicals / 3º Flores Athletic; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| AR-013 | arg-1 | https://clubeanalitico.pages.dev/?c=arg-1#campeonato/resumo/1896 | 1896: Pódio 1º Lomas Academicals / 2º Flores Athletic / 3º Lomas Athletic; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| A2-009 | bra-sp-2 | https://clubeanalitico.pages.dev/?c=bra-sp-2#campeonato/resumo/1950 | 1950: Pódio 1º Radium / 2º Botafogo-SP / 3º Francana; 4 edição(ões) abertas: pódio = pacote em 4/4, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1950: sem Corrida (pacote rebaixados -) ; 1979: sem Corrida (pacote rebaixados -) ; 2001: faixa [15, 16] x pacote - DIFERENTE ; 2002: sem Corrida (pacote rebaix). pódios 1950 (Radium, Botafogo-SP), 1979, 2001, 2002 = pacote; 'acesso' não tem marca na tela da A2 (só em Participantes do Paulista); a Corrida de 2001 pinta 15º-16º de rebaixamento, que vem da zona do classificacao_rodada.csv do pacote (o classificacao_final de 2001 não tem rebaixado): ver nota no fim | ok |
| CO-001 | col-1 | https://clubeanalitico.pages.dev/?c=col-1#campeonato/resumo/1955 | 1955: Pódio 1º Independiente Medellín / 2º Atlético Nacional / 3º Deportes Quindío; 8 edição(ões) abertas (de 21): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. vices = pacote; 1989 sem Pódio, com a nota 'Sem campeão: título não concedido...' (o vice pelo 2º do RC4-025 saiu) | ok |
| CO-002 | col-1 | https://clubeanalitico.pages.dev/?c=col-1#campeonato/resumo/1967 | 1967: Pódio 1º Deportivo Cali / 2º Millonarios / 3º América de Cali; 8 edição(ões) abertas: pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| CO-006 | col-1 | https://clubeanalitico.pages.dev/?c=col-1#campeonato/resumo/1976 | 1976: Pódio 1º Atlético Nacional / 2º Deportivo Cali / 3º Millonarios; 4 edição(ões) abertas: pódio = pacote em 3/4, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1989: 242 jogos, sem Pódio (sem campeão); 1976, 1986, 1988 = pacote | ok |
| CO-007 | col-1 | https://clubeanalitico.pages.dev/?c=col-1#campeonato/resumo/1992 | 1992: Pódio 1º América de Cali / 2º Atlético Nacional / 3º Deportivo Cali; 3 edição(ões) abertas: pódio = pacote em 3/3, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1992: sem Corrida (pacote rebaixados [16]) ; 1996/97: sem Corrida (pacote rebaixados [14, 16]) ; 2021 Finalización: sem Corrida (pacote rebaixados [16, 20])) | ok |
| PY-003 | par-1 | https://clubeanalitico.pages.dev/?c=par-1#campeonato/resumo/1909 | 1909: Pódio 1º Nacional de Asunción / 2º Libertad / 3º Olimpia; 8 edição(ões) abertas (de 36): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| PY-004 | par-1 | https://clubeanalitico.pages.dev/?c=par-1#campeonato/resumo/1986 | 1986: Pódio 1º Sol de América / 2º Olimpia / 3º Atlético Colegiales; 8 edição(ões) abertas (de 9): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| EC-001 | ecu-1 | https://clubeanalitico.pages.dev/?c=ecu-1#campeonato/resumo/1970 | 1970: Pódio 1º Barcelona de Guayaquil / 2º Emelec / 3º América de Quito; 8 edição(ões) abertas (de 23): pódio = pacote em 7/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. edições do id = pacote; 1972 tem a regressão do RC5-023 (Pódio Emelec 1º, El Nacional 2º, sem 3º; Classificação com Barcelona 1º): fica com o RC5-023 | ok |
| EC-003 | ecu-1 | https://clubeanalitico.pages.dev/?c=ecu-1#campeonato/resumo/2009 | 2009: Pódio 1º Deportivo Quito / 2º Deportivo Cuenca / 3º Emelec; 4 edição(ões) abertas: pódio = pacote em 4/4, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| CH-005 | chi-1 | https://clubeanalitico.pages.dev/?c=chi-1#campeonato/resumo/1969 | 1969: Pódio 1º Universidad de Chile / 2º Rangers de Talca / 3º Deportes Temuco; 5 edição(ões) abertas: pódio = pacote em 5/5, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| CH-009 | chi-1 | https://clubeanalitico.pages.dev/?c=chi-1#campeonato/resumo/1997%20Apertura | 1997 Apertura: Pódio 1º Universidad Católica / 2º Colo Colo / 3º Universidad de Chile; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| CH-010 | chi-1 | https://clubeanalitico.pages.dev/?c=chi-1#campeonato/resumo/1954 | 1954: Pódio 1º Universidad Católica / 2º Colo Colo / 3º Audax Italiano; 8 edição(ões) abertas (de 12): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1954: sem Corrida (pacote rebaixados [14]) ; 1955: sem Corrida (pacote rebaixados [14]) ; 1961: sem Corrida (pacote rebaixados -) ; 1975: sem Corrida (pacote re) | ok |
| RC4-004 | ita-1 | https://clubeanalitico.pages.dev/?c=ita-1#campeonato/resumo/1901 | 1901: Pódio 1º Milan / 2º Genoa / 3º Juventus; 4 edição(ões) abertas: pódio = pacote em 4/4, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRASC1-001 | bra-sc-1 | https://clubeanalitico.pages.dev/?c=bra-sc-1#campeonato/resumo/1967 | 1967: Pódio 1º Metropol / 2º Marcílio Dias / 3º Guarani (Lages); 3 edição(ões) abertas: pódio = pacote em 3/3, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRASC1-002 | bra-sc-1 | https://clubeanalitico.pages.dev/?c=bra-sc-1#campeonato/resumo/1960 | 1960: Pódio 1º Metropol / 2º Marcílio Dias / 3º Avaí; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRASC1-003 | bra-sc-1 | https://clubeanalitico.pages.dev/?c=bra-sc-1#campeonato/resumo/1973 | 1973: Pódio 1º Avaí / 2º Juventus de Rio do Sul / 3º Figueirense; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRAGO1-001 | bra-go-1 | https://clubeanalitico.pages.dev/?c=bra-go-1#campeonato/resumo/1990 | 1990: Pódio 1º Goiás / 2º Mineiros / 3º Goiânia; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRAGO1-002 | bra-go-1 | https://clubeanalitico.pages.dev/?c=bra-go-1#campeonato/resumo/2000 | 2000: Pódio 1º Goiás / 2º Anapolina / 3º Anápolis; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (2000: sem Corrida (pacote rebaixados [7, 8, 11, 12, 13, 14])) | ok |
| BRAGO1-003 | bra-go-1 | https://clubeanalitico.pages.dev/?c=bra-go-1#campeonato/resumo/1958 | 1958: Pódio 1º Goiânia / 2º Atlético-GO / 3º Vila Nova-GO; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRACE1-002 | bra-ce-1 | https://clubeanalitico.pages.dev/?c=bra-ce-1#campeonato/resumo/2016 | 2016: Pódio 1º Fortaleza / 2º Atlético Cearense / 3º Guarani de Juazeiro; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (2016: sem Corrida (pacote rebaixados [9, 10]) ; 2024: sem Corrida (pacote rebaixados [8, 10])) | ok |
| BRABA1-001 | bra-ba-1 | https://clubeanalitico.pages.dev/?c=bra-ba-1#campeonato/resumo/1991 | 1991: Pódio 1º Bahia / 2º Fluminense-BA / 3º Vitória; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRAPE1-003 | bra-pe-1 | https://clubeanalitico.pages.dev/?c=bra-pe-1#campeonato/resumo/2008 | 2008: Pódio 1º Sport / 2º Náutico / 3º Central; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (2008: sem Corrida (pacote rebaixados [7, 10]) ; 2021: sem Corrida (pacote rebaixados [9, 10])) | ok |
| CL4-009 | bra-rs-1 | https://clubeanalitico.pages.dev/?c=bra-rs-1#campeonato/resumo/1927 | 1927: Pódio 1º Internacional / 2º Bagé / 3º 14 de Julho; 5 edição(ões) abertas: pódio = pacote em 5/5, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1933: São Paulo-RS 1º (5 V), nome sem caractere quebrado | ok |
| CL4-023 | aut-1 | https://clubeanalitico.pages.dev/?c=aut-1#campeonato/resumo/1960/61 | 1960/61: Pódio 1º Austria Viena / 2º First Vienna / 3º Wiener AC; 4 edição(ões) abertas: pódio = pacote em 4/4, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRARJ1-001 | bra-rj-1 | https://clubeanalitico.pages.dev/?c=bra-rj-1#campeonato/resumo/1915 | 1915: Pódio 1º Flamengo / 2º Fluminense / 3º América-RJ; 8 edição(ões) abertas (de 15): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRARJ1-003 | bra-rj-1 | https://clubeanalitico.pages.dev/?c=bra-rj-1#campeonato/resumo/1955 | 1955: Pódio 1º Flamengo / 2º América-RJ / 3º Vasco; 5 edição(ões) abertas: pódio = pacote em 5/5, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRARS1-001 | bra-rs-1 | https://clubeanalitico.pages.dev/?c=bra-rs-1#campeonato/resumo/1927 | 1927: Pódio 1º Internacional / 2º Bagé / 3º 14 de Julho; 4 edição(ões) abertas: pódio = pacote em 4/4, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1933: São Paulo-RS 1º, nome sem caractere quebrado | ok |
| BRARS1-002 | bra-rs-1 | https://clubeanalitico.pages.dev/?c=bra-rs-1#campeonato/resumo/1921 | 1921: Pódio 1º Grêmio / 2º Riograndense / 3º Brasil de Pelotas; 4 edição(ões) abertas: pódio = pacote em 4/4, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRARS1-003 | bra-rs-1 | https://clubeanalitico.pages.dev/?c=bra-rs-1#campeonato/resumo/1986 | 1986: Pódio 1º Grêmio / 2º Internacional / 3º Juventude; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRARS1-012 | bra-rs-1 | https://clubeanalitico.pages.dev/?c=bra-rs-1#campeonato/resumo/1918 | 1918: Pódio 1º Brasil de Pelotas; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 1 diferença(s) do pacote. Resumo 1918: aviso da D-27 e título não conta (ok), mas o Pódio e a Classificação mostram só o Brasil de Pelotas; Cruzeiro-RS e 14 de Julho (co-campeões no banco, tabela edicao_co_campeao) não aparecem -> T3-N04 | não ok |
| BRAPR1-001 | bra-pr-1 | https://clubeanalitico.pages.dev/?c=bra-pr-1#campeonato/resumo/1923 | 1923: Pódio 1º Britânia / 2º Operário-PR / 3º Água Verde; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1923 e 1940: Operário-PR em 2º com a etiqueta 'vice oficial' no Pódio | ok |
| BRAPR1-003 | bra-pr-1 | https://clubeanalitico.pages.dev/?c=bra-pr-1#campeonato/resumo/1920 | 1920: Pódio 1º Britânia / 2º Coritiba / 3º Água Verde; 3 edição(ões) abertas: pódio = pacote em 3/3, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRAPR1-008 | bra-pr-1 | https://clubeanalitico.pages.dev/?c=bra-pr-1#campeonato/resumo/2014 | 2014: Pódio 1º Londrina / 2º Maringá / 3º Athletico-PR; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRAL1-001 | bra-al-1 | https://clubeanalitico.pages.dev/?c=bra-al-1#campeonato/resumo/1983 | 1983: Pódio 1º CRB / 2º CSA / 3º ASA; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRAL1-002 | bra-al-1 | https://clubeanalitico.pages.dev/?c=bra-al-1#campeonato/resumo/2008 | 2008: Pódio 1º CSA / 2º ASA / 3º Corinthians-AL; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRPA1-001 | bra-pa-1 | https://clubeanalitico.pages.dev/?c=bra-pa-1#campeonato/resumo/1970 | 1970: Pódio 1º Tuna Luso / 2º Paysandu / 3º Remo; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 2 diferença(s) do pacote. 1971: Pódio Paysandu 1º e Remo 2º, sem jogos (JOGOS —), artilheiro Bené 20 | ok |
| BRPA1-004 | bra-pa-1 | https://clubeanalitico.pages.dev/?c=bra-pa-1#campeonato/resumo/1908 | 1908: Pódio 1º União Sportiva / 2º Sport Club do Pará / 3º Pará Club; 3 edição(ões) abertas: pódio = pacote em 3/3, Classificação (20 primeiras linhas) com 2 diferença(s) do pacote. 1908 vice Sport Club do Pará, 1924 vice Paysandu, 1971 vice Remo | ok |
| BRMT1-001 | bra-mt-1 | https://clubeanalitico.pages.dev/?c=bra-mt-1#campeonato/resumo/1943 | 1943: Pódio 1º Paulistano-MT / 2º Mixto / 3º Dom Bosco-MT; 5 edição(ões) abertas: pódio = pacote em 5/5, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRMT1-002 | bra-mt-1 | https://clubeanalitico.pages.dev/?c=bra-mt-1#campeonato/resumo/1976 | 1976: Pódio 1º Operário-MS / 2º Mixto / 3º União-MT; 6 edição(ões) abertas: pódio = pacote em 6/6, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRMT1-003 | bra-mt-1 | https://clubeanalitico.pages.dev/?c=bra-mt-1#campeonato/resumo/2004 | 2004: Pódio 1º Cuiabá / 2º União-MT / 3º Mixto; 3 edição(ões) abertas: pódio = pacote em 3/3, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BRAM1-001 | bra-am-1 | https://clubeanalitico.pages.dev/?c=bra-am-1#campeonato/resumo/1996 | 1996: Pódio 1º Nacional-AM / 2º Cliper / 3º Rio Negro-AM; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| CHICOPA-001 | chi-copa | https://clubeanalitico.pages.dev/?c=chi-copa#campeonato/resumo/1983 | 1983: Pódio 1º Universidad Católica / 2º O'Higgins / 3º Palestino; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1983 = Copa Polla Gol: 210 jogos, U. Católica 1º, O'Higgins 2º, Palestino 3º, 20 clubes | ok |
| PARCOPA-001 | par-copa | https://clubeanalitico.pages.dev/?c=par-copa#campeonato/resumo/2023 | 2023: Pódio 1º Libertad / 2º Sportivo Trinidense / 3º Nacional de Asunción; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| VENCOPA-002 | ven-copa | https://clubeanalitico.pages.dev/?c=ven-copa#campeonato/resumo/1971 | 1971: Pódio 1º Estudiantes de Mérida / 2º Unión Deportiva Canarias / 3º Anzoátegui FC (1967); 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1971: vice UD Canarias, com a nota da divergência (D-57 c) | ok |
| NCL1-001 | ncl-1 | https://clubeanalitico.pages.dev/?c=ncl-1#campeonato/resumo/1998 | 1998: Pódio 1º AS Poum / 2º JS Traput / 3º Wé-Luécilla; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BOL1-005 | bol-1 | https://clubeanalitico.pages.dev/?c=bol-1#campeonato/resumo/1968 | 1968: Pódio 1º Bolívar / 2º Litoral de Cochabamba / 3º Guabirá; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| BOL1-009 | bol-1 | https://clubeanalitico.pages.dev/?c=bol-1#campeonato/resumo/1977 | 1977: Pódio 1º The Strongest / 2º Oriente Petrolero / 3º Jorge Wilstermann; 8 edição(ões) abertas: pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| VEN1-002 | ven-1 | https://clubeanalitico.pages.dev/?c=ven-1#campeonato/resumo/1972 | 1972: Pódio 1º Deportivo Italia / 2º Deportivo Galicia / 3º Anzoátegui FC (1967); 8 edição(ões) abertas (de 16): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| VEN1-005 | ven-1 | https://clubeanalitico.pages.dev/?c=ven-1#campeonato/resumo/1966 | 1966: Pódio 1º Deportivo Italia / 2º Deportivo Portugués / 3º Deportivo Galicia; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| UAE1-001 | uae-1 | https://clubeanalitico.pages.dev/?c=uae-1#campeonato/resumo/1985/86 | 1985/86: Pódio 1º Al-Nasr de Dubai / 2º Al-Wasl / 3º Sharjah; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| UAE1-002 | uae-1 | https://clubeanalitico.pages.dev/?c=uae-1#campeonato/resumo/1982/83 | 1982/83: Pódio 1º Al-Wasl / 2º Sharjah; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1982/83: Pódio Al-Wasl 1º (25 pontos), Sharjah 2º; 'só a tabela final desta edição' | ok |
| UAE1-003 | uae-1 | https://clubeanalitico.pages.dev/?c=uae-1#campeonato/resumo/1989/90 | 1989/90: Pódio 1º Al-Shabab de Dubai / 2º Al-Wasl / 3º Sharjah; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| ARG2-002 | arg-2 | https://clubeanalitico.pages.dev/?c=arg-2#campeonato/resumo/2024 | 2024: Pódio 1º Aldosivi / 2º San Martín de Tucumán / 3º San Martín de San Juan; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| ARG2-003 | arg-2 | https://clubeanalitico.pages.dev/?c=arg-2#campeonato/resumo/2015 | 2015: Pódio 1º Atlético Tucumán / 2º Patronato / 3º Ferro Carril Oeste; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| ARG2-007 | arg-2 | https://clubeanalitico.pages.dev/?c=arg-2#campeonato/resumo/1969 | 1969: Pódio 1º Ferro Carril Oeste / 2º San Telmo / 3º Arsenal de Sarandí; 5 edição(ões) abertas: pódio = pacote em 5/5, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| COL2-001 | col-2 | https://clubeanalitico.pages.dev/?c=col-2#campeonato/resumo/2025-II | 2025-II: Pódio 1º Cúcuta Deportivo / 2º Real Cundinamarca / 3º Atlético Huila; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| ECU2-001 | ecu-2 | https://clubeanalitico.pages.dev/?c=ecu-2#campeonato/resumo/2000 | 2000: Pódio 1º LDU de Portoviejo / 2º Delfín / 3º Audaz Octubrino; 8 edição(ões) abertas (de 10): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| ECU2-002 | ecu-2 | https://clubeanalitico.pages.dev/?c=ecu-2#campeonato/resumo/2018 | 2018: Pódio 1º Mushuc Runa / 2º América de Quito / 3º Fuerza Amarilla; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| URU2-001 | uru-2 | https://clubeanalitico.pages.dev/?c=uru-2#campeonato/resumo/2009/10 | 2009/10: Pódio 1º El Tanque Sisley / 2º Bella Vista / 3º Miramar Misiones; 8 edição(ões) abertas (de 15): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| TUR1-001 | tur-1 | https://clubeanalitico.pages.dev/?c=tur-1#campeonato/resumo/1946%20%28Mill%C3%AE%20K%C3%BCme%29 | 1946 (Millî Küme): Pódio 1º Fenerbahçe / 2º Beşiktaş / 3º Kayagücü; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1946 (Millî Küme): edição não oficial (sem título), tabela Fenerbahçe 1º, Beşiktaş 2º, Kayagücü 3º | ok |
| TUR1-002 | tur-1 | https://clubeanalitico.pages.dev/?c=tur-1#campeonato/resumo/1962/63 | 1962/63: Pódio 1º Galatasaray / 2º Beşiktaş / 3º Fenerbahçe; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1962/63: sem Corrida (pacote rebaixados [19, 20, 21, 22])) | ok |
| GRE1-001 | gre-1 | https://clubeanalitico.pages.dev/?c=gre-1#campeonato/resumo/2007/08 | 2007/08: Pódio 1º Olympiacos / 2º Panathinaikos / 3º AEK Atenas; 6 edição(ões) abertas: pódio = pacote em 6/6, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| GRE1-002 | gre-1 | https://clubeanalitico.pages.dev/?c=gre-1#campeonato/resumo/1932/33 | 1932/33: Pódio 1º Olympiacos / 2º Aris Salônica / 3º AEK Atenas; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| GRE1-003 | gre-1 | https://clubeanalitico.pages.dev/?c=gre-1#campeonato/resumo/2004/05 | 2004/05: Pódio 1º Olympiacos / 2º Panathinaikos / 3º AEK Atenas; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (2004/05: faixa [14, 15, 16] x pacote [14, 15, 16] OK) | ok |
| CYP1-004 | cyp-1 | https://clubeanalitico.pages.dev/?c=cyp-1#campeonato/resumo/1935/36 | 1935/36: Pódio 1º APOEL / 2º Enosis Neon Trust / 3º Çetinkaya; 8 edição(ões) abertas (de 9): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1935/36: sem Corrida (pacote rebaixados -) ; 1936/37: sem Corrida (pacote rebaixados -) ; 1937/38: sem Corrida (pacote rebaixados -) ; 1938/39: sem Corrida (pac) | ok |
| NOR1-002 | nor-1 | https://clubeanalitico.pages.dev/?c=nor-1#campeonato/resumo/1938/39 | 1938/39: Pódio 1º Fredrikstad / 2º Skeid / 3º Rosenborg; 6 edição(ões) abertas: pódio = pacote em 6/6, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1938/39: sem Corrida (pacote rebaixados [64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75]) ; 1947/48: sem Corrida (pacote rebaixados [6, 8, 11, 17, 19, 20, 21, 2) | ok |
| SUI1-001 | sui-1 | https://clubeanalitico.pages.dev/?c=sui-1#campeonato/resumo/1921/22 | 1921/22: Pódio 1º Servette / 2º Luzern / 3º Blue Stars Zürich; 3 edição(ões) abertas: pódio = pacote em 3/3, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1921/22: sem Corrida (pacote rebaixados -) ; 1943/44: faixa [14] x pacote [14] OK ; 2001/02: sem Corrida (pacote rebaixados [3, 8, 11])) | ok |
| AUT1-001 | aut-1 | https://clubeanalitico.pages.dev/?c=aut-1#campeonato/resumo/1984/85 | 1984/85: Pódio 1º Austria Viena / 2º Rapid Viena / 3º LASK; 5 edição(ões) abertas: pódio = pacote em 5/5, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1984/85: faixa [12, 13, 14, 15, 16] x pacote [12, 13, 14, 15, 16] OK ; 1985/86: sem Corrida (pacote rebaixados [11, 12]) ; 1990/91: sem Corrida (pacote rebaixad) | ok |
| AUT1-002 | aut-1 | https://clubeanalitico.pages.dev/?c=aut-1#campeonato/resumo/1985/86 | 1985/86: Pódio 1º Austria Viena / 2º Rapid Viena / 3º Wacker Innsbruck; 4 edição(ões) abertas: pódio = pacote em 4/4, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1985/86: sem Corrida (pacote rebaixados [11, 12]) ; 1991/92: sem Corrida (pacote rebaixados [10, 11, 12]) ; 1992/93: sem Corrida (pacote rebaixados [10, 11]) ; ) | ok |
| NED1-001 | ned-1 | https://clubeanalitico.pages.dev/?c=ned-1#campeonato/resumo/1892/93 | 1892/93: Pódio 1º Koninklijke HFC / 2º HVV Den Haag / 3º RC&VV Rotterdam; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1892/93 Koninklijke HFC campeão com a nota da D-40; 1896/97 RAP | ok |
| SCO1-004 | sco-1 | https://clubeanalitico.pages.dev/?c=sco-1#campeonato/resumo/2011/12 | 2011/12: Pódio 1º Celtic / 2º Rangers / 3º Motherwell; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (2011/12: faixa [12] x pacote [12] OK) | ok |
| BEL1-001 | bel-1 | https://clubeanalitico.pages.dev/?c=bel-1#campeonato/resumo/2001/02 | 2001/02: Pódio 1º Genk / 2º Club Brugge / 3º Anderlecht; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (2001/02: faixa [10, 17] x pacote [10, 17] OK ; 2008/09: faixa [15, 17, 18] x pacote [15, 17, 18] OK) | ok |
| POL1-001 | pol-1 | https://clubeanalitico.pages.dev/?c=pol-1#campeonato/resumo/1952 | 1952: Pódio 1º Ruch Chorzów / 2º Polonia Bytom / 3º Cracovia; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| HON1-003 | hon-1 | https://clubeanalitico.pages.dev/?c=hon-1#campeonato/resumo/1967/68 | 1967/68: Pódio 1º Olimpia de Tegucigalpa / 2º Marathón / 3º Honduras Progreso; 8 edição(ões) abertas (de 10): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1967/68: sem Corrida (pacote rebaixados [10]) ; 1982: sem Corrida (pacote rebaixados [10]) ; 1985: sem Corrida (pacote rebaixados [10]) ; 1989/90: sem Corrida () | ok |
| CRC1-001 | crc-1 | https://clubeanalitico.pages.dev/?c=crc-1#campeonato/resumo/1999/00 | 1999/00: Pódio 1º Alajuelense / 2º Saprissa / 3º Santos de Guápiles; 4 edição(ões) abertas: pódio = pacote em 4/4, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| CRC1-002 | crc-1 | https://clubeanalitico.pages.dev/?c=crc-1#campeonato/resumo/2000/01 | 2000/01: Pódio 1º Alajuelense / 2º Herediano / 3º Saprissa; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| CRC1-003 | crc-1 | https://clubeanalitico.pages.dev/?c=crc-1#campeonato/resumo/1995/96 | 1995/96: Pódio 1º Alajuelense / 2º Cartaginés / 3º Herediano; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| CRC1-004 | crc-1 | https://clubeanalitico.pages.dev/?c=crc-1#campeonato/resumo/1932 | 1932: Pódio 1º Herediano / 2º Orión / 3º Gimnástica Española; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| GUA1-002 | gua-1 | https://clubeanalitico.pages.dev/?c=gua-1#campeonato/resumo/1957/58 | 1957/58: Pódio 1º Comunicaciones / 2º Municipal / 3º Aurora de Guatemala; 8 edição(ões) abertas (de 14): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| SLV1-001 | slv-1 | https://clubeanalitico.pages.dev/?c=slv-1#campeonato/resumo/2020%20Clausura | 2020 Clausura: Pódio (sem pódio); 1 edição(ões) abertas: pódio = pacote em 0/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 2020 Clausura sem Pódio e sem campeão, com a nota; Classificação = pacote | ok |
| SLV1-002 | slv-1 | https://clubeanalitico.pages.dev/?c=slv-1#campeonato/resumo/1987/88 | 1987/88: Pódio 1º Águila / 2º FAS / 3º Luis Ángel Firpo; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| SDN1-003 | sdn-1 | https://clubeanalitico.pages.dev/?c=sdn-1#campeonato/resumo/1962 | 1962: Pódio 1º Al-Hilal de Omdurman; 7 edição(ões) abertas: pódio = pacote em 7/7, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. pódios = lista da RSSSF (ok), mas o aviso da D-44 (competicao.observacao: 'a contagem de títulos usada no Sudão difere...') não aparece em tela nenhuma (História, Resumo) -> T3-N05; a nota própria de 1988 também não (Resumo 1988 só com Al-Hilal 1º e Al-Merreikh 2º), como a RECONF já diz | não ok |
| MLI1-003 | mli-1 | https://clubeanalitico.pages.dev/?c=mli-1#campeonato/resumo/1990/91 | 1990/91: Pódio (sem pódio); 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1993/94 só Stade Malien 1º, com a nota da D-45; 1990/91 'Sem campeão: anulado (golpe de Estado de março de 1991)' | ok |
| EGY1-002 | egy-1 | https://clubeanalitico.pages.dev/?c=egy-1#campeonato/resumo/1975/76 | 1975/76: Pódio 1º Al-Ahly / 2º Ghazl El-Mahalla / 3º Zamalek; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1975/76: sem Corrida (pacote rebaixados [16, 17, 18, 19, 20, 21, 22, 23, 24]) ; 1977/78: sem Corrida (pacote rebaixados [11, 12, 13, 14])) | ok |
| EGY1-003 | egy-1 | https://clubeanalitico.pages.dev/?c=egy-1#campeonato/resumo/1993/94 | 1993/94: Pódio 1º Al-Ahly / 2º Ismaily / 3º Zamalek; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote; rebaixados: a tela só marca na faixa da Corrida (1993/94: sem Corrida (pacote rebaixados [12, 13, 14])) | ok |
| MAR1-001 | mar-1 | https://clubeanalitico.pages.dev/?c=mar-1#campeonato/resumo/1972/73 | 1972/73: Pódio 1º KAC Kénitra / 2º MAS Fès / 3º Raja Casablanca; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| MAR1-002 | mar-1 | https://clubeanalitico.pages.dev/?c=mar-1#campeonato/resumo/1973/74 | 1973/74: Pódio 1º Raja Béni Mellal / 2º Raja Casablanca / 3º DH El Jadida; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| ALG1-001 | alg-1 | https://clubeanalitico.pages.dev/?c=alg-1#campeonato/resumo/2019/20 | 2019/20: Pódio 1º CR Belouizdad / 2º MC Alger / 3º ES Sétif; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| ALG1-002 | alg-1 | https://clubeanalitico.pages.dev/?c=alg-1#campeonato/resumo/1999/00 | 1999/00: Pódio 1º CR Belouizdad / 2º MO Constantine / 3º MC Oran; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| NGA1-001 | nga-1 | https://clubeanalitico.pages.dev/?c=nga-1#campeonato/resumo/1985 | 1985: Pódio 1º New Nigerian Bank; 3 edição(ões) abertas: pódio = pacote em 3/3, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1985 só New Nigerian Bank 1º ('A RSSSF só traz o campeão'); 1995 e 1998 = pacote | ok |
| GHA1-001 | gha-1 | https://clubeanalitico.pages.dev/?c=gha-1#campeonato/resumo/1969 | 1969: Pódio 1º Asante Kotoko / 2º Susu Biribi / 3º Ebusua Dwarfs; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| USA1-001 | usa-1 | https://clubeanalitico.pages.dev/?c=usa-1#campeonato/resumo/1926/27 | 1926/27: Pódio 1º Bethlehem Steel / 2º Boston Wonder Workers / 3º Fall River Marksmen; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| USA1-002 | usa-1 | https://clubeanalitico.pages.dev/?c=usa-1#campeonato/resumo/1921/22 | 1921/22: Pódio 1º Bethlehem Steel / 2º New York Field Club / 3º Todd Shipyards; 8 edição(ões) abertas: pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| MEX1-001 | mex-1 | https://clubeanalitico.pages.dev/?c=mex-1#campeonato/resumo/1930/31 | 1930/31: Pódio (sem pódio); 2 edição(ões) abertas: pódio = pacote em 0/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1930/31 e 2020 Clausura sem Pódio (sem campeão nem vice), D-31 | ok |
| CAN1-001 | can-1 | https://clubeanalitico.pages.dev/?c=can-1#campeonato/resumo/1987 | 1987: Pódio 1º Calgary Kickers / 2º Hamilton Steelers / 3º Ottawa Intrepid; 5 edição(ões) abertas: pódio = pacote em 5/5, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| CAN1-002 | can-1 | https://clubeanalitico.pages.dev/?c=can-1#campeonato/resumo/2019 | 2019: Pódio 1º Forge FC / 2º Cavalry FC / 3º Inter Toronto; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| JAM1-001 | jam-1 | https://clubeanalitico.pages.dev/?c=jam-1#campeonato/resumo/1998/99 | 1998/99: Pódio 1º Tivoli Gardens / 2º Harbour View / 3º Arnett Gardens; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| JAM1-003 | jam-1 | https://clubeanalitico.pages.dev/?c=jam-1#campeonato/resumo/1997/98 | 1997/98: Pódio 1º Waterhouse / 2º Montego Bay United / 3º Arnett Gardens; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| CUW1-001 | cuw-1 | https://clubeanalitico.pages.dev/?c=cuw-1#campeonato/resumo/2009/10 | 2009/10: Pódio 1º Hubentut Fortuna / 2º Centro Barber / 3º Centro Dominguito; 8 edição(ões) abertas (de 12): pódio = pacote em 8/8, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| CUW1-002 | cuw-1 | https://clubeanalitico.pages.dev/?c=cuw-1#campeonato/resumo/2023/24 | 2023/24: Pódio (sem pódio); 1 edição(ões) abertas: pódio = pacote em 0/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 2023/24: 'Sem campeão: torneio não terminado (abandonado)', sem Pódio, Classificação com os 10 clubes | ok |
| HAI1-003 | hai-1 | https://clubeanalitico.pages.dev/?c=hai-1#campeonato/resumo/2025/26%20Cl%C3%B4ture | 2025/26 Clôture: Pódio 1º Violette / 2º Baltimore; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 2025/26 Clôture: Violette 1º, Baltimore 2º, sem jogos | ok |
| TRI1-001 | tri-1 | https://clubeanalitico.pages.dev/?c=tri-1#campeonato/resumo/1999 | 1999: Pódio 1º Defence Force / 2º Joe Public / 3º W Connection; 7 edição(ões) abertas: pódio = pacote em 7/7, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| TRI1-002 | tri-1 | https://clubeanalitico.pages.dev/?c=tri-1#campeonato/resumo/2004 | 2004: Pódio 1º North East Stars / 2º W Connection / 3º San Juan Jabloteh; 5 edição(ões) abertas: pódio = pacote em 5/5, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| TRI1-003 | tri-1 | https://clubeanalitico.pages.dev/?c=tri-1#campeonato/resumo/1999 | 1999: Pódio 1º Defence Force / 2º Joe Public / 3º W Connection; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| TRI1-004 | tri-1 | https://clubeanalitico.pages.dev/?c=tri-1#campeonato/resumo/1908 | 1908: Pódio 1º Clydesdale / 2º Casuals / 3º Local Forces; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| TRI1-005 | tri-1 | https://clubeanalitico.pages.dev/?c=tri-1#campeonato/resumo/1976 | 1976: Pódio 1º Defence Force / 2º CCI Falcons; 4 edição(ões) abertas: pódio = pacote em 4/4, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote | ok |
| TRI1-008 | tri-1 | https://clubeanalitico.pages.dev/?c=tri-1#campeonato/resumo/1982 | 1982: Pódio 1º Defence Force / 2º Forest Reserve Estate Police; 2 edição(ões) abertas: pódio = pacote em 2/2, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1982 e 1983: Defence Force 1º, Forest Reserve Estate Police 2º, nota 'Campeão da National League (liga da federação; D-41)' | ok |
| SUR1-001 | sur-1 | https://clubeanalitico.pages.dev/?c=sur-1#campeonato/resumo/1966 | 1966: Pódio 1º Transvaal de Paramaribo; 1 edição(ões) abertas: pódio = pacote em 1/1, Classificação (20 primeiras linhas) com 0 diferença(s) do pacote. 1966: só Transvaal 1º (sem vice), nota de jogos incompletos; Robinhood 6º e os 7 clubes sem linha na lista de baixo (D-38) | ok |


Nota sobre o A2-009 (sem achado, falta prova): na Corrida da A2 de 2001 a faixa vermelha pinta o 15º e o 16º
(Comercial-RP e Sãocarlense) como rebaixamento. Isso vem da coluna `zona` do `classificacao_rodada.csv` do pacote; o
`classificacao_final.csv` de 2001 não tem rebaixado nenhum. A coleta (A2-007) diz que só marca rebaixado quando a fonte
escreve "Relegated"; vale conferir se a zona da rodada deve seguir a mesma regra.


## 3. Telas gerais (10 competições, computador 1400 px e celular 420 px)

Telas por competição (lista em `SCRATCH/RC5/T3/telas_gerais.txt`): História > Pódio; Resumo, Classificação, Jogos e
Artilharia de uma edição recente; Resumo, Classificação e Jogos de uma antiga; Por clube > Resumo e Artilharia (o clube que
abre por padrão). Texto de cada tela em `SCRATCH/RC5/T3/gerais_1400.jsonl` e `gerais_420.jsonl`, prints em
`SCRATCH/RC5/T3/prints_gerais/` (204). Checagens: `gerais_texto.py` (undefined, null, NaN, Infinity, [object, Grupo Grupo,
caractere de substituição, tela vazia, lixo) e `tela_largura.py` (página rolando de lado e elementos passando da borda no
celular: `largura_420.txt`). Olhei os prints de Pódio, Resumo, Classificação, Jogos e Por clube de todas as confederações.

| competição | edições abertas | resultado |
|---|---|---|
| col-1 (CONMEBOL) | 2025 Finalización, 1948 | ok; Pódio por clube com os escudos dos campeões |
| eng-1 (UEFA) | 2024/25, 1888/89 | ok; Everton (Por clube): trajetória com o buraco de 1951-1954 (2ª divisão), certo |
| mex-1 (CONCACAF) | 2025 Apertura, 1978/79 | ok; final 2025 Apertura Tigres 1-0 Toluca e Toluca 2-1 (pên. 9-8) |
| jpn-1 (AFC) | 2025, 1996 | ok |
| egy-1 (CAF) | 2024/25, 1989/90 | ok; Artilharia 2024/25 só com o artilheiro oficial (Emam Ashour 13): cobertura, não erro |
| nzl-1 (OFC) | 2024, 1996/97 | ok, com 2 notas: Mount Wellington e Wellington United (campeões) sem escudo, já no NZL1-005 (aberto); 2024 "Sem gols por jogador registrados" |
| bra-serie-a | 2025, 1987 | ok; 1987 com a nota do Pódio (Sport 1º, Guarani 2º, Flamengo 3º; 31 clubes) |
| bra-serie-b | 2025, 1971 (+ Jogos de 2000 e 2001) | **"GRUPO GRUPO A"** na aba Jogos, Primeira fase de 1971 e 2000 -> T3-N07; 2001: a Repescagem do rebaixamento aparece entre a Primeira fase e as Quartas (cosmético) |
| bra-rj-1 (estadual) | 2025, 1963 | ok; Artilharia 2025 "Sem gols por jogador registrados nesta edição" (cobertura) |
| bra-copa-do-brasil | 2025, 2008 | ok (Classificação de copa sem PTS, por fase) |

- 0 erro de JavaScript nas 204 telas; nenhum "undefined", "null", "NaN", "[object" ou caractere quebrado no texto.
- Celular (420): nenhuma página rola de lado (scrollWidth = 420 nas 102); nomes longos cortados com reticências nos Jogos
  (de propósito, RV-005); os gráficos de trajetória rolam dentro da caixa e abrem no fim (começam em ~1950 na tela).
- Escudos dos campeões: certos em todos os pódios que olhei (col-1, rj-1, Copa do Brasil, Série A, nzl-1), fora os sem escudo
  do NZL1-005.
- Visto de passagem fora das 10: no Pódio por clube do sdn-1, tur-1 e ita-1 os quadradinhos de edições do mesmo ano saem com
  o parêntese aberto ("1974 (1", "1940 (Ş", "1921 (F") -> T3-N06.

## 4. Achados novos (SCRATCH/RC5/novos_T3.csv)

| id | competição | o quê | gravidade | quem corrige |
|---|---|---|---|---|
| T3-N01 | 15 competições do Brasil | 114 linhas de clube com 2 jogos jogados no mesmo dia sem id aberto (662 jogos; maiores pr-1 1973 e 1987); banco = pacote; o site não mostra datas | baixa | coleta-brasil |
| T3-N02 | bra-rs-1 1979 | o 14 de Julho em dobro: "14 de Julho-PF" (11º, 38 J) e "14 de Julho" (12º, 37 J) com 34 jogos repetidos (ogol x RSSSF); no ar | média | coleta-brasil |
| T3-N03 | bra-pr-1 1961, 1963, 1964 | dois Guarani (Ponta Grossa e um do Norte) num cadastro: Guarani-PR com 46, 45 e 34 J; no ar | média | coleta-brasil |
| T3-N04 | bra-rs-1 1918 | D-27 pede "os três" campeões honoríficos; o site mostra só o Brasil de Pelotas (o banco tem os três) | média | banco-painel |
| T3-N05 | sdn-1 | o aviso da D-44 (contagem local x RSSSF) está no pacote e no banco (competicao.observacao) e não aparece no site | média | banco-painel |
| T3-N06 | ita-1, sdn-1, tur-1 | Pódio por clube: 18 quadradinhos com parêntese aberto ("1974 (1", "1940 (Ş") | baixa | banco-painel |
| T3-N07 | 28 competições, 438 edições | "GRUPO GRUPO A" no ar na aba Jogos: backspace (0x08) no lugar do `\b` da regex (gerar_dashboard_v2.py linha 2317 -> index.html linha 1293); TL-001, CB-014 e SLV1-008 não pegaram | média | banco-painel |

## 5. O que o agente 1 disse ter feito e não achei no site

- `docs/revisao/pedidos-painel.md`, linha 62: **"Grupo Grupo A": corrigido (TL-001, CB-014)**. No site continua (T3-N07).
  O código fonte parece certo; o arquivo gerado não.
- As varreduras dele: 144 e 197 linhas, iguais às minhas; "0 erros no testar_telas": também não vi erro de JavaScript em
  nenhuma das 916 telas que abri.

## 6. Arquivos

- `revisao/RC5/T3/`: `varredura_atual.txt`, `datas_repetidas_atual.txt` (saídas dos scripts de `revisao/tela/`, sem mudança);
  `classificar_datas.py/.txt` (jogos de cada linha e ids candidatos), `datas_pacote.py/.txt` (banco x pacote),
  `classificar_final.py` -> `classificacao_linhas.txt` (as 340 linhas com a classe); `tela.py` (abre telas do site),
  `altos_alvos.py/.json`, `altos_comparar.py/.txt`, `altos_dados.py/.txt`, `altos_rebaixados.py/.txt`, `altos_tabela.py/.md`;
  `gerais_texto.py`, `tela_largura.py` -> `largura_420.txt`; `tela_grupos.py`, `tela_grupos2.py` (Grupo Grupo); `gravar_novos.py`.
- `SCRATCH/RC5/T3/`: `altos_site.jsonl`, `gerais_1400.jsonl`, `gerais_420.jsonl`, `extras.jsonl`, `prints/`, `prints_gerais/`,
  `telas_altos.txt`, `telas_gerais.txt`, `site_index.html`.
- `SCRATCH/RC5/novos_T3.csv` (7 achados).
