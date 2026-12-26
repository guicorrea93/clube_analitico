# Campeonato Soviético — coleta de dados

Gerado por `python coleta/urs-1/importar.py`. Pacote em `data/coleta/urs-1/pacote/`.

**Edições:** 54, de 1936 a 1991 (escopo A e identidade 1, Guilherme, 23/12/2026): os 54 títulos "National First Division" da lista de campeões da RSSSF (1936 primavera, 1936 outono, 1937 a 1940, 1945 a 1975, 1976 primavera, 1976 outono e 1977 a 1991), com todas as fases da 1ª divisão (as duas fases de 1960, 1961, 1962 e 1969; os desempates pelo título de 1964 e 1970 e o de permanência de 1964, na fase "Desempate"). Ficam de fora o 1941 (abandonado pela guerra, "unofficial" na RSSSF), 1942 a 1944 (não jogados), os torneios de seleções de 1922 a 1935, as barragens com a 1ª Liga (1960, 1961, 1985 e 1990), as divisões de baixo e a Copa.

**Total:** 12305 jogos (12305 com data, 12292 com rodada, 1779 com hora, 9498 com público), 31307 gols (31248 com autor), 64 clubes.

**Hora:** a hora local do jogo (PE-T1), em 1779 jogos de 1970 a 1990, pelo ogol: ele mostra a hora em Brasília, guardada como a hora local lida no relógio da Europa Ocidental dele (o de Madri em 17 temporadas, o de Paris em 1 e o de Lisboa em 2, pelos jogos sem hora, que ele marca com a meia-noite do dia seguinte); a hora local é a de Brasília passada de volta para esse relógio. É a hora de cada cidade (19:00 é a mais comum de Kyiv a Tashkent e Almaty), não a de Moscou. 3244 jogos com a meia-noite do ogol (sem hora) e 4 com a hora local de madrugada (a meia-noite do relógio na véspera da troca do horário de verão) ficam sem hora; 1980 e 1991 não têm hora no ogol.

**Fontes:**
- RSSSF: a página de cada temporada (tabless/su36.html a su91.html; cp1252 até 1977 e UTF-16 desde 1978), só a seção da 1ª divisão ("First Level"), jogo a jogo, com a rodada, o dia e o mês (o ano vem da temporada), os autores dos gols com o minuto e o público, e as tabelas (leitor `coleta/urs-1/rsssf_urs.py`); a lista de campeões (tablesu/ussrchamp.html) e a de artilheiros (tablesu/ussrtops.html).
- Wikipédia (en): a tabela e a matriz de resultados de cada temporada ("1936 Soviet Top League" a "1991 Soviet Top League"), com o limite de empates em adjust_points e os links dos clubes (identidade).
- Wikipédia (ru), a 3ª fonte (parecer da revisão de 26/12/2026): a tabela de 1980 (a ordem do 8º ao 10º, com a RSSSF), a tabela de medalhistas ("Чемпионат СССР по футболу": o 2º artilheiro de cada temporada, D-75), os jogos anulados de 1952 e 1953 e as listas de jogos de 1970 a 1991 (as datas em que concorda com o ogol contra a RSSSF); as páginas em `data/coleta/urs-1/wikipedia_ru/` (cópia das que a revisão URS1 baixou em 25/12/2026).
- ogol ("liga-sovietica/1539"): o calendário de 1970 a 1991 (a 3ª fonte: a hora, passada para a hora local, e o código do jogo; a data e o placar conferidos com a RSSSF). As edições de 1936 a 1969 estão vazias e a de 1976 só tem a primavera. A ESPN e o football-data não têm a liga.

