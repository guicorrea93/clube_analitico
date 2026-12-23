# Revisão: Campeonato Potiguar (`bra-rn-1`)

1ª revisão, 23/12/2026 (roteiro RC6 dos estaduais). Pacote revisado: `a5c42a9f` (Coleta Brasil: CL4-022 parte 1; o
pacote veio de `cc5d4f44`). Ids `BRRN1-001` a `BRRN1-014` em `achados_BRRN1.csv`; decisões `BRRN1-D1` a `D3` em
`decisoes_BRRN1.md` (no SCRATCH da revisão, para o agente principal juntar).

**Resumo.** Campeões certos em 103 das 107 edições; os 4 anos que faltam (1920, 1921, 1926 e 1924) são títulos divididos
nas listas fora da coleta (o ABC tem 57 títulos nelas, 54 no pacote): decisão do Guilherme. Três vices altos: **2002
(Coríntians, não o ABC: a própria página traz a final)**, 1998 e 2000 (o ABC ganhou os dois turnos). O defeito que se
repete está no código comum: **a data do ogol passa por cima da da RSSSF** (58 jogos de 2006, quartas de 2007) e a junção
casa jogos até 40 dias distantes, o que pôs **jogos em dobro em 2001 e 2012**. Placares: 97,3% iguais ao Futebol Nacional
e 98,0% à Bola n@ Área.

## Onde está

- **Banco local** (`db/futebol.db`): sim, 107 edições e 5.725 jogos. Pacote = banco nos jogos (data, fase, clubes, placar e
  resultado especial: 0 diferenças), nos campeões, vices e co-campeões e na classificação (o banco tem, a mais, as 20
  linhas de pódio das 12 edições sem jogos, como o carregador faz) (`revisao/BRRN1/pacote_banco.txt`).
- **Site:** não. https://clubeanalitico.pages.dev/dados/bra-rn-1.js devolve a página inicial, e não há
  `painel/dados/bra-rn-1.js` local: a liga está fora da LIBERADAS até a 1ª revisão e os altos consertados (regra de 16/12).
  Por isso não há telas a ver; nenhum alto está no ar.
- **testar_carga:** OK (107 edições, 5.725 jogos, 0 clubes novos; avisos: 1 clube sem cidade, 4 confrontos com dois jogos
  no mesmo dia e placares diferentes). Banco de teste apagado.

## A. Edições e títulos

- **Campeões:** 107 edições contra três listas que a coleta não usou: Bola n@ Área (almanaque), campeoesdofutebol.com.br e
  Wikipédia en (`revisao/BRRN1/podio.py`, saída `podio.txt`). Batem em 103. Diferem: 1920 (pacote América; Bola e CdF
  ABC; en América e ABC), 1921 (pacote Centro Esportivo; as três "ABC e Centro"), 1926 (pacote América; as três "ABC e
  América") e 1924 (só a en dá Alecrim e América). A lista da RSSSF e o FN ficam com o pacote. `BRRN1-002` (alta,
  decisão `BRRN1-D1`). 1925 dividido (Alecrim/ABC): certo nas cinco fontes.
- **Vices:** 104 edições com vice. `BRRN1-001` (alta): **2002** — vice ABC por `VICES_MANUAIS`, mas a página da temporada
  traz a final Coríntians 4-4 1-1 América (ABC caiu na semifinal); a lista rncamp e o FN erram juntos. `BRRN1-003` (alta,
  decisão `BRRN1-D2`): 1998 (Baraúnas x América) e 2000 (América x São Gonçalo). `BRRN1-012` (não é erro): 1937, 1944,
  1945, 1956, 1972 e 1924, onde só Bola e CdF divergem e a tabela da página fica com o pacote.
- **Edições:** 1919-2026 sem 1918, 1942 e 2027, como as três listas. As 12 edições só com pódio (1921-1926, 1935-1938, 1940,
  1946): o FN também não tem jogos delas (0 a 2 jogos soltos em 1937, 1938 e 1940), então não há buraco pela D-60.

## B. Classificação

- Varredura do pacote (`revisao/BRRN1/varredura_pacote.py`, copiada da LCA1; saída `varredura.txt`): nenhuma fase em inglês,
  clube contra ele mesmo ou posição repetida; campeão sempre 1º e vice 2º.
- Ordem D-02 (`d02.py`): 88 edições com fases; 12 fogem da "fase alcançada" simples, todas de turnos com final própria
  (1966, 1970, 1979, 1983-1995, 2024), onde a fase alcançada não é linear: sem achado.
- `BRRN1-007` (média): 1993 com as finais dos três turnos na fase "Final" e a final do campeonato em "3º Turno - Final";
  1999 com as nove partidas ABC x América (finais dos turnos e final) juntas em "Final" e sem data.
- Pontos por vitória: 2 até 1994, 3 desde 1995 (certo). Sem punições no pacote.

## C. Jogos

