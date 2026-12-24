# Campeonato Russo (`rus-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/rus-1/pacote/` e do importador `coleta/rus-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/rus-1.md`.

## 1. O que temos

- **Edições:** 34, de 1992 a 2025/26.
- **Jogos:** 8516; **gols:** 21311; **gols com autor:** 11467 (54%); **cartões:** 21321; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 53; **artilheiros:** 33 temporadas com artilheiro (37 linhas, com empates).
- **Classificação final:** 34 temporadas; **rodada a rodada:** 33 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1180 linhas, de 68 tabelas.
- **Observação da competição:** A liga da Rússia depois da URSS, desde 1992: a Top Liga (1992 a 1997), a Top Divisão (1998 a 2001) e a Premier Liga (desde 2002). Ano civil até 2010; 2011/12, de 18 meses, fez a passagem para o outono-primavera.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-russa"): base dos jogos em todas as edições, com data, rodada e, desde 2004, hora (no horário de Brasília; em 2004, quase toda a meia-noite que ele põe quando não tem a hora); calendários em `data/cache/ogol-rus-1/`;
- Wikipédia (en): a matriz de resultados (conferência jogo a jogo; em 1992, a base dos jogos, com as datas do ogol) e as tabelas (ordem oficial, punições, notas);
- RSSSF: a página de cada temporada (tablesr/rus92.html a rus09.html, rus2010.html, rus2012.html = 2011/12 a rus2026.html, em UTF-16): as tabelas, os jogos rodada a rodada (voto na conferência do ogol; a rodada certa dos grupos finais de 2011/12; a data dos jogos remarcados até 2006, que o ogol deixa no dia da rodada; as notas dos resultados dados fora de campo), a lista de campeões (ruschamp.html) e a de artilheiros (rustops.html);
- ESPN ("rus.1", um dia por consulta): autores dos gols, cartões, estádio e público, desde 2007.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Resultado dado fora de campo (nota da RSSSF): fica o placar técnico, com o de campo na observação. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo. Pontos: 2 por vitória até 1994, 3 desde 1995. Datas: até 2006, a da RSSSF quando fica a 2 dias ou mais da do ogol (o jogo remarcado); desde 2007, a ESPN desempata. Hora: a de Moscou (a da ESPN ou a do ogol convertida do horário de Brasília).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 13 tabelas, confronto direto em 17, número de vitórias em 9).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 73 tabelas fecham com os jogos e 5 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: nenhuma.
- Temporadas com alguma tabela divergente: 1995, 2005, 2006, 2011/12, 2018/19.
- Temporadas com número de jogos diferente do turno e returno completo: 2005 (240 de 235).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 2163 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2401 | 100% | 52% | 100% | 30% | 29% | 0% | 0% | 30% | 1.4 |
| 2010s | 2512 | 100% | 100% | 100% | 99% | 74% | 0% | 0% | 98% | 4.4 |
| 2020s | 1440 | 100% | 100% | 100% | 100% | 97% | 0% | 0% | 99% | 4.8 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 20 clubes
- 1993: 18 clubes
- 1994 a 1995: 16 clubes
- 1996 a 1997: 18 clubes
- 1998 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1992 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1992 a 1997: Top Liga
- 1998 a 2001: Top Divisão
- 2002 a 2025/26: Premier Liga

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1992: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1996: Liga (liga, pontos_corridos); Desempate da final (mata_mata, jogo_unico)
- 2002: Liga (liga, pontos_corridos); Desempate da final (mata_mata, jogo_unico)
- 2011/12: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, confronto direto, saldo de gols: 16 temporadas
- pontos, saldo de gols, gols marcados: 9 temporadas
- pontos, número de vitórias, saldo de gols: 9 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 3 temporadas
- jogo único; empate, jogo extra: 2 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1997: punições: KAMAZ Naberezhnye Chelny -6 pontos
- 2005: punições: Akhmat Grozny -6 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Zenit Saint Petersburg: 11
- Spartak Moscow: 10
- CSKA Moscow: 6
- Lokomotiv Moscow: 3
- Rubin Kazan: 2
- Spartak Vladikavkaz: 1
- Krasnodar: 1

