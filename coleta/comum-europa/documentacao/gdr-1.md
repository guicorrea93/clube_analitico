# Campeonato da Alemanha Oriental (`gdr-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/gdr-1/pacote/` e do importador `coleta/gdr-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/gdr-1.md`.

## 1. O que temos

- **Edições:** 44, de 1948 a 1990/91.
- **Jogos:** 8067; **gols:** 24287; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 52; **artilheiros:** 42 temporadas com artilheiro (44 linhas, com empates).
- **Classificação final:** 44 temporadas; **rodada a rodada:** 42 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1199 linhas, de 84 tabelas.
- **Observação da competição:** Campeonato da zona soviética (1948 e 1949, mata-mata) e DDR-Oberliga (1949/50 a 1990/91; a última temporada, já depois da reunificação, como NOFV-Oberliga). Ano civil de 1956 a 1960, depois da rodada de transição de 1955. A federação alemã (DFB) não conta esses títulos como alemães: competição à parte.

## 2. Fontes e regras

**Fontes:**

- RSSSF (Andreas Werner e outros): página de cada temporada, com rodada, data e placar de cada jogo e a tabela final; lista de campeões e de artilheiros;
- Wikipédia (en): tabela e matriz de resultados de cada temporada (conferência) e as fichas dos jogos de 1948 e 1949;
- ogol ("Liga da Rep. Democrática Alemã"): jogos só de 1984/85 a 1990/91, com rodada e placar e sem data; servem só para os nomes dos clubes no ogol (`nomes_fonte` do `clubes.csv`, de onde saem os escudos; CL4-036) e conferem os jogos da RSSSF. Antes de 1984/85 o ogol só traz o campeão de cada edição.

**Regras da importação:** 2 pontos por vitória. Jogo dado fora de campo: vitória e 2 pontos para um lado, gols 0:0 (como a RSSSF), marcado `awd`; o W.O. que só a nota da RSSSF diz ("awarded; abandoned ...", 1990/91 Chemie Leipzig 0:2 Carl Zeiss Jena) também (fora_de_campo.py, parecer de 26/12/2026). Nomes de época (D-03): o nome da tabela da Wikipédia em cada temporada, pela regra comum (epocas.py), sem contar a sigla da RDA (BSG, SC, ZSG...), vai no `nomes_fonte` como `epoca:`. Cada tabela publicada é comparada com a calculada dos jogos; a ordem da classificação final é a da tabela da RSSSF (sem ela, a da Wikipédia).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo de gols em 40, média de gols em 1, confronto direto em 1).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 66 tabelas fecham com os jogos e 18 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1948, 1949, 1949/50, 1961/62, 1973/74.
- Temporadas com alguma tabela divergente: 1949/50, 1950/51, 1951/52, 1953/54, 1956, 1958, 1961/62, 1962/63, 1963/64, 1966/67, 1967/68, 1968/69, 1973/74, 1974/75, 1990/91.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1940s | 199 | 9% | 0% | 91% | 8% | 8% | 0% | 0% | 0% | 0.0 |
| 1950s | 2133 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1911 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 1820 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 1822 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 182 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1948 a 1949: 10 clubes
- 1949/50: 14 clubes
- 1950/51: 18 clubes
- 1951/52: 19 clubes
- 1952/53: 17 clubes
- 1953/54: 15 clubes
- 1954/55 a 1990/91: 14 clubes

**Pontos por vitória:**

- 1948 a 1990/91: 2

**Nome oficial:**

- 1948 a 1949: Ostzonenmeisterschaft
- 1949/50 a 1989/90: DDR-Oberliga
- 1990/91: NOFV-Oberliga

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1948: Eliminatória (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico)
- 1949: Eliminatória (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico)
- 1949/50: Liga (liga, pontos_corridos); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1950/51: Liga (liga, pontos_corridos); Desempate do título (mata_mata, jogo_unico)
- 1952/53: Liga (liga, pontos_corridos); Desempate do título (mata_mata, jogo_unico)
- 1983/84: Liga (liga, pontos_corridos); Desempate do rebaixamento (mata_mata, ida_volta)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols pró: 40 temporadas
- resultado: 6 temporadas
- jogos-desempate, fora da tabela: 4 temporadas
- pontos, média de gols: 1 temporadas
- pontos, confronto direto, saldo de gols: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1955: rodada de transição (Übergangsrunde) no segundo semestre de 1955, para passar ao ano civil; o primeiro colocado (Wismut Karl-Marx-Stadt) não é contado como campeão

## 6. Campeões, rebaixados e punições

**Títulos:**

- BFC Dynamo: 10
- Dynamo Dresden: 8
- Vorwärts Frankfurt/Oder: 6
- Erzgebirge Aue: 3
- Carl Zeiss Jena: 3
- 1. FC Magdeburg: 3
- FSV Zwickau: 2
- Hallescher FC: 2
- Chemie Leipzig: 2
- Rot-Weiß Erfurt: 2
- Chemnitzer FC: 1
- Hansa Rostock: 1
- Sem campeão: 1955

**Rebaixamentos:** 85 no total; quem mais caiu: Union Berlin (6), Lokomotive Stendal (5), Hallescher FC (5), Hansa Rostock (5), Chemie Leipzig (5).

**Punições em pontos:**

- nenhuma

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/gdr-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1949/50 · SG Friedrichstadt:** não caiu: o clube foi dissolvido depois da temporada (GDR1-007)
- **1949/50 · Franz Mehring Marga:** não caiu: a BSG "Franz Mehring" Marga passou a se chamar BSG Aktivist Brieske-Ost em 1950 e jogou a Oberliga de 1950/51 (Wikipédia de, "FSV Glückauf Brieske-Senftenberg": "1949 ... in Betriebssportgemeinschaft (BSG) 'Franz Mehring' Marga und ab 1950 BSG Aktivist Brieske-Ost umbenannt"); no cadastro são dois clubes (pergunta ao Guilherme)