**Regras:** cada tabela publicada (a da Wikipédia e a da RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar da RSSSF diferente da matriz da Wikipédia: fica o da matriz só quando fecha melhor com as tabelas, e as trocas só ficam se melhoram a fase inteira (trava do isr-1). Data: a da RSSSF; de 1970 a 1991, a do ogol e da Wikipédia ru quando as duas concordam contra ela (2 fontes contra 1). Ordem: a da tabela da Wikipédia en; quando ela e a RSSSF divergem, a da dupla que concorda com a Wikipédia ru (só 1980). Artilheiros: só com 2 fontes que se conferem (D-75: RSSSF, Wikipédia ru e en). Rebaixado = clube que não está na temporada seguinte, depois de buscar o motivo (D-18; conferido em 26/12/2026 com a linha tracejada e a marca "Relegated" da RSSSF: todos os rebaixados estão na zona de queda ou perderam o desempate); em 1940 (antes da guerra) e 1991 (a última), pela marca das tabelas. Pontos: 3-2-1 em 1936 e 1937; 2-1-0 depois; em 1973, o empate vale 0 e o vencedor dos pênaltis ganha 1 (em ajuste_pontos); de 1978 a 1988, o limite de empates (8 em 1978 e 1979, 10 depois) tira o ponto dos empates além do limite (ajuste_pontos negativo, pelo adjust_points da Wikipédia, conferido com os pontos da RSSSF; na classificação rodada a rodada, o desconto entra a partir do empate além do limite). Desistentes no meio da temporada (1940, 1952, 1953, 1990): os jogos anulados ficam como n/p, fora das tabelas, quando as fontes os trazem. Temporadas com duas fases: a ordem pelos grupos de colocação da 2ª fase (D-02), com os números da 2ª fase como as tabelas publicadas os contam (D-74 A). Critério de desempate: o que reproduz a ordem publicada (confronto direto em 8, média de gols em 10, nenhum reproduz em 4, saldo de gols em 42, vitórias em 4 fases).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Limite de empates |
|---|---|---|---|---|---|---|---|
| 1936 primavera | 7 | 21 | 85 | 85 | 2 / 0 | Dynamo Moscow | — |
| 1936 outono | 8 | 28 | 117 | 117 | 2 / 0 | Spartak Moscow | — |
| 1937 | 9 | 72 | 224 | 224 | 2 / 0 | Dynamo Moscow | — |
| 1938 | 26 | 325 | 1175 | 1175 | 1 / 1 | Spartak Moscow | — |
| 1939 | 14 | 182 | 649 | 639 | 2 / 0 | Spartak Moscow | — |
| 1940 | 13 | 176 | 551 | 551 | 2 / 0 | Dynamo Moscow | — |
| 1945 | 12 | 132 | 412 | 412 | 2 / 0 | Dynamo Moscow | — |
| 1946 | 12 | 132 | 403 | 403 | 2 / 0 | CSKA Moscow | — |
| 1947 | 13 | 156 | 465 | 465 | 2 / 0 | CSKA Moscow | — |
| 1948 | 14 | 182 | 637 | 637 | 2 / 0 | CSKA Moscow | — |
| 1949 | 18 | 306 | 922 | 922 | 2 / 0 | Dynamo Moscow | — |
| 1950 | 19 | 342 | 1041 | 1041 | 2 / 0 | CSKA Moscow | — |
| 1951 | 15 | 210 | 634 | 634 | 2 / 0 | CSKA Moscow | — |
| 1952 | 14 | 94 | 242 | 239 | 2 / 0 | Spartak Moscow | — |
| 1953 | 11 | 116 | 292 | 292 | 2 / 0 | Spartak Moscow | — |
| 1954 | 13 | 156 | 388 | 388 | 2 / 0 | Dynamo Moscow | — |
| 1955 | 12 | 132 | 377 | 377 | 2 / 0 | Dynamo Moscow | — |
| 1956 | 12 | 132 | 456 | 448 | 2 / 0 | Spartak Moscow | — |
| 1957 | 12 | 132 | 371 | 364 | 2 / 0 | Dynamo Moscow | — |
| 1958 | 12 | 132 | 445 | 445 | 2 / 0 | Spartak Moscow | — |
| 1959 | 12 | 132 | 384 | 384 | 2 / 0 | Dynamo Moscow | — |
| 1960 | 22 | 322 | 888 | 888 | 11 / 1 | Torpedo Moscow | — |
| 1961 | 22 | 342 | 987 | 979 | 8 / 0 | Dynamo Kyiv | — |
| 1962 | 22 | 342 | 874 | 873 | 8 / 0 | Spartak Moscow | — |
| 1963 | 20 | 380 | 862 | 857 | 2 / 0 | Dynamo Moscow | — |
| 1964 | 17 | 274 | 544 | 544 | 2 / 0 | Dinamo Tbilisi | — |
| 1965 | 17 | 272 | 617 | 617 | 2 / 0 | Torpedo Moscow | — |
| 1966 | 19 | 342 | 766 | 766 | 2 / 0 | Dynamo Kyiv | — |
| 1967 | 19 | 342 | 721 | 721 | 2 / 0 | Dynamo Kyiv | — |
| 1968 | 20 | 380 | 844 | 844 | 2 / 0 | Dynamo Kyiv | — |
| 1969 | 20 | 326 | 672 | 672 | 8 / 0 | Spartak Moscow | — |
| 1970 | 17 | 274 | 580 | 580 | 2 / 0 | CSKA Moscow | — |
| 1971 | 16 | 240 | 527 | 527 | 2 / 0 | Dynamo Kyiv | — |
| 1972 | 16 | 240 | 565 | 565 | 2 / 0 | Zorya Luhansk | — |
| 1973 | 16 | 240 | 548 | 548 | 2 / 0 | Ararat Yerevan | — |
| 1974 | 16 | 240 | 573 | 573 | 2 / 0 | Dynamo Kyiv | — |
| 1975 | 16 | 240 | 544 | 544 | 2 / 0 | Dynamo Kyiv | — |
| 1976 primavera | 16 | 120 | 263 | 263 | 2 / 0 | Dynamo Moscow | — |
| 1976 outono | 16 | 120 | 252 | 252 | 2 / 0 | Torpedo Moscow | — |
| 1977 | 16 | 240 | 486 | 481 | 2 / 0 | Dynamo Kyiv | — |
| 1978 | 16 | 240 | 560 | 560 | 2 / 0 | Dinamo Tbilisi | Chornomorets Odesa -2; Dynamo Kyiv -1; Dynamo Moscow -2; Lokomotiv Moscow -1; Torpedo Moscow -3 |
| 1979 | 18 | 306 | 758 | 758 | 2 / 0 | Spartak Moscow | Ararat Yerevan -5; Chornomorets Odesa -3; Dinamo Tbilisi -4; Dynamo Moscow -1; Kairat -1; Lokomotiv Moscow -4; Pakhtakor -1; SKA Rostov-on-Don -6; Spartak Moscow -2; Torpedo Moscow -1; Zenit Saint Petersburg -1; Zorya Luhansk -3 |
| 1980 | 18 | 306 | 690 | 690 | 2 / 0 | Dynamo Kyiv | Ararat Yerevan -1; CSKA Moscow -2; Dinamo Minsk -2; Dynamo Moscow -4; Kairat -1; Torpedo Moscow -1 |
| 1981 | 18 | 306 | 779 | 779 | 2 / 0 | Dynamo Kyiv | Dinamo Minsk -3; Kairat -2; Neftçi Bakı -2; Torpedo Moscow -4 |
| 1982 | 18 | 306 | 776 | 776 | 2 / 0 | Dinamo Minsk | Chornomorets Odesa -1; Dnipro -2; Metalist Kharkiv -1; Pakhtakor -1; Torpedo Moscow -2 |
| 1983 | 18 | 306 | 725 | 725 | 1 / 1 | Dnipro | CSKA Moscow -2; Dynamo Moscow -1; Torpedo Kutaisi -2; Torpedo Moscow -1; Zenit Saint Petersburg -1 |
| 1984 | 18 | 306 | 767 | 764 | 2 / 0 | Zenit Saint Petersburg | Dinamo Minsk -3; Dynamo Kyiv -3; Žalgiris -1 |
| 1985 | 18 | 306 | 795 | 786 | 1 / 1 | Dynamo Kyiv | Ararat Yerevan -2; Dnipro -1; Kairat -3; Neftçi Bakı -1; Shakhtar Donetsk -2; Žalgiris -1 |
| 1986 | 16 | 240 | 579 | 579 | 2 / 0 | Dynamo Kyiv | Dynamo Moscow -1; Neftçi Bakı -2; Torpedo Moscow -1 |
| 1987 | 16 | 240 | 510 | 510 | 2 / 0 | Spartak Moscow | CSKA Moscow -1; Dynamo Moscow -1; Spartak Moscow -1; Torpedo Moscow -2 |
| 1988 | 16 | 240 | 526 | 526 | 2 / 0 | Dnipro | Lokomotiv Moscow -2 |
| 1989 | 16 | 240 | 523 | 523 | 2 / 0 | Spartak Moscow | — |
| 1990 | 13 | 157 | 364 | 364 | 2 / 0 | Dynamo Kyiv | — |
| 1991 | 16 | 240 | 572 | 572 | 2 / 0 | CSKA Moscow | — |

## Conferência e ocorrências, temporada a temporada

### 1936 primavera

- sem ocorrências

### 1936 outono

- o CDKA, 8º e último, tem a marca de rebaixado na Wikipédia: caiu para o Grupo B, mas voltou ao Grupo A depois de 2 jogos de 1937 (Wikipédia, 1937 Soviet Top League: "After playing two games in the Group B it was decided to return CDKA Moscow back to the Group A"); está em 1937 e não conta como rebaixado

### 1937

- 2 jogos com o mando invertido na matriz da Wikipédia (o mesmo placar; fica o mando da RSSSF): Lokomotiv Moscow x Serp i Molot Moscow (1937-08-19); Serp i Molot Moscow x Lokomotiv Moscow (1937-09-18)

### 1938

- Zenit Leningrad x Stroitel Baku (1938-11-08): vitória dada ao Zenit Leningrad fora de campo (RSSSF: "Awarded", 3-0); as tabelas contam a vitória sem os gols: W.O., gols vazios
- tabela (Liga) da RSSSF x jogos — Dinamo Tbilisi tabela [25, 11, 9, 5, 53, 38, 31] jogos [25, 11, 9, 5, 54, 39, 31] (a tabela da Wikipédia fecha com os jogos)
- tabela (Liga) da RSSSF x jogos — Shakhtar Donetsk tabela [25, 11, 7, 7, 55, 50, 29] jogos [25, 11, 7, 7, 56, 51, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela (Liga) da RSSSF x jogos — Dynamo Rostov-on-Don tabela [25, 7, 6, 11, 39, 43, 20] jogos [25, 7, 6, 12, 39, 43, 20] (a tabela da Wikipédia fecha com os jogos)
- artilheiro só da RSSSF, fora (D-75: só com 2 fontes): Aleksandr Ponomarev (Traktor Stalingrad) 19; a Wikipédia ru dá Makar Goncharenko 20; a Wikipédia en, Makar Honcharenko 20
- artilheiro pela Wikipédia ru e pela en (D-75): Makar Goncharenko (Dynamo Kyiv) 20, que a en escreve Makar Honcharenko; a RSSSF dá Aleksandr Ponomarev (Traktor Stalingrad) 19

### 1939

- CSKA Moscow x Dinamo Tbilisi (1939-11-18): a RSSSF dá o mesmo mando nos dois jogos do par; fica o mando da matriz da Wikipédia (o mesmo placar)

### 1940

- 20 jogos anulados (Locomotive Tbilisi desistiu: desistiu depois de 20 jogos, e os resultados foram anulados (RSSSF, su40.html: "Lokomotiv Tbilisi withdrew after 20 matches. Their results were annuled")): n/p, sem placar, o de campo na observação
- 6 jogos com o mando invertido na matriz da Wikipédia (o mesmo placar; fica o mando da RSSSF): Dynamo Moscow x Lokomotiv Moscow (1940-10-15); Lokomotiv Moscow x Dynamo Moscow (1940-11-08); Dynamo Moscow x Krylia Sovetov Moscow (1940-05-05); Krylia Sovetov Moscow x Dynamo Moscow (1940-11-17)...
- Krylia Sovetov Moscow x Lokomotiv Moscow (1940-09-20): a RSSSF dá o mesmo mando nos dois jogos do par; fica o mando da matriz da Wikipédia (o mesmo placar)
- rebaixados pela marca das tabelas (Serp i Molot Moscow): 1941 ficou fora (abandonado em junho pela guerra) e 1942 a 1944 não foram jogados: os rebaixados pela marca "Relegated" da RSSSF

### 1945

- 2 jogos com o mando invertido na matriz da Wikipédia (o mesmo placar; fica o mando da RSSSF): Dynamo Moscow x Lokomotiv Moscow (1945-05-26); Lokomotiv Moscow x Dynamo Moscow (1945-08-04)

### 1946

- sem ocorrências

### 1947

- Rotor Volgograd x VVS Moscow (1947-05-15): vitória dada ao Rotor Volgograd fora de campo (RSSSF: "Awarded", 3-0); as tabelas contam a vitória sem os gols: W.O., gols vazios

### 1948

- 4 jogos com o mando invertido na matriz da Wikipédia (o mesmo placar; fica o mando da RSSSF): Zenit Saint Petersburg x Dynamo Saint Petersburg (1948-06-12); Dynamo Saint Petersburg x Zenit Saint Petersburg (1948-07-29); VVS Moscow x Lokomotiv Moscow (1948-07-04); Lokomotiv Moscow x VVS Moscow (1948-09-13)

### 1949

- sem ocorrências

### 1950

- sem ocorrências

### 1951

- 2 placares diferentes na matriz da Wikipédia; fica a RSSSF, que fecha melhor com as tabelas: Torpedo Moscow x VVS Moscow (1951-05-22): RSSSF 2-0, matriz 2-3; VVS Moscow x Torpedo Moscow (1951-08-30): RSSSF 2-1, matriz 0-2

### 1952

- 9 jogos com o mando invertido na matriz da Wikipédia (o mesmo placar; fica o mando da RSSSF): Dinamo Tbilisi x VVS Moscow (1952-10-13); Dynamo Kyiv x Lokomotiv Moscow (1952-07-16); Dinamo Tbilisi x Lokomotiv Moscow (1952-09-11); Dinamo Tbilisi x Torpedo Moscow (1952-08-12)...
- 2 placares diferentes na matriz da Wikipédia; fica a RSSSF, que fecha melhor com as tabelas: VVS Moscow x Krylia Sovetov Samara (1952-09-09): RSSSF 1-2, matriz 0-1; VVS Moscow x MVO Moscow (1952-08-20): RSSSF 0-1, matriz 1-1
- 3 jogos da matriz da Wikipédia sem par na RSSSF (a fase já tem os 91 jogos das tabelas): Krylia Sovetov Samara 1-4 Dynamo Saint Petersburg; VVS Moscow 2-2 Dynamo Moscow; VVS Moscow 1-2 Lokomotiv Moscow
- 3 jogos anulados do CSKA Moscow pela Wikipédia ru ("Аннулированные матчи"), que a RSSSF e a Wikipédia en não listam: n/p, sem placar, o de campo na observação; os jogos somam a linha da RSSSF

### 1953

- Žalgiris x Dynamo Moscow (1953-07-10): a RSSSF dá o mesmo mando nos dois jogos do par; fica o mando da matriz da Wikipédia (o mesmo placar)
- 6 jogos anulados do MVO Moscow pela Wikipédia ru ("Аннулированные матчи"), que a RSSSF e a Wikipédia en não listam: n/p, sem placar, o de campo na observação; os 6 jogos somam 6-6 nos gols, como a tabela da Wikipédia ru; a RSSSF dá 6-5 na linha do MVO

### 1954

- sem ocorrências

### 1955

- sem ocorrências

### 1956

- sem ocorrências

### 1957

- sem ocorrências

### 1958

- 2 jogos com o mando invertido na matriz da Wikipédia (o mesmo placar; fica o mando da RSSSF): Torpedo Moscow x CSKA Moscow (1958-07-20); CSKA Moscow x Torpedo Moscow (1958-09-15)

### 1959

- sem ocorrências

### 1960

- fase Segunda fase · 1º ao 6º: a tabela publicada conta sem os jogos da 1ª fase (o número de jogos das tabelas)
- fase Segunda fase · 7º ao 12º: a tabela publicada conta sem os jogos da 1ª fase (o número de jogos das tabelas)
- fase Segunda fase · 13º ao 18º: a tabela publicada conta sem os jogos da 1ª fase (o número de jogos das tabelas)
- fase Segunda fase · 19º ao 22º: a tabela publicada conta sem os jogos da 1ª fase (o número de jogos das tabelas)
- CSKA Moscow x Dynamo Kyiv (1960-07-19): vitória dada ao Dynamo Kyiv sem gols pela matriz da Wikipédia, que fecha com a tabela dela; a RSSSF dá 1-2 (o placar de campo)
- tabela (Primeira fase · 2) da RSSSF x jogos — Dynamo Kyiv tabela [20, 12, 3, 5, 46, 23, 27] jogos [20, 13, 2, 5, 46, 23, 28] (a tabela da Wikipédia fecha com os jogos)
- tabela (Primeira fase · 2) da RSSSF x jogos — CSKA Moscow tabela [20, 12, 2, 6, 38, 17, 26] jogos [20, 12, 1, 7, 38, 17, 25] (a tabela da Wikipédia fecha com os jogos)

### 1961

- tabela da Wikipédia fora da 1ª divisão desta edição (outra temporada do mesmo artigo ou barragem com a 1ª Liga), sem par na RSSSF: 3 clubes (Locomotive Tbilisi, Tallinna Kalev, Torpedo Kutaisi)
- fase Segunda fase · 1º ao 10º: a tabela publicada conta com todos os jogos da 1ª fase dos clubes do grupo (o número de jogos das tabelas)
- fase Segunda fase · 11º ao 22º: a tabela publicada conta com todos os jogos da 1ª fase dos clubes do grupo (o número de jogos das tabelas)
- Dinamo Tbilisi x Ararat Yerevan (1961-10-01): vitória dada ao Ararat Yerevan fora de campo (RSSSF: "Awarded", 0-3); as tabelas contam a vitória sem os gols: W.O., gols vazios
- Admiralteyets Leningrad não está na temporada seguinte, mas não caiu: dissolvido depois da temporada; o Dinamo Leningrad ficou com a vaga (Wikipédia, nota da tabela: "Admiralteets Leningrad were disbanded after the season and they were replaced by Dynamo Leningrad"; RSSSF, su62.html: "Admiralteyets Leningrad were replaced by Dinamo Leningrad under decision of Leningrad City sports authorities")

### 1962

- fase Segunda fase · 1º ao 12º: a tabela publicada conta com os jogos da 1ª fase entre os clubes do grupo (o número de jogos das tabelas)
- fase Segunda fase · 13º ao 22º: a tabela publicada conta com os jogos da 1ª fase entre os clubes do grupo (o número de jogos das tabelas)
- Pakhtakor x Zimbru Chișinău (1962-11-10): o gol do Zimbru Chișinău aos 48' sem autor na RSSSF ("? 48"): fora do gols.csv e da conta dos gols com autor
- artilheiro só da RSSSF, fora (D-75: só com 2 fontes): Mikhail Mustygin (Belarus Minsk) 16; a Wikipédia ru dá Mikhail Mustygin 17; a Wikipédia en, Mikhail Mustygin 17
- artilheiro só da RSSSF, fora (D-75: só com 2 fontes): Boris Kazakov (Kryliya Sovetov Kuibyshev) 16; a Wikipédia ru dá Mikhail Mustygin 17; a Wikipédia en, Mikhail Mustygin 17
- artilheiro só da RSSSF, fora (D-75: só com 2 fontes): Eduard Markarov (Neftyanik Baku) 16; a Wikipédia ru dá Mikhail Mustygin 17; a Wikipédia en, Mikhail Mustygin 17
- artilheiro só da RSSSF, fora (D-75: só com 2 fontes): Yuri Sevidov (Spartak Moskva) 16; a Wikipédia ru dá Mikhail Mustygin 17; a Wikipédia en, Mikhail Mustygin 17
- artilheiro pela Wikipédia ru e pela en (D-75): Mikhail Mustygin (Dinamo Minsk) 17; a RSSSF dá Mikhail Mustygin (Belarus Minsk) 16; Boris Kazakov (Kryliya Sovetov Kuibyshev) 16; Eduard Markarov (Neftyanik Baku) 16; Yuri Sevidov (Spartak Moskva) 16

### 1963

- sem ocorrências

### 1964

- 2 placares diferentes na matriz da Wikipédia; fica a RSSSF, que fecha melhor com as tabelas: Kairat x Zimbru Chișinău (1964-05-17): RSSSF 1-0, matriz 0-1; Kairat x Shinnik Yaroslavl (1964-09-21): RSSSF 0-1, matriz 1-0
- nenhum critério calculado reproduz a ordem publicada (Liga): 2 posições (ex.: Dinamo Tbilisi, Torpedo Moscow); fica a ordem publicada

### 1965

- Spartak Moscow x Shakhtar Donetsk (1965-11-16): a RSSSF dá o mesmo mando nos dois jogos do par; fica o mando da matriz da Wikipédia (o mesmo placar)

### 1966

- 1 placar diferente na matriz da Wikipédia; fica a RSSSF, que fecha melhor com as tabelas: Krylia Sovetov Samara x Shakhtar Donetsk (1966-07-03): RSSSF 1-1, matriz 1-0

### 1967

- sem ocorrências

### 1968

- sem ocorrências

### 1969

- fase Segunda fase · 1º ao 14º: a tabela publicada conta com os jogos da 1ª fase entre os clubes do grupo (o número de jogos das tabelas)
- fase Segunda fase · 15º ao 20º: a tabela publicada conta com todos os jogos da 1ª fase dos clubes do grupo (o número de jogos das tabelas)

### 1970

- ogol (3ª fonte): 274 de 274 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem; 2 com o mando invertido no ogol (fica o da RSSSF, conferido com a matriz: CSKA Moscow x Dynamo Moscow (1970-12-05); CSKA Moscow x Dynamo Moscow (1970-12-06))

### 1971

- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem

### 1972

- Spartak Moscow x Zorya Luhansk (1972-11-18): a RSSSF dá o mesmo mando nos dois jogos do par; fica o mando da matriz da Wikipédia (o mesmo placar)
- 1 placar diferente na matriz da Wikipédia; fica a RSSSF, que fecha melhor com as tabelas (o ogol confirma a RSSSF em 1 de 1): Neftçi Bakı x Zorya Luhansk (1972-05-29): RSSSF 3-1, matriz 3-0; o ogol dá 3-1
- 1 jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes contra 1): Zenit Saint Petersburg x Spartak Moscow (1972-07-17; a RSSSF dá 1972-06-17)
- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); 1 com a data diferente da RSSSF (fica a da RSSSF; ex.: Zorya Luhansk x Dnipro (RSSSF 1972-06-28, ogol 1972-06-20)); 1 com o mando invertido no ogol (fica o da RSSSF, conferido com a matriz: Spartak Moscow x Zorya Luhansk (1972-11-18))