**Rebaixamentos:** 79 no total; quem mais caiu: Kuban Krasnodar (5), Fakel Voronezh (4), Shinnik Yaroslavl (4), Tyumen (3), Anzhi Makhachkala (3).

**Punições em pontos:**

- 1997: KAMAZ Naberezhnye Chelny -6
- 2005: Akhmat Grozny -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/rus-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2010 · Saturn Ramenskoye:** desistiu da liga por dívidas em 31/12/2010 e foi excluído e dissolvido em 25/01/2011; o Krasnodar entrou no lugar (RSSSF, rus2012.html: "Saturn were excluded and dissolved, and FK Krasnodar were admitted instead")
- **2003 · Torpedo-ZIL Moscow:** 14º, fora da zona de rebaixamento: em 2004 o clube, então Torpedo-Metallurg, virou a base do FC Moscow, que ficou com a vaga (RSSSF, rus04.html: "the creation of FK Moskva on the basis of Torpedo-Metallurg ... The name change became official on May 28"; a Wikipédia tem um artigo para cada um)
- **2009 · FC Moscow:** 6º: desistiu em 17/02/2010, quando o Norilsk Nickel cortou o dinheiro, e o Alania ficou com a vaga (RSSSF, rus2010.html: "FK Moskva have withdrawn ... Their place was given to the First Division 2009 third runners-up Alania Vladikavkaz")
- **2017/18 · Amkar Perm:** ficou sem a licença da Premier Liga e da 2ª divisão, por dívidas, e saiu da liga (RSSSF, rus2019.html: "Amcar Perm was denied both RFPL and FNL licences ... Thus, Anji Makhachkala are saved from relegation")
- **2024/25 · Khimki:** ficou sem a licença da Premier Liga e foi para a 2ª divisão (RSSSF, rus2026.html: "FC Hímki were denied the RPL license and relegated to First League")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1993:** Luch Vladivostok e Okean Nakhodka (15º e 16º) caíram no torneio por 3 vagas com clubes da 2ª divisão, que o Krylia Sovetov (14º) passou (RSSSF, rus93.html: "Tournament for 3 places in the Supreme League'94", fora do escopo); a marca da Wikipédia só traz os dois últimos
- **1995:** a tabela da RSSSF dá ao Lokomotiv Nizhny Novgorod 5 vitórias e 14 derrotas com 29 pontos, que são 6 vitórias e 13 derrotas (6 x 3 + 11): erro de digitação dela; a da Wikipédia fecha com os jogos
- **2005:** a tabela da Wikipédia dá ao Dynamo Moscow 20 jogos e 6 derrotas (são 30 e 16): erro de digitação; a da RSSSF fecha com os jogos (daí os 235 jogos esperados pela tabela da Wikipédia)
- **2006:** Rubin x Spartak Nalchik: a tabela da Wikipédia dá ao Rubin uma vitória e 2 gols a mais e ao Spartak Nalchik o contrário; o ogol, a matriz da Wikipédia e a RSSSF dão Spartak Nalchik 3-1 Rubin e Rubin 0-0 Spartak Nalchik, e a tabela da RSSSF fecha com os jogos
- **2011/12:** Spartak Moscow: a tabela da Wikipédia dá 69-47 gols; os jogos e a tabela da RSSSF dão 68-48
- **2017/18:** Tosno (15º) caiu em campo; a Wikipédia só marca o SKA-Khabarovsk (o Tosno também ficou sem a licença)
- **2018/19:** Akhmat Grozny: a tabela da Wikipédia dá 29 gols marcados; os jogos e a tabela da RSSSF dão 28
- **2020/21:** Tambov (16º, o último) caiu em campo e foi dissolvido em maio de 2021 (a Wikipédia o marca como dissolvido, "D")

