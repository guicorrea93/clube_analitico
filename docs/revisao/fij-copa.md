# Revisão: FACT, a copa de Fiji (`fij-copa`)

Data: 23/12/2026 (1ª revisão, RC6). Revisor: grupo FIJC. Pacote do commit 8212d77b ("Coleta Oceania: FACT, a copa de Fiji
(fij-copa)"). Achados `FIJC`: 2 baixos abertos e 2 `nao-e-erro`. Há 1 pergunta ao Guilherme (FIJC-D1).

**Resumo.** Os títulos estão certos. Os 35 campeões e as 35 finais batem com a Wikipédia de e a fr, que a coleta não usou: a de
cobre até 2024 e a fr até 2026. As semifinais e a final de 2026 batem com a imprensa de Fiji. O título dividido de 1997 está gravado
como manda a D-07: Ba e Labasa co-campeões, sem vice. Mas há uma escolha a fazer, porque a Oceania tratou outros três títulos
divididos como "sem campeão" (FIJC-D1).

Os defeitos são pequenos:
- **W.O. que não houve.** 3 vitórias sem placar ("bt"/"lt") estão gravadas como W.O. (FIJC-001);
- **datas.** De 2000 a 2012, as semifinais e a final têm a mesma data. É o que a RSSSF diz, mas ainda falta uma 2ª fonte (FIJC-002).

**A competição não está no site.** O banco local tem a copa igual ao pacote.

## Pacote, banco e site
- O pacote bate com a ficha: 35 edições, 518 jogos (480 com data), 1.174 gols, 14 clubes e 268 linhas de classificação.
- Pacote x banco (`revisao/FIJC/pacote_banco.py fij-copa`): edições, campeões, vices, co-campeão e os 518 jogos são iguais.
- Site: `dados/fij-copa.js` devolve a página inicial. Nada está no ar.
- Varredura de copa (`revisao/FIJC/varredura_copa.py fij-copa fij-1`; SCRATCH/RC6/FIJC/varredura.txt):
  - todo vencedor de semifinal joga a final;
  - a classificação segue a D-02, com o vencedor do 3º lugar em 3º em 2013, 2014, 2015 e 2019;
  - a soma dos jogos fecha com a classificação em todas as edições com jogos;
  - "clube com 2 jogos no mesmo dia" aparece 125 vezes. Isso é do formato, um torneio de 3 ou 4 dias com grupos de 5. As semifinais
    e a final no mesmo dia estão no FIJC-002;
  - 1992 tem 6 clubes na classificação sem jogos: os grupos estão só nas tabelas, como diz o recado.
- Datas x cabeçalhos da RSSSF (`revisao/TAHC/datas_cabecalho.py fij-copa`): 474 jogos iguais. As 3 diferenças são de 2007 e estão
  explicadas: a RSSSF põe "Apr 6", mas o torneio foi em maio. Os cabeçalhos com intervalo ("[May 24-28]" em 2001, "[Apr 16-20]"
  em 1992) deixaram o jogo sem data, e é o certo. O "[May 27?]" de 2002 já tem a observação "data aproximada".

## A. Edições e títulos
- Finais x Wikipédia de (1991-2024) e fr (1991-2026) (`revisao/FIJC/comparar_wiki.py`; SCRATCH/RC6/FIJC/comparar_wiki.txt):
  - **campeões:** 35 de 35 iguais;
  - **vices:** 34 de 35 iguais. A exceção é 2004: a fr dá Navua, e a de e a RSSSF dão Suva. O Suva venceu o Rewa na semifinal e o
    Navua nem chegou lá (**FIJC-004**, `nao-e-erro`);
  - **placares:** iguais, com prorrogação e pênaltis (2001, 2002, 2003, 2009, 2014, 2016, 2018, 2023, 2025 e 2026). A única
    diferença é 1999: a de dá 2:0, e a fr e a RSSSF dão 2-1. Vale o 2-1 da final abandonada.
- **1997 (D-07).** A final Ba FC 0-0 Labasa teve "título e prêmio divididos".
  - No pacote, a edição tem o Ba FC como campeão e o Labasa como `co_campeao`, sem vice. Na classificação, os dois são "campeao",
    em 1º e 2º, e ninguém é vice: não se repete o erro do RC5-005/006;
  - a de ("geteilter Titel") e a fr ("titre partagé") confirmam, além das 4 fontes da coleta (**FIJC-003**, `nao-e-erro`);
  - o escopo aprovado dizia "sem campeão". A confirmação que a coleta pediu não está registrada, e a Oceania usa os dois critérios.
    Por isso a escolha vai na **FIJC-D1**.
- **2026.** A Fiji Times, o Fiji Sun e a FBC dão Ba 1-0 Labasa e Navua 2-1 Lautoka nas semifinais, as duas na prorrogação, e a final
  Ba 0-0 Navua, 3-1 nos pênaltis, em 28/06 no Subrail Park. O pacote está igual, com "depois da prorrogação" nos 3 jogos.
- **2010.** A final Ba 1-0 Navua no Churchill Park bate com o Fiji Sun.

## C. Jogos e datas
- **FIJC-001:** 3 jogos "bt"/"lt" gravados como "wo": 1991, semifinal Ba x Nasinu; 2011, grupos Navua x Labasa; 2011, semifinal
  Labasa x Lautoka. É o defeito CIV1-014 / LCA1-007.
- **FIJC-002:** de 2000 a 2012, as semifinais e a final caem no mesmo dia, como na RSSSF. A imprensa não deu as datas. Fica a
  sugestão de conferir antes de mexer.
- 1999: a semifinal Labasa x "Nadi?" está com a dúvida na observação, como a fonte. Não achei 2ª fonte para as semifinais antigas.

## E. Clubes
- Os 14 distritos estão na `fij-1` com o mesmo nome, região e cidade. Não há clube só da copa.

## O que não deu para conferir
- Grupos e semifinais de 1991 a 2025 numa fonte independente: só testei os de 2026. As notícias da FBC, do Fiji Times e do
  Fijivillage têm os resultados ano a ano, uma página por jogo.
- Autores dos gols.

## Perguntas ao Guilherme
- **FIJC-D1:** na FACT de 1997, Ba e Labasa ficam co-campeões (como está, D-07) ou a edição fica sem campeão (como o escopo de
  16/12 e a Chatham Cup 1952)? Recomendo co-campeões, e levar o mesmo critério às outras copas e ligas da Oceania. Detalhe em
  SCRATCH/RC6/decisoes_FIJC.md.

Fontes: https://de.wikipedia.org/wiki/Fidschianischer_Fu%C3%9Fballpokal ;
https://fr.wikipedia.org/wiki/Coupe_des_Fidji_de_football ; https://www.rsssf.org/tablesf/fiji97.html ;
https://www.rsssf.org/tablesf/fiji04.html ; https://www.fijitimes.com.fj/ba-end-16-year-wait-win-fiji-fact-title/ ;
https://fijisun.com.fj/sports/football/ba-chase-first-fiji-fact-title-since-2010.
