### GUF1-D1 AS Javouhey (ASJ Mana, campeão de 1994/95 e 1997/98) e AOJ Mana (de 2005 em diante) são o mesmo clube?
- **Hoje:** dois cadastros. O "AS Jahouvey" (grafia da RSSSF) fica com o ASJ Mana de 1996/97 a 2000/01, os dois títulos
  e o "Mana" de 1990/91 e 1992/93 (presumido pela coleta). O "AOJ Mana" fica com o "Mana" de 2005 em diante (2008/09 a 2016/17
  na 1ª divisão). A regra da coleta corta em 2004.
- **Opções:**
  - A) um clube só, "AS Javouhey", com o AOJ Mana como nome de época (D-29 a, item 3: troca de nome ou de sociedade na mesma
    cidade = mesmo clube). O clube fica com os 2 títulos e todas as temporadas de Mana, menos o Mana SMA (1985/86) e o FC
    Charvein;
  - B) manter separados (regra do Pas Hamedan: sem prova de continuidade, separado), só trocando a grafia para "AS Javouhey".
- **Prova:**
  - a Wikipédia fr tem um artigo só, "Association omnisports Javouhey de Mana" (o AOJ), com o infobox do "AS Javouhey" e os
    dois títulos de 1994/95 e 1997/98: https://fr.wikipedia.org/wiki/AS_Javouhey ;
  - o ogol chama o AOJ Mana de 2011/12 de "AO Javouhey de Mana" (equipe 63594; `data/cache/ogol-guf-1/27605.json`);
  - a Wikipédia en liga o campeão de 1994/95 e 1997/98 a "AS Javouhey Mana":
    https://en.wikipedia.org/wiki/French_Guiana_R%C3%A9gional_1 ;
  - a RSSSF escreve "AS Jahouvey (Mana)" na lista e "ASJ Mana", "Mana" e "AOJ Mana" nas páginas:
    https://www.rsssf.org/tablesf/frguychamp.html , https://www.rsssf.org/tablesf/frguy98.html ,
    https://www.rsssf.org/tablesf/frguy2010.html .
- **Recomendação:** A. Uma fonte diz com todas as letras que é o mesmo clube (Wikipédia fr), o ogol usa o mesmo nome
  "Javouhey de Mana", e nenhuma fonte fala em clube novo. Também resolve a presunção do "Mana" de 1990/91 e 1992/93. Se
  preferir esperar uma 2ª fonte da continuidade (a Ligue de Football de la Guyane ou o France-Guyane), responda B: o nome
  passa a "AS Javouhey" do mesmo jeito.
- **Ids:** GUF1-003.

### GUF1-D2 2024/25 (e 2020/21): importar os jogos do ogol?
- **Hoje:** a 2024/25 tem só a tabela da RSSSF das 16 rodadas jogadas (as 10 últimas foram canceladas), sem jogos. A 2020/21
  (abandonada, sem título) tem só as tabelas dos dois grupos na parada.
- **Opções:**
  - A) importar os 112 jogos das rodadas 1 a 16 da 2024/25 do ogol (cache da coleta), com fonte "ogol"; a tabela da RSSSF
    continua a classificação; os jogos que a liga deu a um lado (W.O., pontos tirados) ficam com a observação da diferença;
  - B) A, e também os 60 jogos com placar da 2020/21;
  - C) como está, só as tabelas.
- **Prova:** `data/cache/ogol-guf-1/189053.json` (2024/25; ex.: https://www.ogol.com.br/jogo/2025-06-29-grand-santi-sc-kourou/10787112,
  rodada 26 "ANU") e `150135.json` (2020/21). A soma dos 112 jogos dá a tabela da RSSSF
  (https://www.rsssf.org/tablesf/frguy2025.html) em vitórias, empates e derrotas em 9 dos 14 clubes, e exata em 2; as
  diferenças maiores são dos clubes com pontos tirados (SC Kouroucien -13, USC Montsinery -4), que o ogol mostra com o placar de
  campo. Na 2020/21, 8 de 15 linhas exatas. Nas temporadas que os dois têm, o ogol deu 580 de 599 placares iguais ao pacote
  (`revisao/GUF1/comparar_ogol_10dias.txt`). Precedentes: D-78 (civ-1, Soccerway) e D-139 (atg-1 2011/12, ogol), em que a
  soma fechava melhor (7 de 10 clubes, diferença de 1 gol).
- **Recomendação:** A. O ogol é bom nesta liga e a 2024/25 é um título. A diferença com a tabela é maior que na D-139, mas
  tem causa conhecida (jogos dados pela liga), e a classificação não muda, porque fica a da RSSSF. A 2020/21 é edição sem título
  e com jogos de menos: não vale o trabalho agora.
- **Ids:** GUF1-002.