### 1973

- 1 placar diferente na matriz da Wikipédia; fica a RSSSF, que fecha melhor com as tabelas (o ogol confirma a RSSSF em 1 de 1): Karpaty Lviv x CSKA Moscow (1973-04-14): RSSSF 0-0, matriz 0-9; o ogol dá 0-0
- 1 jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes contra 1): Dynamo Moscow x Karpaty Lviv (1973-05-27; a RSSSF dá 1973-05-28)
- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem

### 1974

- 1 jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes contra 1): Zorya Luhansk x Kairat (1974-09-16; a RSSSF dá 1974-09-17)
- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem
- placar diferente no ogol — Chornomorets Odesa x Zenit Saint Petersburg (1974-09-02): fica 2-0 (RSSSF + Wikipédia (matriz)); o ogol dá 0-0
- placar diferente no ogol — Chornomorets Odesa x Ararat Yerevan (1974-11-10): fica 2-1 (RSSSF + Wikipédia (matriz)); o ogol dá 0-0

### 1975

- 1 jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes contra 1): Dynamo Moscow x Dinamo Tbilisi (1975-04-20; a RSSSF dá 1975-04-21)
- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem

### 1976 primavera

- ogol (3ª fonte): 120 de 120 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem

### 1976 outono

- nenhum critério calculado reproduz a ordem publicada (Liga): 8 posições (ex.: Zenit Saint Petersburg, Dynamo Moscow); fica a ordem publicada