## 8. O que não deu para coletar

- **Hora antes de 2005:** o ogol não a tem antes de 2004 e, em 2004, só em 39 jogos (nos outros 201, a meia-noite que ele põe quando não tem a hora, que fica fora); a RSSSF só dá a data.
- **Autores dos gols e cartões antes de 2007:** a ESPN não tem a liga; a RSSSF traz os autores com o minuto em todas as rodadas desde 1992 (fonte possível para depois, com um leitor próprio).
- **Árbitro e escalações:** fora do pacote (a RSSSF os traz desde 2010).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem hora antes de 2005: o ogol não a tem antes de 2004 e, em 2004, só em 39 jogos (nos outros 201 ele dá a meia-noite do dia vista de Brasília, a hora que põe quando não tem a hora, e o jogo fica sem hora); a RSSSF só dá a data. Sem autores dos gols e sem cartões antes de 2007: a ESPN não tem a liga. A RSSSF traz os autores com o minuto em todas as rodadas desde 1992, fonte possível para depois, com um leitor próprio.
- Datas até 2006: 314 jogos têm a data do ogol a um dia da data da RSSSF e ficam com a do ogol, porque não há 3ª fonte. Com 2 dias ou mais de diferença, fica a da RSSSF (179 jogos remarcados). Tabelas: 5 têm erro de digitação (RSSSF em 1995; Wikipédia em 2005, 2006, 2011/12 e 2018/19), e a outra tabela fecha com os jogos.
- Fora do escopo (decisão do Guilherme, 22/12/2026): a liga soviética (1936 a 1991, competição à parte), as barragens com a 2ª divisão, o torneio por 3 vagas de 1993 e 2026/27.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol ("liga-russa") em todas as edições, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF como voto. O leitor `rodadas_rsssf` lê a página UTF-16, para no detalhe dos jogos e nas divisões de baixo e aceita os diacríticos desde 2024/25. Em 1992 a base é a matriz, com as datas do ogol e as rodadas da RSSSF (`casar_rsssf`). Pontos: 2 por vitória até 1994 e 3 desde 1995.
- Formatos: em 1992, dois grupos e depois os grupos finais, que levam só os jogos com os do mesmo grupo (`LEVA_SO_DO_GRUPO`). Em 2011/12, os grupos finais ficam nas rodadas 31 a 44, pela rodada da RSSSF (`RODADA_RSSSF`). Os desempates pelo título de 1996 e 2002 ficam na fase "Desempate da final". Os 17 resultados dados fora de campo ficam com o placar técnico e o de campo na observação (`awd_rsssf`).
- Correções do ogol: 6 jogos com o mando trocado (2009, 2010, 2011/12, 2014/15 e 2018/19, em `CORRIGE_MANDO`), o "WO" de 2005, que foi jogado (3-1), 179 datas de jogos remarcados até 2006, pela RSSSF, e 9 desde 2007, pela RSSSF com a ESPN. A hora fica a de Moscou: a da ESPN (UTC) ou a do ogol, que vem no horário de Brasília, convertida pelo fuso.py; a meia-noite que o ogol põe quando não tem a hora (19:00 a 22:00 de Brasília) fica sem hora. Não caíram: Torpedo-ZIL em 2003, FC Moscow em 2009, Saturn em 2010, Amkar em 2017/18 e Khimki em 2024/25.

## 10. Arquivos

- Código: `coleta/rus-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_rus.py`.
- Fontes baixadas: `data/coleta/rus-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-rus-1/`.
- Pacote: `data/coleta/rus-1/pacote/`; relatório: `docs/coleta/rus-1.md`.
- Refazer do zero: `python coleta/rus-1/baixar.py ...` (ver o docstring), `python coleta/rus-1/importar.py`, `python coleta/comum-europa/testar_carga.py rus-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

