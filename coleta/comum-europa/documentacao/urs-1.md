# Campeonato Soviético (`urs-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/urs-1/pacote/` e do importador `coleta/urs-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/urs-1.md`.

## 1. O que temos

- **Edições:** 54, de 1936 primavera a 1991.
- **Jogos:** 12305; **gols:** 31307; **gols com autor:** 31248 (100%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 64; **artilheiros:** 54 temporadas com artilheiro (64 linhas, com empates).
- **Classificação final:** 54 temporadas; **rodada a rodada:** 50 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1884 linhas, de 108 tabelas.
- **Observação da competição:** Campeonato da União Soviética de 1936 a 1991: o Grupo A (1936 a 1940, com duas temporadas em 1936), o Primeiro Grupo (1945 a 1949), a Classe A (1950 a 1969) e a Liga Superior (1970 a 1991, com duas temporadas em 1976). Os clubes ficam com o país de hoje. Depois de 1991: as ligas da Rússia (rus-1, a sucessora), da Ucrânia, da Geórgia, da Belarus e das outras ex-repúblicas.

## 2. Fontes e regras

**Fontes:**

- RSSSF: a página de cada temporada (tabless/su36.html a su91.html; cp1252 até 1977 e UTF-16 desde 1978), só a seção da 1ª divisão ("First Level"), jogo a jogo, com a rodada, o dia e o mês (o ano vem da temporada), os autores dos gols com o minuto e o público, e as tabelas (leitor `coleta/urs-1/rsssf_urs.py`); a lista de campeões (tablesu/ussrchamp.html) e a de artilheiros (tablesu/ussrtops.html).
- Wikipédia (en): a tabela e a matriz de resultados de cada temporada ("1936 Soviet Top League" a "1991 Soviet Top League"), com o limite de empates em adjust_points e os links dos clubes (identidade).
- Wikipédia (ru), a 3ª fonte (parecer da revisão de 26/12/2026): a tabela de 1980 (a ordem do 8º ao 10º, com a RSSSF), a tabela de medalhistas ("Чемпионат СССР по футболу": o 2º artilheiro de cada temporada, D-75), os jogos anulados de 1952 e 1953 e as listas de jogos de 1970 a 1991 (as datas em que concorda com o ogol contra a RSSSF); as páginas em `data/coleta/urs-1/wikipedia_ru/` (cópia das que a revisão URS1 baixou em 25/12/2026).
- ogol ("liga-sovietica/1539"): o calendário de 1970 a 1991 (a 3ª fonte: a hora, passada para a hora local, e o código do jogo; a data e o placar conferidos com a RSSSF). As edições de 1936 a 1969 estão vazias e a de 1976 só tem a primavera. A ESPN e o football-data não têm a liga.

**Regras da importação:** cada tabela publicada (a da Wikipédia e a da RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar da RSSSF diferente da matriz da Wikipédia: fica o da matriz só quando fecha melhor com as tabelas, e as trocas só ficam se melhoram a fase inteira (trava do isr-1). Data: a da RSSSF; de 1970 a 1991, a do ogol e da Wikipédia ru quando as duas concordam contra ela (2 fontes contra 1). Ordem: a da tabela da Wikipédia en; quando ela e a RSSSF divergem, a da dupla que concorda com a Wikipédia ru (só 1980). Artilheiros: só com 2 fontes que se conferem (D-75: RSSSF, Wikipédia ru e en). Rebaixado = clube que não está na temporada seguinte, depois de buscar o motivo (D-18; conferido em 26/12/2026 com a linha tracejada e a marca "Relegated" da RSSSF: todos os rebaixados estão na zona de queda ou perderam o desempate); em 1940 (antes da guerra) e 1991 (a última), pela marca das tabelas. Pontos: 3-2-1 em 1936 e 1937; 2-1-0 depois; em 1973, o empate vale 0 e o vencedor dos pênaltis ganha 1 (em ajuste_pontos); de 1978 a 1988, o limite de empates (8 em 1978 e 1979, 10 depois) tira o ponto dos empates além do limite (ajuste_pontos negativo, pelo adjust_points da Wikipédia, conferido com os pontos da RSSSF; na classificação rodada a rodada, o desconto entra a partir do empate além do limite). Desistentes no meio da temporada (1940, 1952, 1953, 1990): os jogos anulados ficam como n/p, fora das tabelas, quando as fontes os trazem. Temporadas com duas fases: a ordem pelos grupos de colocação da 2ª fase (D-02), com os números da 2ª fase como as tabelas publicadas os contam (D-74 A). Critério de desempate: o que reproduz a ordem publicada (confronto direto em 8, média de gols em 10, nenhum reproduz em 4, saldo de gols em 42, vitórias em 4 fases).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 132 tabelas fecham com os jogos e 4 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: nenhuma.
- Temporadas com alguma tabela divergente: 1938, 1960, 1983, 1985.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 628 | 100% | 0% | 100% | 0% | 100% | 0% | 0% | 100% | 0.0 |
| 1940s | 1084 | 100% | 0% | 100% | 0% | 54% | 0% | 0% | 100% | 0.0 |
| 1950s | 1578 | 100% | 0% | 99% | 0% | 20% | 0% | 0% | 100% | 0.0 |
| 1960s | 3322 | 100% | 0% | 100% | 0% | 69% | 0% | 0% | 100% | 0.0 |
| 1970s | 2500 | 100% | 42% | 100% | 0% | 100% | 0% | 0% | 100% | 0.0 |
| 1980s | 2796 | 100% | 23% | 100% | 0% | 100% | 0% | 0% | 100% | 0.0 |
| 1990s | 397 | 100% | 20% | 100% | 0% | 100% | 0% | 0% | 100% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1936 primavera: 7 clubes
- 1936 outono: 8 clubes
- 1937: 9 clubes
- 1938: 26 clubes
- 1939: 14 clubes
- 1940: 13 clubes
- 1945 a 1946: 12 clubes
- 1947: 13 clubes
- 1948: 14 clubes
- 1949: 18 clubes
- 1950: 19 clubes
- 1951: 15 clubes
- 1952: 14 clubes
- 1953: 11 clubes
- 1954: 13 clubes
- 1955 a 1959: 12 clubes
- 1960 a 1962: 22 clubes
- 1963: 20 clubes
- 1964 a 1965: 17 clubes
- 1966 a 1967: 19 clubes
- 1968 a 1969: 20 clubes
- 1970: 17 clubes
- 1971 a 1978: 16 clubes
- 1979 a 1985: 18 clubes
- 1986 a 1989: 16 clubes
- 1990: 13 clubes
- 1991: 16 clubes

**Pontos por vitória:**

- 1936 primavera a 1937: 3
- 1938 a 1991: 2

**Nome oficial:**

- 1936 primavera a 1940: Grupo A
- 1945 a 1949: Primeiro Grupo
- 1950 a 1969: Classe A
- 1970 a 1991: Liga Superior (Vysshaya Liga)

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1960: Primeira fase (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos)
- 1961: Primeira fase (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos)
- 1962: Primeira fase (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos)
- 1964: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1969: Primeira fase (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos)
- 1970: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 34 temporadas
- pontos, média de gols (goal average): 9 temporadas
- pontos, vitórias, confronto direto, saldo de gols: 8 temporadas
- pontos, vitórias, saldo de gols: 7 temporadas
- jogo único; empate, prorrogação e novo jogo: 2 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1936 primavera: pontuação 3-2-1 (vitória 3, empate 2, derrota 1; RSSSF: "3-2-1 point system"); a 1ª das duas temporadas de 1936; a RSSSF conta os dois títulos (1936-1 e 1936-2)
- 1936 outono: pontuação 3-2-1 (vitória 3, empate 2, derrota 1; RSSSF: "3-2-1 point system"); a 2ª das duas temporadas de 1936
- 1937: pontuação 3-2-1 (vitória 3, empate 2, derrota 1; RSSSF: "3-2-1 point system")
- 1952: o CDSA (o CSKA) saiu depois de 3 jogos e foi dissolvido depois da Olimpíada de 1952; os jogos dele foram anulados (n/p, pela Wikipédia ru; a RSSSF e a Wikipédia en não os listam)
- 1953: o MVO saiu depois de 6 jogos; os jogos dele foram anulados (n/p, pela Wikipédia ru; a RSSSF e a Wikipédia en não os listam)
- 1964: Dinamo Tbilisi e Torpedo Moscou empataram em pontos no 1º lugar e decidiram o título num jogo extra em Tashkent (4-1 na prorrogação, 18/11); Torpedo Kutaisi e Volga Gorky decidiram a permanência noutro jogo extra (4-2, 22/11), os dois na fase "Desempate"
- 1970: CSKA e Dinamo Moscou empataram em pontos no 1º lugar: 0-0 no jogo extra de 05/12 e 4-3 para o CSKA no de 06/12, em Tashkent (fase "Desempate")
- 1973: empate decidido nos pênaltis: 1 ponto para o vencedor da disputa e nenhum para o perdedor (em ajuste_pontos; RSSSF: "Drawn matches were decided by penalty shoot-outs")
- 1976 primavera: a 1ª das duas temporadas de 1976 (a primavera, de abril a junho, sem rebaixamento); a RSSSF conta os dois títulos
- 1976 outono: a 2ª das duas temporadas de 1976; o ogol não tem os jogos (fica a RSSSF com a Wikipédia)
- 1978: limite de 8 empates por clube (os empates além dele não dão ponto): Chornomorets Odesa -2; Dynamo Kyiv -1; Dynamo Moscow -2; Lokomotiv Moscow -1; Torpedo Moscow -3 (Wikipédia, adjust_points; RSSSF)
- 1979: limite de 8 empates por clube (os empates além dele não dão ponto): Ararat Yerevan -5; Chornomorets Odesa -3; Dinamo Tbilisi -4; Dynamo Moscow -1; Kairat -1; Lokomotiv Moscow -4; Pakhtakor -1; SKA Rostov-on-Don -6; Spartak Moscow -2; Torpedo Moscow -1; Zenit Saint Petersburg -1; Zorya Luhansk -3 (Wikipédia, adjust_points; RSSSF)
- 1980: limite de 10 empates por clube (os empates além dele não dão ponto): Ararat Yerevan -1; CSKA Moscow -2; Dinamo Minsk -2; Dynamo Moscow -4; Kairat -1; Torpedo Moscow -1 (Wikipédia, adjust_points; RSSSF)
- 1981: limite de 10 empates por clube (os empates além dele não dão ponto): Dinamo Minsk -3; Kairat -2; Neftçi Bakı -2; Torpedo Moscow -4 (Wikipédia, adjust_points; RSSSF)
- 1982: limite de 10 empates por clube (os empates além dele não dão ponto): Chornomorets Odesa -1; Dnipro -2; Metalist Kharkiv -1; Pakhtakor -1; Torpedo Moscow -2 (Wikipédia, adjust_points; RSSSF)
- 1983: limite de 10 empates por clube (os empates além dele não dão ponto): CSKA Moscow -2; Dynamo Moscow -1; Torpedo Kutaisi -2; Torpedo Moscow -1; Zenit Saint Petersburg -1 (Wikipédia, adjust_points; RSSSF)
- 1984: limite de 10 empates por clube (os empates além dele não dão ponto): Dinamo Minsk -3; Dynamo Kyiv -3; Žalgiris -1 (Wikipédia, adjust_points; RSSSF)
- 1985: limite de 10 empates por clube (os empates além dele não dão ponto): Ararat Yerevan -2; Dnipro -1; Kairat -3; Neftçi Bakı -1; Shakhtar Donetsk -2; Žalgiris -1 (Wikipédia, adjust_points; RSSSF)
- 1986: limite de 10 empates por clube (os empates além dele não dão ponto): Dynamo Moscow -1; Neftçi Bakı -2; Torpedo Moscow -1 (Wikipédia, adjust_points; RSSSF)
- 1987: limite de 10 empates por clube (os empates além dele não dão ponto): CSKA Moscow -1; Dynamo Moscow -1; Spartak Moscow -1; Torpedo Moscow -2 (Wikipédia, adjust_points; RSSSF)
- 1988: limite de 10 empates por clube (os empates além dele não dão ponto): Lokomotiv Moscow -2 (Wikipédia, adjust_points; RSSSF)
- 1990: Dinamo Tbilisi e Guria saíram antes do início para o campeonato da Geórgia; o Žalgiris saiu depois de 1 jogo, anulado (n/p)
- 1991: a última temporada: a URSS acabou em dezembro de 1991

## 6. Campeões, rebaixados e punições

**Títulos:**

- Dynamo Kyiv: 13
- Spartak Moscow: 12
- Dynamo Moscow: 11
- CSKA Moscow: 7
- Torpedo Moscow: 3
- Dinamo Tbilisi: 2
- Dnipro: 2
- Zorya Luhansk: 1
- Ararat Yerevan: 1
- Dinamo Minsk: 1
- Zenit Saint Petersburg: 1

**Rebaixamentos:** 101 no total; quem mais caiu: Lokomotiv Moscow (7), Dinamo Minsk (6), Krylia Sovetov Samara (5), Kairat (5), Pakhtakor (4).

**Punições em pontos:**

- nenhuma

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/urs-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1989 · Dinamo Tbilisi:** saiu antes de 1990 para o campeonato da Geórgia (RSSSF, su90.html: "Georgian teams (Dinamo Tbilisi and Guria Lanchkhuti) withdrew before the start of the tournament, when Georgian Football Federation decided to establish its own championship")
- **1961 · Admiralteyets Leningrad:** dissolvido depois da temporada; o Dinamo Leningrad ficou com a vaga (Wikipédia, nota da tabela: "Admiralteets Leningrad were disbanded after the season and they were replaced by Dynamo Leningrad"; RSSSF, su62.html: "Admiralteyets Leningrad were replaced by Dinamo Leningrad under decision of Leningrad City sports authorities")
- **1990 · Žalgiris:** saiu depois de 1 jogo de 1990, quando a Lituânia declarou a independência (RSSSF, su90.html), e jogou a Liga Báltica (Wikipédia)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1936 outono:** o CDKA, 8º e último, tem a marca de rebaixado na Wikipédia: caiu para o Grupo B, mas voltou ao Grupo A depois de 2 jogos de 1937 (Wikipédia, 1937 Soviet Top League: "After playing two games in the Group B it was decided to return CDKA Moscow back to the Group A"); está em 1937 e não conta como rebaixado
- **1981:** o Pakhtakor, 18º e último, não caiu: a federação o livrou do rebaixamento por 3 anos depois do acidente aéreo de 1979 que matou o time inteiro (RSSSF, su81.html: "Pahtakor Tashkent were given exemption from relegation for 3 years, after the plane crash of 1979")
- **1985:** Chornomorets e Neftçi, 15º e 16º, ficaram na Liga Superior pelo torneio de rebaixamento com clubes da 1ª Liga (fora do escopo; RSSSF, su85.html: "Chernomorets and Neftchi kept their places in the Supreme League")

## 8. O que não deu para coletar

- **Hora:** só de 1970 a 1990 (menos o outono de 1976 e 1980, que o ogol dá sem hora; 1991 também vem sem hora), pelo ogol, na hora local de cada cidade; de 1986 a 1988 quase todos os jogos estão sem hora no ogol.
- **Público:** o da RSSSF, que falta em várias temporadas dos anos 1940 a 1962.
- **Autores dos gols:** os da RSSSF, quando o número de autores fecha com o placar; sem cartões e árbitros.
- **Jogos dos desistentes de 1952 (CDSA) e 1953 (MVO):** só a Wikipédia ru os lista (data, mandante e placar de campo); entram como n/p, sem rodada.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Hora só de 1970 a 1990 (menos 1980), pelo ogol, na hora local de cada cidade (PE-T1): o ogol guarda a hora local no relógio de Madri (Lisboa em 1989 e 1990) e a mostra em Brasília, e o importador a passa de volta; os 3554 jogos que o ogol marca com a meia-noite ou com 00:00 ficam sem hora, e o ogol não tem a hora de 1991 nem os jogos do outono de 1976, e as edições de 1936 a 1969 vêm vazias. O público é o da RSSSF, que falta em 1940, de 1949 a 1953 e de 1955 a 1962, e em parte de 1954. Os autores dos gols são os da RSSSF (31.248 dos 31.307 gols), só quando a soma fecha com o placar; o gol de 1962 que a RSSSF dá sem autor ("? 48") fica fora do gols.csv. Não há cartões, árbitros nem estádios.
- Os jogos dos desistentes de 1952 (o CDSA, 3 jogos) e de 1953 (o MVO, 6 jogos) só estão na Wikipédia ru (seção "Аннулированные матчи", com a data, o mandante e o placar de campo): entram como n/p, sem rodada, fora das tabelas. Os 3 do CDSA somam a linha da RSSSF; os 6 do MVO somam 6-6 nos gols, como a tabela da ru, e a RSSSF dá 6-5. Os 20 jogos do Lokomotiv Tbilisi em 1940 e o do Žalgiris em 1990 também entram como n/p, com o placar de campo na observação.
- A matriz da Wikipédia de 1980 não serve de conferência: 91 placares diferentes da RSSSF, e o ogol fica do lado da RSSSF em todos. Em 1938, 1960, 1983 e 1985 uma das duas tabelas publicadas tem erro de digitação; a outra fecha com os jogos.
- Fora do escopo (decisão do Guilherme, 23/12/2026): o 1941 (abandonado pela guerra), 1942 a 1944 (não jogados), os torneios de seleções de cidades e repúblicas de 1922 a 1935, as barragens com a 1ª Liga (1960, 1961, 1985 e 1990), as divisões de baixo e a Copa.
- Datas e mandos: fica a RSSSF. De 1970 a 1991, quando o ogol e a lista de jogos da Wikipédia ru dão o mesmo dia, diferente do da RSSSF, fica o dia delas (21 jogos, 2 fontes contra 1). As outras 37 datas e os 19 mandos em que só a ru discorda ficam com a RSSSF, com a nota "a Wikipédia ru dá ...". Os mandos são 2 contra 2 (RSSSF e matriz en contra ogol e ru) ou 1 contra 1, e não houve 3ª fonte independente (os protocolos do fc-dynamo.ru e do cska-games.ru não foram consultados).

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: a RSSSF jogo a jogo, lida por rsssf_urs.py, só na seção da 1ª divisão. As páginas vêm em cp1252 até 1977 e em UTF-16 desde 1978. Ela é conferida com a matriz e a tabela da Wikipédia (trava do isr-1), e o ogol entra como 3ª fonte de 1970 a 1991, com a hora e o código do jogo. O ogol casa pelo par e pela data, e também pelo mando invertido, que ele troca em alguns jogos. Pontos: 3-2-1 em 1936 e 1937 e 2-1-0 depois. Em 1973, pontos_empate 0 e o ponto do vencedor dos pênaltis em ajuste_pontos. De 1978 a 1988, o limite de empates entra em ajuste_pontos negativo, pelo adjust_points da Wikipédia conferido com os pontos da RSSSF. A exceção é o Torpedo Kutaisi de 1983: lá fica o da RSSSF, que fecha com os jogos. Na classificação rodada a rodada, o desconto entra no empate que passa do limite.
- 1936 e 1976 viram duas edições cada. As tabelas e as matrizes do mesmo artigo da Wikipédia são separadas pela 2ª tabela. Em 1960, 1961, 1962 e 1969, a classificação segue os grupos de colocação da 2ª fase (D-02 e D-74 A). Os jogos que cada grupo leva da 1ª fase seguem a regra que reproduz o número de jogos das tabelas: nenhum em 1960; todos em 1961 e no grupo do 15º ao 20º de 1969; os jogos entre os clubes do grupo em 1962 e no grupo do 1º ao 14º de 1969. Os desempates pelo título de 1964 e 1970 e o de permanência de 1964 ficam na fase "Desempate".
- Os jogos com "Awarded" na RSSSF (1938, 1947 e 1961) e o "–:+" da matriz em 1960 (CSKA x Dinamo Kiev) ficam como W.O. sem gols, porque é assim que as tabelas os contam; os "+:-" de 1940 e 1976 também. A RSSSF repete o mando do par em 5 jogos (1939, 1940, 1953, 1965 e 1972), e neles fica o mando da matriz. Dois placares vêm da matriz, um em 1984 e outro em 1985, e o ogol confirma os dois. Não caíram: Dinamo Tbilisi em 1989 e Žalgiris em 1990 (saíram para as ligas nacionais) e Admiralteyets em 1961 (dissolvido). O CDKA de 1936 outono voltou ao Grupo A em 1937. Em 1940, os rebaixados saem pela marca da RSSSF. Em 1991 ninguém caiu, porque as tabelas não marcam rebaixados. Identidade: em 1938, o Zenit Leningrad fica separado do Stalinets, que é o Zenit de hoje.
- Parecer da revisão de 26/12/2026 (URS1-001 a 012). A ordem oficial sai de ordem.ordem_oficial: quando a Wikipédia en e a RSSSF divergem, vale a dupla que concorda com a Wikipédia ru. Isso só acontece em 1980: 8º Ararat, 9º SKA, 10º Dinamo Minsk, pela RSSSF e pela ru (URS1-003). A trava "pontos fora de ordem" fecha com --estrito. Identidade (D-230): o Volga de 1964 é "Volga Gorky" e o Spartak Tbilisi de 1950-1951 é "Spartak Tbilisi (1946)", à parte dos clubes refundados do rus-1 e do geo-1. O Dinamo Odessa de 1938-1939 continua à parte do Chornomorets (D-236 A), e o Torpedo de Gorky é "Torpedo Nizhny Novgorod". Nomes de época (D-03) pela epocas.py comum, com o CDKA, o CDSA e o CSK MO forçados à mão. Artilheiros só com 2 fontes (D-75): a lista da RSSSF pelo leitor comum, a tabela de medalhistas da ru e a página da en. Por isso 1938 fica com Goncharenko 20 (ru e en; a RSSSF dá Ponomarev 19) e 1962 com Mustygin 17 (ru e en; a RSSSF dá 4 empatados com 16). As páginas da ru usadas ficam em data/coleta/urs-1/wikipedia_ru/. Os rebaixados foram conferidos com a linha tracejada e a marca da RSSSF (rebaixados.notas_rsssf): nenhum caiu fora da zona. Nenhuma nota da RSSSF lida por fora_de_campo.ler ficou sem o resultado especial. As notas "Played in" e a do jogo anulado de 1976 estão em português.

## 10. Arquivos

- Código: `coleta/urs-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_urs.py`.
- Fontes baixadas: `data/coleta/urs-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-urs-1/`.
- Pacote: `data/coleta/urs-1/pacote/`; relatório: `docs/coleta/urs-1.md`.
- Refazer do zero: `python coleta/urs-1/baixar.py ...` (ver o docstring), `python coleta/urs-1/importar.py`, `python coleta/comum-europa/testar_carga.py urs-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

