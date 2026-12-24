# Coleta: Segunda Divisão Samoano-Americana (`asa-2`)

Gerado por `python coleta/asa-2/importar.py`. Pacote em `data/coleta/asa-2/pacote/`.

## Resumo

- 4 edições (2012 a 2015), 102 jogos, 448 gols, 13 clubes (todos já na asa-1; nenhum novo).
- Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12; docstring de `coleta/asa-2/importar.py`).

## Fontes

- **RSSSF** (`data/coleta/asa-2/rsssf/`, copiadas da asa-1): amsamoa2012 a amsamoa2015 (a Division 2 vem depois da Division 1 em cada página) e amsamoa2016 (o fim da Division 2: os clubes dela com [P]).
- **Wikipédia** ("2012 FFAS Senior League"): só o formato de 2012 (o playoff entre as divisões); sem os jogos.
- O ogol (753) só tem a 1ª divisão.

## Edição a edição

| Ano | Jogos | Gols | Campeão | Vice | Formato |
|---|---|---|---|---|---|
| 2012 | 56 | 244 | FC SKBC | Taputimu Youth | pontos corridos (8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota |
| 2013 | 16 | 69 | PanSa | Vaiala Tongan | pontos corridos (6 clubes) + desempate da promoção (contra a 1ª divisão); 3 pontos por vitória, 1 por empate e 0 por derrota |
| 2014 | 21 | 109 | Ilaoa & To'omata | Atu'u Broncos | jogos incompletos: pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota |
| 2015 | 9 | 26 | Pago Youth | Black Roses | jogos incompletos: pontos corridos (5 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota |

## Conferência das tabelas com os jogos

- 2012: tabela final (linha 253) fecha com os jogos.
- 2013: tabela final (linha 160) fecha com os jogos.
- 2014: tabela depois da 6ª rodada (linha 127) fecha com os jogos.
- 2015: tabela depois da 4ª rodada (linha 129) fecha com os jogos.

## Decisões

- 2012: Divisão 2 da FFAS Senior League, 8 clubes, turno e returno; o 1º (FC SKBC) e o 2º (Taputimu Youth) foram ao playoff de acesso com o 7º e o 8º da Divisão 1 (Pago Youth B e Kiwi Soccers): os jogos não são conhecidos, mas o FC SKBC e o Taputimu Youth estão na Divisão 1 de 2013 (RSSSF; a Wikipédia, "2012 FFAS Senior League", só confirma o formato).
- 2013: Divisão 2 da FFAS Senior League, 6 clubes, turno único; o PanSa subiu direto; o Vaiala Tongan (2º) ganhou o playoff de acesso do Black Roses (7º da Divisão 1), 3-1, e subiu (a data, "Dec 14?", é aproximada).
- 2014: Divisão 2 da FFAS Senior League, 6 clubes, turno e returno; o Ilaoa & To'omata subiu.
- 2015: Divisão 2 da FFAS Senior League, 5 clubes (o Pago Youth e o Tafuna Jets voltaram depois de ficar fora em 2014); Tafuna Jets e Vaitogi United excluídos depois de 2 W.O. (os jogos do Tafuna Jets foram anulados, e ele fica fora da classificação; o Vaitogi, com os jogos valendo, fica no fim); em 2016 as duas divisões viraram uma liga só (FFAS National League), com os clubes da Divisão 2 marcados [P] pela RSSSF.
- 2014: faltam as rodadas 7 a 9 ("Rounds 7-9 not available"); a tabela final só com os números dos 3 primeiros.
- 2015: a RSSSF só tem as rodadas 1 a 4 e um jogo de 07/11; a classificação final só com os pontos dos 2 primeiros.
- "bt"/"lt" (só o vencedor) = vitória sem placar (`vit_m`/`vit_v`); o "Shield"/"Cup Match" (troféu de desafio dentro da liga) sai da nota, como na asa-1.

## Correções

- 2015, Tafuna Jets x Black Roses (amsamoa2015, linha 104): jogo do Tafuna Jets, anulado com a exclusão dele (a tabela da página não o conta: o Black Roses tem 2 jogos, 3-4 em gols)
- 2015, Green Bay x Tafuna Jets (amsamoa2015, linha 109): jogo do Tafuna Jets, anulado com a exclusão dele (a tabela da página não o conta: o Green Bay tem 2 jogos, 0-0 em gols)
- 2015, Vaitogi United x Green Bay (amsamoa2015, linha 117): provável W.O.: a RSSSF dá só o vencedor ("lt"), e o Vaitogi United foi excluído depois de dois W.O. (ASA2-003)
- 2015, Black Roses x Pago Youth (amsamoa2015, linha 138): jogo de 07/11, depois da tabela da 4ª rodada: a RSSSF não dá a rodada

## O que não deu para coletar

- Os jogos do playoff de acesso de 2012 (FC SKBC e Taputimu Youth contra Pago Youth B e Kiwi Soccers); as rodadas 7 a 9 de 2014; a 2ª metade de 2015 (só um jogo, de 07/11); os números completos das tabelas finais de 2014 e 2015; autores dos gols, cartões, estádios e público (a RSSSF não dá).
