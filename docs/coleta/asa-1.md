# Coleta: Campeonato Samoano-Americano (`asa-1`)

Gerado por `python coleta/asa-1/importar.py`. Pacote em `data/coleta/asa-1/pacote/`.

## Resumo

- 30 edições (1976 a 2025), 21 com jogos; 1068 jogos, 6336 gols, 9 com autor.
- Escopo aprovado pelo Guilherme em 15/12/2026, depois de pesquisa a fundo (docstrings de `coleta/asa-1/edicoes.py` e `coleta/asa-1/clubes_asa.py`):
  - a liga da FFAS (ASFA Soccer League, FFAS Senior League, FFAS National League), de 1976 a 2025, uma edição por título da lista da RSSSF; fora os anos sem campeão conhecido (1977-80, 1984-91, 1993-96, 1998, 2004, 2006), 2020 (não houve) e 2026 (sem resultado);
  - de 2012 a 2015 só a Divisão 1; fora a President's Cup, o torneio de 7 contra 7 de 2006, a liga dissidente de 2002 e as ligas escolares e de base;
  - 2000 (título dividido entre PanSa e Wild Wild West): sem campeão, como a D-31; 1976 (Tafuna Jets) e 2003 (Manumea) ficam, com a observação da dúvida;
  - times B são clubes separados; o Konica de 2007 é "Konica (Samoa Americana)" (há um Konica em Samoa).
- Pontuação: 3 por vitória em todas as edições com tabela.

## Fontes

- **RSSSF** (`data/coleta/asa-1/rsssf/`, `baixar_rsssf.py`): lista de campeões e páginas por temporada.
- **Wikipédia em inglês** (`data/coleta/asa-1/wikipedia/`, `baixar_wikipedia.py`): segunda fonte do campeão.
- **ogol** (`data/coleta/asa-1/ogol/`, cache em `data/cache/ogol-asa-1/`, `baixar_ogol.py`): a grafia dos times para os escudos (2009, 2013, 2014, 2018, 2021-2023).

## Correções e decisões