### 1977

- 1 placar diferente na matriz da Wikipédia; fica a RSSSF, que fecha melhor com as tabelas (o ogol confirma a RSSSF em 1 de 1): Zorya Luhansk x Ararat Yerevan (1977-10-12): RSSSF 2-2, matriz 2-0; o ogol dá 2-2
- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem

### 1978

- 1 jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes contra 1): Dinamo Tbilisi x CSKA Moscow (1978-10-22; a RSSSF dá 1978-10-23)
- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem

### 1979

- 1 jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes contra 1): Kairat x SKA Rostov-on-Don (1979-06-12; a RSSSF dá 1979-06-13)
- ogol (3ª fonte): 306 de 306 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem
- nenhum critério calculado reproduz a ordem publicada (Liga): 6 posições (ex.: Pakhtakor, Zenit Saint Petersburg); fica a ordem publicada

### 1980

- 91 placares diferentes na matriz da Wikipédia; fica a RSSSF, que fecha melhor com as tabelas (o ogol confirma a RSSSF em 91 de 91): Ararat Yerevan x Kuban Krasnodar (1980-04-03): RSSSF 1-0, matriz 1-1; o ogol dá 1-0; Dinamo Tbilisi x Dinamo Minsk (1980-04-03): RSSSF 0-0, matriz 4-0; o ogol dá 0-0; Karpaty Lviv x SKA Rostov-on-Don (1980-04-03): RSSSF 0-0, matriz 1-0; o ogol dá 0-0; Neftçi Bakı x Dinamo Minsk (1980-04-07): RSSSF 0-4, matriz 1-0; o ogol dá 0-4; Pakhtakor x Ararat Yerevan (1980-04-07): RSSSF 1-0, matriz 1-2; o ogol dá 1-0; SKA Rostov-on-Don x Spartak Moscow (1980-04-07): RSSSF 2-1, matriz 1-1; o ogol dá 2-1...
- ogol (3ª fonte): 306 de 306 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); 306 sem data no ogol; as datas batem
- ordem (Liga): ordem da RSSSF e da Wikipédia ru; a Wikipédia en dá 8º Dinamo Minsk, 9º Ararat Yerevan, 10º SKA Rostov-on-Don (fonte: https://ru.wikipedia.org/wiki/Чемпионат_СССР_по_футболу_1980_(высшая_лига); a RSSSF: https://www.rsssf.org/tabless/su80.html)
- nenhum critério calculado reproduz a ordem publicada (Liga): 3 posições (ex.: Ararat Yerevan, SKA Rostov-on-Don); fica a ordem publicada

### 1981

- o Pakhtakor, 18º e último, não caiu: a federação o livrou do rebaixamento por 3 anos depois do acidente aéreo de 1979 que matou o time inteiro (RSSSF, su81.html: "Pahtakor Tashkent were given exemption from relegation for 3 years, after the plane crash of 1979")
- ogol (3ª fonte): 306 de 306 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem

### 1982

- ogol (3ª fonte): 306 de 306 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); 5 com a data diferente da RSSSF (fica a da RSSSF; ex.: Chornomorets Odesa x Spartak Moscow (RSSSF 1982-10-30, ogol 1982-10-24); CSKA Moscow x Torpedo Kutaisi (RSSSF 1982-10-30, ogol 1982-10-24); Dynamo Kyiv x Dynamo Moscow (RSSSF 1982-10-30, ogol 1982-10-24)); 2 com o mando invertido no ogol (fica o da RSSSF, conferido com a matriz: Torpedo Moscow x Dynamo Moscow (1982-04-07); Dynamo Moscow x Torpedo Moscow (1982-08-08))