- **Amostra:** Futebol Nacional, 55 edições de 1919 a 2022 (`fn_jogos.py`, `cmp_fontes.py`): 1.992 jogos, 1.981 casados,
  **placar 1.939 (97,3%)**, data 1.847 (92,7%). Por década (jogos do FN): 1910s 6, 1920s 13, 1930s 28, 1940s 44, 1950s 96,
  1960s 119, 1970s 213, 1980s 84, 1990s 355, 2000s 355, 2010s 615, 2020s 64 (as décadas de 1910 a 1940 têm menos de 20
  porque o FN só tem isso). Bola n@ Área, 2002-2015 e 2021-2023 (`bola_jogos.py`): 1.264 jogos, **placar 1.239 (98,0%)**
  (as datas da Bola não servem: o leitor pega datas soltas da página). Diferença de placar no mesmo dia: 5 no FN e 10 na
  Bola (`dif_reais_fn.txt`, `dif_reais_bola.txt`).
- `BRRN1-004` (média): **datas do ogol por cima das da RSSSF**: 2006 (58 jogos, rodadas deslocadas; 20 casos de clube com
  2 jogos no mesmo dia), 2007 (ida das quartas em 20/03, antes do fim da 1ª fase; RSSSF, FN e Bola: 28/03), 2001, 2011,
  2012, 2013.
- `BRRN1-005` (média): **jogos em dobro**: 2012 (a semifinal ABC 1-2 América de 15/04 aparece de novo em 29/04 como
  América 1-2 ABC) e 2001 (ABC 1-2 Coríntians, ida da final do 1º turno, duas vezes).
- `BRRN1-006` (média): 2001 com 6 jogos datados em 2002 (calendário do ogol).
- `BRRN1-008` (baixa): 1997, jogo adiado de 1/07 com a data de 29/06.
- `BRRN1-014` (média): **W.O. com o vencedor trocado** em 1943, 1951 e 1981. Nas páginas, "X 1-WO Y" e "X WO-1 Y" marcam
  com "WO" quem entregou os pontos (a nota diz "did not show up"), e o leitor comum (`coleta/comum/rsssf.py`) lê como
  "WO-0" (o "WO" vence); o Mineiro corrige isso à parte. Muda pontos na tabela (1981: Ferroviário e Riachuelo trocam 7º e
  8º). Ver o parecer.
- `BRRN1-009` (média): 8 placares contra duas fontes (2004, 2005, 2008, 2010, 2012, 2014; 1999 e 2005 contra o FN).
- Anos com base no ogol (2015, 2016, 2018-2023, 2025): FN 2016, 2019 e 2022 e Bola 2015, 2021-2023 batem no placar (só
  2021 ASSU x Palmeira difere da Bola); as datas diferem em 1 dia em 2015, 2016 e 2022 (FN um dia antes): sem achado.
- `ogol_pares.py`: 8 jogos ligados a um jogo do ogol de outro placar (2001, 2004, 2005, 2006, 2008, 2012, 2013, 2014); os
  que mudaram a data estão no `BRRN1-004`/`005`.
- 1962: o FN põe o 2º turno em janeiro de 1962; o pacote, em janeiro de 1963 (a página não traz o ano; o 1º turno começou
  em julho de 1962 e a final é de março de 1963): o pacote está certo.

## D. Artilheiros

85 edições, todas da lista da RSSSF (`rntops.htm`). O resumo do FN confirma o nome em 78 (`artilheiros.py`). Diferentes
(`BRRN1-010`, baixa, D-75): 1943, 1952, 1955, 1978, 1995 e 2013.

## E. Clubes e escudos

- 51 clubes, nomes únicos no banco e nos outros pacotes (`clubes_cruzados.py`). ABC, América-RN, Alecrim, ASSU, Baraúnas,
  Coríntians-RN, Globo FC, Laguna, Pauferrense, Potiguar, Potyguar Seridoense, Santa Cruz de Natal, Santa Cruz-RN e São
  Gonçalo-RN têm o mesmo cadastro das Séries A-D e da Copa do Brasil.
- Os três Potiguar (Mossoró, Parnamirim, Potyguar Seridoense) aparecem juntos em 2004-2008 com os jogos certos (o FN e a
  Bola separam do mesmo jeito). Centro Esportivo Natalense = Atlético Potiguar: a lista da RSSSF diz "formerly Centro
  Esportivo Natalense". CAP de 2000-2004 = Atlético Piranhas (ogol 83517): o FN escreve "CAP" nos mesmos jogos; sem 3ª
  fonte sobre a identidade, fica como está.
- Santa Cruz de Natal antigo e Força e Luz de 1932-1941 à parte: as fontes apoiam (RSSSF e Wikipédia pt), mas falta o
  registro da decisão (`BRRN1-011`, `BRRN1-D3`).
- Cidades: só Baixa Verde sem cidade (Baependi, Monte Castelo e Racing ganharam Natal pela frase "all from Natal" das
  páginas, CL4-022).