- `amsamoa2023 / 121`: data da plataforma de resultados da federação (Comet); a RSSSF dá "Oct 9?".
- `amsamoa2023 / 122`: data da plataforma de resultados da federação (Comet); a RSSSF dá "Oct 9?".
- `amsamoa2021 / 151`: data da RSSSF; a plataforma de resultados da federação (Comet) dá 06/12/2021.
- `amsamoa2021 / 170`: data da RSSSF; a plataforma de resultados da federação (Comet) dá 16/10/2021.
- `amsamoa2023 / 54`: data da RSSSF; a plataforma de resultados da federação (Comet) dá 19/08/2023.
- `amsamoa2023 / 55`: data da RSSSF; a plataforma de resultados da federação (Comet) dá 19/08/2023.
- `amsamoa2024 / 81`: data da RSSSF; a plataforma de resultados da federação (Comet) dá 31/08/2024.
- `amsamoa00 / 24`: a data está no fim da linha ("[Mar 25]"), onde o leitor não pega.
- `amsamoa08 / 82`: a nota continua na linha de baixo, ao lado do jogo seguinte.
- `amsamoa08 / 83`: o fim da nota do jogo de cima ("loss against both]") está nesta linha.
- `amsamoa08 / 129`: abandonado aos 85' com 2-3 (o Peace Brothers ficou com 6 jogadores) e dado 3-0 ao FC SKBC; a nota continua na linha de baixo.
- `amsamoa08 / 130`: o fim da nota do jogo de cima ("Peace Brothers had 6 players left]") está nesta linha.
- `amsamoa2010 / 144`: "3-0 [awarded 3-0, forfeit Tafuna]": W.O. do Tafuna Jets B, não placar de campo.
- `amsamoa2019 / 46`: a nota continua na linha de baixo (o resto é do troféu de desafio).
- `amsamoa2012 / 120`: W.O. dos dois ("double forfeit"): derrota para os dois, como a tabela conta ("2 more losses than wins due to double forfeit round 14").
- `amsamoa2017 / 57`: descartado.
- `amsamoa2024 / 149`: "awarded 0-0 loss to both; both dns": derrota para os dois, como a tabela conta ("four more losses than wins as two matches were awarded a 0-0 loss against both").
- `amsamoa2024 / 225`: "apparently awarded 0-0 loss to both": derrota para os dois, como a tabela conta ("four more losses than wins as two matches were awarded a 0-0 loss against both").
- 2002: vice Utulei Youth: RSSSF (amsamoa02): "runners-up: Utulei, 8 points behind".
- 2016: ordem final Green Bay, Ilaoa & To'omata, Black Roses, Royal Puma, PanSa: posição final do grupo inferior pela RSSSF ("Final Standings", sem os números: o grupo não terminou).
- 2013, Black Roses: rebaixado: perdeu o playoff de rebaixamento para o Vaiala Tongan, 3-1 (RSSSF: "Vaiala Tongan promoted, Black Roses relegated").
- tabela `amsamoa2016`, linha 186, fora da conferência: tabela do grupo inferior depois da 3ª rodada (falta o Green Bay 3-2 Ilaoa & To'omata, da 5ª).

## Divergências que ficam

- Nenhuma: todas as tabelas conferidas fecham com os jogos (as edições com parte dos jogos ficam sem conferência).

## Segunda fonte dos jogos (ogol)

Os jogos da RSSSF comparados com os do ogol (mesmo par de clubes, a data mais próxima); valem sempre os da RSSSF.

- **2009:** 35 jogos iguais (o ogol tem também as 2 rodadas canceladas, sem placar).
- **2013:** 28 placares iguais, mas em 12 o ogol inverte o mando, e as datas vêm de 1 a 6 dias diferentes (quase sempre a sexta-feira antes); ficam o mando e a data da RSSSF.
- **2014:** 15 iguais; em 5 o ogol tem outro placar (3-0, 1-0, 0-4, 0-3 e 0-1, como de W.O.); ficam os da RSSSF, que fecham com a tabela da própria página.
- **2018:** 62 iguais; em 8 o ogol tem 1-0 ou 0-0 (placar de preenchimento); ficam os da RSSSF, que fecham com a tabela.
- **2021:** 90 jogos iguais.
- **2022:** 110 jogos iguais.
- **2023:** 75 jogos iguais (o ogol põe as datas em 2022).

## Segunda fonte das tabelas sem jogos

- **2011:** as tabelas dos dois grupos são iguais às do artigo "2011 FFAS Senior League" da Wikipédia em inglês (que cita a RSSSF).
- **2025:** a tabela do Sofascore (torneio 21134, "FFAS Senior League" 2025) é igual em posição, jogos, saldo e pontos nas 11 linhas; ele não dá vitórias, empates, derrotas nem os gols pró e contra.

## Edição a edição

| Temporada | Formato | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Observação |
|---|---|---|---|---|---|---|---|---|
| 1976 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Tafuna Jets |  | a RSSSF dá o Tafuna Jets como fundado em 1987 (e, em 2006, fala no "clube de vinte anos"); fica o campeão da lista da RSSSF e da Wikipédia |
| 1981 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Pago Eagles |  | só o campeão na RSSSF |
| 1982 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Pago Eagles |  | só o campeão na RSSSF |
| 1983 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Nuu'uli |  | só o campeão na RSSSF |
| 1992 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Nuu'uli |  | só o campeão na RSSSF |
| 1996/97 | jogos incompletos: pontos corridos | 2 | 2 | 4 | 0 | Pago Eagles |  | a liga de 1996/97 ("PYSO League"), a 1997 da lista de campeões; a RSSSF só tem 2 jogos (dezembro de 1996) |
| 1999 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Konica Machine |  | só o campeão na RSSSF |
| 1999/2000 | jogos incompletos: pontos corridos | 1 | 1 | 1 | 0 | PanSa e Wild Wild West |  | título dividido entre PanSa e Wild Wild West (RSSSF e Wikipédia): dois campeões, sem vice (D-167); o Wild Wild West não está entre os 8 participantes que a RSSSF lista; a RSSSF só tem um jogo (a última rodada); Wikipédia: dividido |
| 2001 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | PanSa |  | só o campeão na RSSSF |
| 2002 | só o campeão e o vice (sem jogos nem tabela) | 0 | 0 | 0 | 0 | PanSa | Utulei Youth | a liga oficial (o PanSa perdeu um jogo só; o Utulei ficou 8 pontos atrás); fora a liga dissidente dos 14 clubes impedidos de jogar a oficial; só o campeão e o vice na RSSSF |
| 2003 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Manumea |  | campeão "assumed" pela RSSSF, a partir de um anúncio do primeiro-ministro de Samoa, Tuilaepa Sailele Malielegaoi (feriado se o Manumea ganhasse o título da Oceania); fica o campeão da lista da RSSSF e da Wikipédia |
| 2004/05 | jogos incompletos: semifinais + final | 2 | 2 | 4 | 0 | PanSa | Konica Machine | 17 clubes em três grupos; os 2 primeiros de cada num turno único; os 2 primeiros à final (RSSSF); a RSSSF só tem uma semifinal e a final |
| 2007 | fase de grupos (16 clubes) + semifinais + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 59 | 59 | 420 | 0 | Konica (Samoa Americana) | Peace Brothers | dois grupos de 8 (turno único); os 2 primeiros de cada às semifinais |
| 2008 | jogos incompletos: pontos corridos (13 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 58 | 58 | 368 | 0 | Pago Youth | Black Roses | 13 clubes, turno único; Utulei Youth excluído depois de 3 ausências (o resto foi dado 0-3); a RSSSF só tem parte dos jogos |
| 2009 | pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 35 | 35 | 214 | 0 | Black Roses | Ilaoa & To'omata | interrompida depois da 7ª rodada (de 9) pelo tsunami de 29/09/2009, que estragou o único campo de Pago Pago; os playoffs dos 4 primeiros também foram cancelados e o líder foi declarado campeão |
| 2010 | fase de grupos (15 clubes) + fase preliminar + quartas de final + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 58 | 58 | 301 | 0 | Pago Youth | Black Roses | dois grupos (turno único); os 6 primeiros de cada ao mata-mata (os 2 primeiros direto às quartas) |
| 2011 | jogos incompletos: fase de grupos (18 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 4 | 4 | 18 | 0 | Pago Youth | Vailoatai Youth | dois grupos de 9 (turno único); os 2 primeiros de cada às semifinais; a RSSSF só tem as tabelas dos grupos e o mata-mata |
| 2012 | pontos corridos (8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 56 | 56 | 246 | 0 | Pago Youth | Black Roses | Divisão 1, 8 clubes, turno e returno; o 7º e o 8º ao playoff de rebaixamento (sem dados); o Vaitogi United (6º) e o Kiwi Soccers (8º) não estão na Divisão 1 de 2013, "replaced" pelo FC SKBC e pelo Taputimu Youth (OFC, 09/08/2013, sem a causa); o Kiwi não teve time masculino em 2013, o Vaitogi jogou a Divisão 2 e o Pago Youth B (7º) ficou |
| 2013 | pontos corridos (8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 28 | 28 | 117 | 0 | FC SKBC | Pago Youth | Divisão 1, 8 clubes, turno único; o Black Roses (7º) perdeu o playoff de rebaixamento para o Vaiala Tongan (3-1) e o Pago Youth B (8º) caiu direto |
| 2014 | pontos corridos (5 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 20 | 20 | 102 | 0 | Utulei Youth | Lion Heart | Divisão 1, 5 clubes, turno e returno (o Pago Youth estava suspenso, o Tafuna Jets desistiu e o Taputimu Youth saiu da federação) |
| 2015 | jogos incompletos: pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 22 | 22 | 106 | 0 | Utulei Youth | Lion Heart | Divisão 1, 6 clubes, turno e returno; o Vaiala Tongan foi excluído (os jogos dele no 2º turno foram anulados) e o PanSa, depois do 2º W.O.; a RSSSF só tem parte dos jogos com placar (as rodadas 9 e 10 só com o resultado) |
| 2016 | jogos incompletos: fase regular (10 clubes) + grupo do título (5 clubes) + grupo inferior; 3 pontos por vitória, 1 por empate e 0 por derrota | 62 | 62 | 229 | 0 | Pago Youth | Utulei Youth | fase regular (10 clubes, turno único), depois o grupo dos 5 primeiros (o título) e o dos 5 últimos; o grupo inferior não terminou: 3 jogos sem placar na RSSSF e a classificação final sem os números |
| 2017 | jogos incompletos: pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 31 | 31 | 154 | 0 | Pago Youth | Lion Heart | 12 clubes, turno único; Ilaoa & To'omata e Tafuna Jets excluídos depois de 2 W.O.; a RSSSF só tem parte dos jogos (faltam as rodadas 4, 5, 7, 8 e 10 e quase toda a 6ª); a tabela final, sem os gols |
| 2018 | fase regular (12 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 70 | 70 | 342 | 9 | Pago Youth | Utulei Youth | fase regular (12 clubes, turno único) e mata-mata dos 4 primeiros; Lion Heart e Tafuna Jets excluídos depois de 2 W.O. (o resto foi dado 0-3) |
| 2019 | fase regular (11 clubes) + grupo do título (5 clubes) + grupo inferior (4 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 65 | 65 | 395 | 0 | Pago Youth | Utulei Youth | fase regular (11 clubes, turno único), depois os 5 primeiros (o título) e o 6º ao 9º, somando os pontos da fase regular; Green Bay e Tafuna Jets excluídos depois de 2 W.O. (o resto foi dado 0-3); as últimas rodadas foram canceladas (surto de sarampo e jogos sem importância) |
| 2021 | pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 90 | 90 | 537 | 0 | Vaiala Tongan | Pago Youth | 10 clubes, turno e returno |
| 2022 | pontos corridos (11 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 110 | 110 | 528 | 0 | Ilaoa & To'omata | Pago Youth | 11 clubes, turno e returno |
| 2023 | fase regular (11 clubes) + grupo do título (5 clubes) + grupo inferior (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 75 | 75 | 502 | 0 | Royal Puma | Pago Youth | fase regular (11 clubes, turno único), depois os 5 primeiros (o título) e os 5 seguintes, somando os pontos da fase regular (o Tafuna Jets não jogou a 2ª fase); a plataforma de resultados da federação mostra a 2ª metade como um returno de todos contra todos, com placares repetidos em datas diferentes e jogos até 09/12 (a liga acabou em 04/11): fica a RSSSF, cujos 55 jogos da fase regular batem com a plataforma (ASA1-004) |
| 2024 | pontos corridos (11 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 110 | 110 | 893 | 0 | Pago Youth | PanSa | 11 clubes, turno e returno |
| 2025 | pontos corridos (11 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 110 | 110 | 855 | 0 | Royal Puma | Pago Youth | 11 clubes, turno e returno; os jogos da plataforma de resultados da federação (Comet), conferidos com a tabela da RSSSF |

## O que não deu para coletar

- 1976, 1981-1983, 1992, 1999, 2001-2003: só o campeão (2002 com o vice); 1997, 2000 e 2005: um ou dois jogos; 2008, 2015 e 2017: parte dos jogos; 2011: só as tabelas dos grupos e o mata-mata; 2016: o grupo inferior sem o fim; 2025: só a tabela.
- O playoff de rebaixamento/acesso (2012, 2013) e a Divisão 2.
- Autores dos gols (só no mata-mata de 2018), artilheiros, cartões, estádio e público.