### 1983

- 2 jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes contra 1): Torpedo Moscow x Dinamo Minsk (1983-05-13; a RSSSF dá 1983-05-12); CSKA Moscow x Žalgiris (1983-05-14; a RSSSF dá 1983-05-13)
- ogol (3ª fonte): 306 de 306 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem
- ajuste de pontos — Torpedo Kutaisi: fica o da RSSSF (-2), que fecha com os jogos e com os pontos das duas tabelas; a Wikipédia dá adjust_points +0 e outros empates e derrotas
- tabela (Liga) da Wikipédia x jogos — Shakhtar Donetsk tabela [34, 16, 5, 13, 48, 40, 37] jogos [34, 16, 3, 15, 48, 40, 35] (a tabela da RSSSF fecha com os jogos)
- tabela (Liga) da Wikipédia x jogos — Torpedo Kutaisi tabela [34, 4, 10, 20, 26, 58, 18] jogos [34, 4, 12, 18, 26, 58, 18] (a tabela da RSSSF fecha com os jogos)

### 1984

- Neftçi Bakı x Shakhtar Donetsk (1984-09-23): fica 3-0 (matriz da Wikipédia), que fecha com as tabelas; a RSSSF dá 2-0; o ogol dá 3-0
- 7 jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes contra 1): Chornomorets Odesa x Spartak Moscow (1984-05-25; a RSSSF dá 1984-05-24); Dynamo Kyiv x Dynamo Moscow (1984-05-25; a RSSSF dá 1984-05-24); Dinamo Minsk x Ararat Yerevan (1984-05-25; a RSSSF dá 1984-05-24); SKA Rostov-on-Don x Pakhtakor (1984-05-25; a RSSSF dá 1984-05-24); Torpedo Moscow x Shakhtar Donetsk (1984-05-25; a RSSSF dá 1984-05-24); Zenit Saint Petersburg x Neftçi Bakı (1984-05-25; a RSSSF dá 1984-05-24); Žalgiris x Dinamo Tbilisi (1984-05-25; a RSSSF dá 1984-05-24)
- ogol (3ª fonte): 306 de 306 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); 6 com a data diferente da RSSSF (fica a da RSSSF; ex.: Ararat Yerevan x Dinamo Minsk (RSSSF 1984-07-24, ogol 1984-07-21); Dinamo Tbilisi x Žalgiris (RSSSF 1984-07-24, ogol 1984-07-21); Dnipro x CSKA Moscow (RSSSF 1984-07-24, ogol 1984-07-21))