- `BRRN1-013` (baixa): `clubes_rn1.MANUAL_DB`/`MANUAL_NOVO` trazem casos de outros estados copiados do Baiano.
- Escudos: a liga não está no site; não conferidos.

## F. Painel (site)

Não está no site nem em `painel/dados/` (ver "Onde está"): nada a ver nas telas.

## Recado da coleta (item 7)

- Tabelas que não batem (131): as de 1981, 1987, 1988 e 1994 vêm de fases de turno; nas que a revisão olhou (1993, 1999,
  2001, 2006, 2012) a causa é o `BRRN1-004`/`005`/`007`.
- 45 casos de clube com 2 jogos no mesmo dia: 20 são de 2006 (`BRRN1-004`), 4 de 1999 (sem data, `BRRN1-007`), 2 de 2001 e 2
  de 2012 (`BRRN1-005`), 2 de 1997 (`BRRN1-008`); 1995 (4 clubes em 02/07) e 2018 (América e Santa Cruz de Natal em 18/03)
  ficam por conferir.
- Anos de base ogol: ver C.
- Jogos sem data (1999 13, 2000 6): o FN tem as datas de 1999 (`BRRN1-007`).

## Perguntas ao Guilherme

- **BRRN1-D1:** 1920, 1921 e 1926: um campeão (RSSSF e FN) ou título dividido com o ABC (Bola, CdF, Wikipédias; ABC 57)?
  Recomendo dividido.
- **BRRN1-D2:** vices de 1998 (Baraúnas ou América) e 2000 (América ou São Gonçalo). Recomendo América e São Gonçalo (D-56c).
- **BRRN1-D3:** Santa Cruz de Natal antigo e Força e Luz de 1932-1941 como clubes à parte (como está)? Recomendo sim.

## Parecer (o que consertar no código comum antes de seguir)

1. `coleta/comum/rsssf.py` (W.O.): "X 1-WO Y"/"X WO-1 Y" é o contrário de "WO-0"; hoje o vencedor sai trocado (RN 3, PB
   11). O Mineiro já resolveu isso à parte (`coleta/bra-mg-1/rsssf_mg1.py`, correção "1-WO"/"WO-1", e o "placar
   desconhecido" em `importar.py`), mas o Potiguar e o Paraibano foram copiados do Baiano e não herdaram: levar as duas
   regras para o código comum (e conferir a linha "WO-1" do bra-al-1 e a do bra-rs-1).
2. `juntar_ogol` (copiado do Baiano em todos os estaduais): a data do ogol vence a da RSSSF sem 3ª fonte (RN 2006 e 2007,
   PB 2007) e o casamento aceita jogo do ogol até 40 dias distante e com outro placar (jogos em dobro de 2001 e 2012, ano
   2002 em jogos de 2001, ligação com um jogo de 2022 no PB).
3. Vices por "duas de três listas": a lista da RSSSF e o FN erram juntos (2002); a página da temporada deve vencer as
   listas quando traz a final.

## Fontes

- RSSSF Brasil: https://rsssfbrasil.com/tablesr/rn2002.htm, rn1998.htm, rn2000.htm, rn2001.htm, rn2006.htm, rn2007.htm,
  rn1993.htm, rn1999.htm, rn1997.htm, rncamp.htm (as páginas baixadas pela coleta, lidas para entender os achados).
- Futebol Nacional, resumo do RN: https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=EA8DAE0F03C1094FA53C24B7DB607E7DEFD9745C14A9A5B85FB178D6A83BDC12&state=RN&country=BR
  (e as edições, em `revisao/BRRN1/fn_jogos.json`).
- Bola n@ Área: https://www.bolanaarea.com/estaduais_rn.htm (edições `estaduais_rn_<ano>.htm`; almanaque `estaduais_rn_ranking.htm`).
- campeoesdofutebol: https://www.campeoesdofutebol.com.br/rio_grande_do_norte.html e rgnorte_artilheiros.html.
- Wikipédia: https://en.wikipedia.org/wiki/Campeonato_Potiguar ; https://pt.wikipedia.org/wiki/Santa_Cruz_Futebol_Clube_(Natal) ;
  https://pt.wikipedia.org/wiki/Centro_Esportivo_For%C3%A7a_e_Luz .
- Scripts: `revisao/BRRN1/` (servem às duas revisões, com o slug no argumento): `baixar.py`, `fn_resumo.py`, `fn_jogos.py`,
  `bola_jogos.py`, `bola_ranking.py`, `cdf_ranking.py`, `podio.py`, `cmp_fontes.py`, `dif_reais.py`, `ogol_pares.py`,
  `varredura_pacote.py`, `d02.py`, `artilheiros.py`, `clubes_cruzados.py`, `pacote_banco.py`, `sem_placar_pagina.py`,
  `wo_invertido.py`;
  cache em `data/cache/revisao/BRRN1/`.