### Punições que nenhuma tabela usada traz (`PUNICOES`)

- **1967/68 · Vorwärts Frankfurt/Oder:** Wikipédia alemã, DDR-Fußball-Oberliga 1967/68: "Abzug 2"

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **1949/50 · Rot-Weiß Erfurt · Lokomotive Stendal:** [m] empate de 0-0 em campo; vitória dada ao Erfurt (a Wikipédia alemã conta 15 vitórias do Erfurt e 14 derrotas do Stendal)
- **1953/54 · Chemie Leipzig · Stahl Thale:** [v] empate de 0-0 em campo; vitória dada ao Stahl Thale (a Wikipédia alemã conta 4 vitórias do Thale e 8 derrotas do Chemie)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1951/52:** a tabela final da RSSSF de 1951/52 não traz o 3º, o 4º e o 5º colocados: a ordem e a conferência ficam com a tabela da Wikipédia

### Edições sem título oficial (`SEM_TITULO`)

- **1955:** rodada de transição (Übergangsrunde) no segundo semestre de 1955, para passar ao ano civil; o primeiro colocado (Wismut Karl-Marx-Stadt) não é contado como campeão

## 8. O que não deu para coletar

- Autores dos gols, público e estádio dos jogos da Oberliga (a RSSSF traz só o placar).
- A primeira fase (campeonatos estaduais) de 1948 e 1949.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Autores dos gols, público e estádio dos jogos da Oberliga: a RSSSF traz só o placar; fonte possível: as fichas do weltfussball.de ou o arquivo do jornal Neues Deutschland, jogo a jogo.
- 1948 e 1949: só a fase final (mata-mata entre os campeões estaduais); os campeonatos estaduais ficam de fora.
- Punições de pontos (1961/62 Erzgebirge Aue, 1967/68 Vorwärts Frankfurt/Oder, 1973/74 Stahl Riesa): só quando a RSSSF e a Wikipédia concordam, ou com a fonte em PUNICOES (GDR1-002); o motivo de cada uma não está nas fontes.
- Datas: 1949/50 sem datas (a RSSSF não dá) e a rodada 16 de 1971/72 sem a linha de data; as outras rodadas pela linha de data da RSSSF, nunca com a data da rodada anterior (GDR1-001).
- Jogos extras fora da tabela (GDR1-003): desempates de 1949/50 (12º lugar), 1950/51 e 1952/53 (título) e o play-off do rebaixamento de 1983/84 (sem data na RSSSF).
- Escudos (CL4-036): o ogol tem a liga ("Liga da Rep. Democrática Alemã", /competicao/liga-da-rep-democratica-alema/1662), mas só com os jogos de 1984/85 a 1990/91, sem data. Os nomes do ogol de 20 dos 52 clubes estão em nomes_fonte e os calendários em data/cache/ogol-gdr-1/. Os 32 clubes que só jogaram antes de 1984/85 precisam de outra fonte de escudo (páginas da Wikipédia no baixar_escudos.py do agente 1).

**Com o agente de revisão:** decisões da coleta que ele confere.

- Identidade dos clubes (coleta/comum-europa/clubes_gdr.py), sobretudo Chemie Leipzig, e o título de 1952/53 (Dynamo Dresden, como a RSSSF); as 19 tabelas que diferem dos jogos.
- Decisões de 04/12/2026: mudança de cidade imposta pelo regime = o mesmo clube (D-29 a e c: Empor Lauter/Hansa Rostock, Vorwärts Leipzig/Berlim/Frankfurt); SG Planitz e Planitzer SC no FSV Zwickau (D-64 e); Waggonbau/Motor Dessau no Dessau 05, e o SG Friedrichstadt à parte do Dresdner SC (D-64 f); o SC Lokomotive Leipzig (1954-1963) no VfB Leipzig, e não no Chemie Leipzig, como a Wikipédia en (D-64 g; a alemã liga ao Chemie).
- D-228 (intervalo de datas): nenhum caso. Todas as linhas de data das páginas da RSSSF são de um dia só, e cada "ROUND" zera a data (GDR1-001), sem herdar a da rodada anterior.
- Nomes de época (D-03, item 6 do parecer de 26/12/2026): o nome da tabela da Wikipédia em cada temporada vira "epoca:" pela regra comum (epocas.py), sem contar a sigla da RDA (BSG, SC, ZSG, ASK...). São 52 faixas em 24 clubes (SC Aufbau Magdeburg, ZSG Horch Zwickau, FC Karl-Marx-Stadt...); "Berliner FC Dynamo" fica de fora (é o BFC por extenso).
- Parecer de 26/12/2026: o W.O. que só a nota da RSSSF diz (1990/91 Chemie Leipzig 0:2 Carl Zeiss Jena, "awarded; abandoned due riots at 83' (0:1)") fica awd, com "em campo 0-1". Rebaixados (D-18): o Franz Mehring Marga de 1949/50 (6º) não caiu, porque passou a se chamar Aktivist Brieske-Ost em 1950 (Wikipédia de). O cadastro ainda tem os dois nomes à parte.

## 10. Arquivos

- Código: `coleta/gdr-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_gdr.py`.
- Fontes baixadas: `data/coleta/gdr-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-gdr-1/`.
- Pacote: `data/coleta/gdr-1/pacote/`; relatório: `docs/coleta/gdr-1.md`.
- Refazer do zero: `python coleta/gdr-1/baixar.py ...` (ver o docstring), `python coleta/gdr-1/importar.py`, `python coleta/comum-europa/testar_carga.py gdr-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