### 1985

- Chornomorets e Neftçi, 15º e 16º, ficaram na Liga Superior pelo torneio de rebaixamento com clubes da 1ª Liga (fora do escopo; RSSSF, su85.html: "Chernomorets and Neftchi kept their places in the Supreme League")
- tabela da Wikipédia fora da 1ª divisão desta edição (outra temporada do mesmo artigo ou barragem com a 1ª Liga), sem par na RSSSF: 4 clubes (CSKA Moscow, Chornomorets Odesa, Daugava Riga, Neftçi Bakı)
- Shakhtar Donetsk x Dinamo Minsk (1985-11-15): fica 3-0 (matriz da Wikipédia), que fecha com as tabelas; a RSSSF dá 2-0; o ogol dá 3-0
- 2 placares diferentes na matriz da Wikipédia; fica a RSSSF, que fecha melhor com as tabelas (o ogol confirma a RSSSF em 2 de 2): SKA Rostov-on-Don x Spartak Moscow (1985-07-05): RSSSF 0-1, matriz 0-2; o ogol dá 0-1; Dnipro x Dynamo Moscow (1985-07-13): RSSSF 5-0, matriz 2-0; o ogol dá 5-0
- 1 jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes contra 1): Spartak Moscow x Neftçi Bakı (1985-08-17; a RSSSF dá 1985-08-18)
- ogol (3ª fonte): 306 de 306 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem
- tabela (Liga) da RSSSF x jogos — Dynamo Kyiv tabela [34, 20, 8, 6, 64, 28, 48] jogos [34, 20, 8, 6, 64, 26, 48] (a tabela da Wikipédia fecha com os jogos)

