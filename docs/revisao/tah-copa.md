# Revisão: Coupe de Polynésie, a copa do Taiti (`tah-copa`)

Data: 23/12/2026 (1ª revisão, RC6). Revisor: grupo TAHC. Pacote do commit e4c545a8 ("Coleta Oceania: Coupe de Polynésie, a copa
do Taiti (tah-copa)"). Achados `TAHC`: 4 médios e 4 baixos abertos, mais 2 `nao-e-erro`.

**Resumo.** Os títulos estão certos:
- os 79 campeões da lista da Wikipédia en (1938-2024) batem com o pacote, e 59 das 60 finais da Wikipédia es (finalista e placar)
  também. Nenhuma das duas foi usada pela coleta. A exceção é o vice de 2022, em que a es erra: o chaveamento e a FTF a
  desmentem. 2025 bate com a es, e 2026 ainda não tem 2ª fonte;
- 53 jogos com data da tabela de hat-tricks da en (2015-2025) batem com o pacote. Onde a en diverge, a FTF fica com o pacote, salvo
  uma data de 2020.

Há quatro defeitos médios:
- **datas herdadas.** Em 2005, quatro jogos de volta pegaram a data da ida, porque o leitor não aceita "[Apr 9-11]" (TAHC-001);
- **perdedor que segue.** Em 2000, o Pirae perde nas oitavas e é campeão, sem nota (TAHC-002);
- **clube duplicado.** O "ASPT" de 1969-1970 é o AS PTT (TAHC-003);
- **W.O. que não houve.** 47 vitórias sem placar estão como W.O., entre elas 6 finais (TAHC-004).

**A competição não está no site.** O banco local tem a copa igual ao pacote.

## Pacote, banco e site
- O pacote bate com a ficha: 82 edições, 612 jogos (506 com data), 2.522 gols, 71 clubes e 554 linhas de classificação. 2019/20 está
  sem campeão, sem vice e sem classificação (D-31).
- Pacote x banco (`revisao/FIJC/pacote_banco.py tah-copa`): edições, campeões, vices e os 612 jogos são iguais.
- Site: `dados/tah-copa.js` devolve a página inicial. Nada está no ar.
- Varredura de copa (`revisao/FIJC/varredura_copa.py tah-copa tah-1`; SCRATCH/RC6/TAHC/varredura.txt):
  - "vencedor não joga a fase seguinte" em 1969/70, 2002, 2007, 2009/10 e 2011/12: são isenções da fase seguinte ou jogos que faltam
    na fonte, e não é erro;
  - "perdedor joga a fase seguinte": em 2001 está explicado na observação; em 2014, os dois finalistas da fase preliminar foram às
    quartas, como diz a observação; em 2000 não há explicação (TAHC-002);
  - "jogo repetido" e "2 jogos no mesmo dia" em 2005 são as datas herdadas (TAHC-001).
- Datas x cabeçalhos da RSSSF (`revisao/TAHC/datas_cabecalho.py tah-copa`): 502 iguais. Os cabeçalhos com "?", vírgula ou intervalo
  deixaram o jogo sem data, e é o certo, salvo os 4 de 2005. Em 2009/10 as oitavas ficaram sem data de propósito (está na
  observação), e em 2015 a fonte diz "[Feb 120", que não dá para ler.

## A. Edições e títulos
- Campeões x Wikipédia en "Tahiti Cup" (lista de 1938 a 2024) e finais x Wikipédia es "Copa de Tahití" (finalista e placar até 2025)
  (`revisao/TAHC/comparar_wiki.py`; SCRATCH/RC6/TAHC/comparar_wiki.txt):
  - **campeões:** 79 de 79 iguais; 2025 bate com a es; 2026 (Tefana) ainda não está em nenhuma das duas;
  - **finalistas e placares:** 59 de 60 iguais, com as finais em dois jogos de 2007 e 2007/08 e os pênaltis de 2001, 2003, 2011, 2017 e
    2018. A exceção é 2022: a es dá Pirae como vice, mas o Vénus eliminou o Pirae nas quartas, e a FTF dá "Dragon 0-2 Vénus"
    (**TAHC-009**, `nao-e-erro`).
- Os pontos do item 7 do recado:
  - **2001:** a es também dá 2-2 e 6-5 nos pênaltis, como o pacote. A fr, com 2-1, fica sozinha;
  - **2004:** a en e a es dão Dragon, e a es 1-0 Manu-Ura, como o pacote. A ja lista as duas copas paralelas de 2004 a 2006;
  - **2019/20:** sem campeão, como a FTF (comunicado de 27/05/2020, citado na en).
- **TAHC-002:** em 2000, "Central Sport (Div 1) 2-1 AS Pirae" nas oitavas, e o Pirae campeão.

## B. Classificação
- As edições com jogos seguem a D-02 e fecham com os jogos.
- **TAHC-008:** 52 edições não têm nenhuma linha: 33 só com a final e 19 só com o campeão. A regra da própria coleta (D-31) é de uma
  linha quando só há o campeão, e a fij-copa dá 2 linhas quando há a final.

## C. Jogos e datas
- Wikipédia en, tabela "Multiple hat-tricks" (`revisao/TAHC/hattricks_x_pacote.py`; SCRATCH/RC6/TAHC/hattricks_x_pacote.txt): de
  53 jogos com data, de 2015 a 2025, 48 batem em data e placar.
  - Em 4, a FTF dá o que está no pacote e a en erra (**TAHC-010**, `nao-e-erro`): 04/02/2017, Punaruu 1-7 Tefana, Samine 2-3
    Tefana e Faehiri 1-11 Tefana.
  - Em 1, a en e a FTF dão 19/02/2020, e o pacote, a RSSSF (20/02). É um dos 6 jogos do **TAHC-005**.
- **TAHC-001:** 2005, as voltas das quartas (9 a 11/04) e das semifinais (6 a 8/05) estão com as datas 25/02 e 24/04.
- **TAHC-004:** 47 "bt"/"lt" gravados como W.O. Entre eles estão as finais de 1977, 1979, 1986, 1990, 1992 e 1996, que a es dá
  como "venció a".
- **TAHC-006:** a fase de 8 jogos antes das quartas se chama "2ª fase" (ou "1ª fase" em 2018/19) em 7 edições, e "Oitavas de final"
  em outras (2004, 2009, 2022, 2025 e 2026, entre elas). A FTF diz "1/8 FINALE".
- **TAHC-007:** 2005, semifinal Tiare Tahiti 2-3 Pirae, com autores "?, ?; ?, Walea Kalama (2)".

## E. Clubes
- Os 33 clubes da tah-1 têm o mesmo nome e cidade. Os 38 só da copa não colidem com clube da tah-1 nem da tah-2. A exceção é o "AS
  Tefana B", que tem o mesmo nome na tah-2.
- **TAHC-003:** "ASPT" (1969/70, 1970). A RSSSF diz "A.S.P.T. aka A.S. Postes", e a coleta já junta "AS Postes" ao AS PTT.
- As decisões de clube da coleta (Paea = Manu-Ura; Papeari separado do Juventus; Saint-Étienne de Ua Pou; Entente Tefana/CSA à parte)
  não têm fonte nova. Não reabri.

## O que não deu para conferir
- Os jogos de 1969/70, 1970 e 1999-2014 numa fonte independente: a FTF só tem desde 2016/17.
- Finais sem placar antes de 1999 numa 2ª fonte com placar: a es dá só "venció a".

## Perguntas ao Guilherme
- Nenhuma.

Fontes: https://en.wikipedia.org/wiki/Tahiti_Cup ; https://es.wikipedia.org/wiki/Copa_de_Tahit%C3%AD ;
https://ja.wikipedia.org/wiki/タヒチカップ ; https://www.rsssf.org/tablest/tahiti00.html ;
https://www.rsssf.org/tablest/tahiti05.html ; https://www.rsssf.org/tablest/tahiti69.html ; calendários da FTF em
`data/coleta/tah-copa/ftf/`.
