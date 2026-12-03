# Revisão — Campeonato Fijiano (fij-1)

Data: 03/12/2026 (4ª rodada, grupo OCE). Nada foi corrigido.

**Resumo:** pacote, banco, painel e site batem (50 edições, 2.177 jogos). Os 50 campeões conferem com a Wikipédia fr. Achados:
2 médios (FIJ1-001 jogos repetidos em 2004; FIJ1-002 datas "[... ?]" não lidas pelo leitor comum — vale para 7 ligas).

## O campeonato
Liga das associações de distrito (Ba, Lautoka, Nadi, Rewa...): os "clubes" são as seleções dos distritos, como decidido em 24/11.
Nomes = o distrito ("Nadi"), salvo "Ba FC": ok. Seleções de base (Fiji Olympians, U-20, Youth Teams) como clubes: ok.
País FIJ, OFC, bandeira ok.

## A. Edições e títulos
50/50 campeões iguais à Wikipédia fr ("Palmarès par club", inclusive 2003 e 2010 = Ba FC, decididos).

## B. Classificação
Pontos = conta (2-1-0 até 1986, 3-1-0 depois) nas 338 linhas. 2003: Ba FC campeão fora do 1º (decidido).

## C. Jogos
- Placar x ogol (2009-2026): 1.083 de 1.102 iguais; 15 casos são o mesmo jogo com o mando invertido no ogol; o resto, vitórias dadas
  (awd) e 2024/2026 com placares diferentes sem 3ª fonte (revisao/OCE/ogol_fij-1.csv).
- **FIJ1-001:** 2004, Tavua 0-1 Lautoka e Nadroga 0-2 Nadi (19/09) entram duas vezes (rodadas 10 e 20).
- **FIJ1-002:** as linhas de data com "?" ("[Aug 26?]") são ignoradas pelo `rsssf_oce._linha_de_data()`; o jogo fica sem data ou com
  a anterior. 35 linhas nas ligas da OFC (Fiji 7). O mesmo código está nos leitores dos outros agentes.
- Varredura: 59 casos de clube com 2 jogos na mesma data (1999-2006): a RSSSF dá rodadas com intervalo ("[Mar 9-11]") e o leitor usa o
  1º dia; não é erro do pacote (fonte), mas a data é aproximada.

## E. Clubes e escudos
17 times, sem colisão de nome com outro país. Escudos 14/17 (faltam as seleções).

## O que não deu para conferir
Placares 1998-2008 (só RSSSF); 1977-1997 só campeão/tabela.

Fontes: https://fr.wikipedia.org/wiki/Championnat_des_Fidji_de_football ; https://www.rsssf.org/tablesf/fiji04.html ;
https://www.rsssf.org/tablesf/fiji05.html ; data/coleta/fij-1/ogol/.