### 1986

- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); 1 com a data diferente da RSSSF (fica a da RSSSF; ex.: Žalgiris x Dynamo Kyiv (RSSSF 1986-07-04, ogol 1986-06-01)); 1 com o mando invertido no ogol (fica o da RSSSF, conferido com a matriz: Torpedo Kutaisi x Dynamo Moscow (1986-11-01))

### 1987

- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem

### 1988

- 2 placares diferentes na matriz da Wikipédia; fica a RSSSF, que fecha melhor com as tabelas (o ogol confirma a RSSSF em 2 de 2): Dnipro x Torpedo Moscow (1988-09-25): RSSSF 2-0, matriz 2-2; o ogol dá 2-0; Neftçi Bakı x Dynamo Kyiv (1988-11-19): RSSSF 1-2, matriz 2-1; o ogol dá 1-2
- 1 jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes contra 1): Shakhtar Donetsk x Dynamo Kyiv (1988-03-11; a RSSSF dá 1988-03-12)
- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); 3 com a data diferente da RSSSF (fica a da RSSSF; ex.: Lokomotiv Moscow x Dinamo Minsk (RSSSF 1988-04-24, ogol 1988-04-23); Dynamo Moscow x Dnipro (RSSSF 1988-08-01, ogol 1988-07-31); Dynamo Moscow x Ararat Yerevan (RSSSF 1988-10-27, ogol 1988-08-25)); 2 com o mando invertido no ogol (fica o da RSSSF, conferido com a matriz: Dynamo Kyiv x Neftçi Bakı (1988-07-04); Neftçi Bakı x Dynamo Kyiv (1988-11-19))

### 1989

- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem
- Dinamo Tbilisi não está na temporada seguinte, mas não caiu: saiu antes de 1990 para o campeonato da Geórgia (RSSSF, su90.html: "Georgian teams (Dinamo Tbilisi and Guria Lanchkhuti) withdrew before the start of the tournament, when Georgian Football Federation decided to establish its own championship")

### 1990

- Chornomorets Odesa x Žalgiris (1990-03-09): o jogo anulado do Žalgiris, que a RSSSF não lista, entra pelo ogol como n/p (1-0 em campo; Wikipédia, nota da tabela: "withdrew from the championship after losing to Chornomorets 1–0 in Odesa"; a data e a hora do ogol)
- ogol (3ª fonte): 156 de 157 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); as datas batem

### 1991

- 4 jogos com a data do ogol e da Wikipédia ru, que concordam contra a RSSSF (2 fontes contra 1): Dinamo Minsk x Pakhtakor (1991-04-27; a RSSSF dá 1991-04-28); Spartak Moscow x CSKA Moscow (1991-04-27; a RSSSF dá 1991-04-29); Ararat Yerevan x Pakhtakor (1991-06-06; a RSSSF dá 1991-06-05); Metalist Kharkiv x Spartak Moscow (1991-08-13; a RSSSF dá 1991-08-14)
- ogol (3ª fonte): 240 de 240 jogos casados com a RSSSF (a hora e o código do jogo vêm dele); 11 com a data diferente da RSSSF (fica a da RSSSF; ex.: Spartak Moscow x Pakhtakor (RSSSF 1991-07-03, ogol 1991-03-31); Dynamo Kyiv x Spartak Moscow (RSSSF 1991-07-26, ogol 1991-04-05); Spartak Vladikavkaz x Spartak Moscow (RSSSF 1991-06-24, ogol 1991-04-09))
- rebaixados pela marca das tabelas (—): a URSS acabou em dezembro de 1991 e não houve a temporada de 1992; as tabelas (RSSSF e Wikipédia) não marcam rebaixados: ninguém caiu

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_urs.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/urs-1/wikipedia/_redirecionamentos.json`), com o país de hoje. As chaves dos clubes que já estão noutros cadastros (rus, ukr, geo, blr, arm, aze, kaz, mda, ltu, lva, est; uzb e tjk do agente da Ásia) são as de lá.
- Pelos redirecionamentos: CDKA, CDSA, CSK MO e CSKA; Stalinets e Zenit Leningrad (o Zenit); Krasnaya Zarya e Elektrik Leningrad (o Elektrosila, à parte do Zenit); Traktor e Torpedo Stalingrad (o Rotor); Krylya Sovetov e Zenit Kuibyshev (o Krylia Sovetov Samara); SKVO e SKA Rostov; Stakhanovets e Shakhtyor Stalino (o Shakhtar); Avangard e Metallist Kharkov (o Metalist); Dinamo, Spartak e Belarus Minsk (o Dinamo Minsk); Dinamo e Spartak Yerevan (o Ararat); Burevestnik, Moldova e Nistru Kishinev (o Zimbru); Spartak e Žalgiris Vilnius; Neftyanik e Neftchi Baku (o Neftçi); Dinamo Kirovabad (o Kəpəz); Temp Baku (o Stroitel Baku).
- Links vermelhos, pelo nome do link: Admiralteyets Leningrad, Trudovyye Rezervy Leningrad, Burevestnik Moscow, Pishchevik Moscow, Stalinets Moscow, Dynamo Rostov-on-Don, ODO Sverdlovsk, VMS Moscow e Krylia Sovetov Moscow (dois links vermelhos de grafias diferentes, um time só); o MVO (sem link) é "MVO Moscow".
- Refundação = outro clube (D-230, 26/12/2026): o Volga de Gorky de 1964 (clube de 1963, dissolvido em 1984) é "Volga Gorky", à parte do Volga Nizhny Novgorod do rus-1 (o clube de 1998); o Spartak Tbilisi de 1950 e 1951 (clube de 1946) é "Spartak Tbilisi (1946)", à parte do Spartaki Tbilisi do geo-1 (o de 2002). O Dinamo Odessa de 1938 e 1939 fica à parte do Chornomorets (D-236 A). O Torpedo de Gorky é "Torpedo Nizhny Novgorod" (URS1-007).
- Nomes de época (D-03): o nome da tabela de cada temporada (a da Wikipédia en; sem ela, a da RSSSF), pela regra comum `epocas.py`, mais o CDKA, o CDSA e o CSK MO do CSKA (`EPOCAS_FORCAR`), no `nomes_fonte` como "epoca:".
- O Pamir Dushanbe fica com a chave do tjk-1 (o Pamir de 1992 a 1995, que o agente da Ásia separa do CSKA Pamir), embora o link da Wikipédia leve ao artigo do CSKA Pamir.
- Nas páginas da RSSSF, os nomes das tabelas pelo cadastro (`ALIAS`) e os nomes curtos das rodadas entre os clubes da temporada (`Nomes` no importador); no ogol, pelo código (`OGOL`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Hora:** só de 1970 a 1990 (menos o outono de 1976 e 1980, que o ogol dá sem hora; 1991 também vem sem hora), pelo ogol, na hora local de cada cidade; de 1986 a 1988 quase todos os jogos estão sem hora no ogol.
- **Público:** o da RSSSF, que falta em várias temporadas dos anos 1940 a 1962.
- **Autores dos gols:** os da RSSSF, quando o número de autores fecha com o placar; sem cartões e árbitros.
- **Jogos dos desistentes de 1952 (CDSA) e 1953 (MVO):** só a Wikipédia ru os lista (data, mandante e placar de campo); entram como n/p, sem rodada.
