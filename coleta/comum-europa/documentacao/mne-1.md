# Campeonato Montenegrino (`mne-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/mne-1/pacote/` e do importador `coleta/mne-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/mne-1.md`.

## 1. O que temos

- **Edições:** 20, de 2006/07 a 2025/26.
- **Jogos:** 3773; **gols:** 8821; **gols com autor:** 416 (5%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 23; **artilheiros:** 20 temporadas com artilheiro (21 linhas, com empates).
- **Classificação final:** 20 temporadas; **rodada a rodada:** 20 temporadas.
- **Tabelas publicadas guardadas para conferência:** 444 linhas, de 40 tabelas.
- **Observação da competição:** A Prva CFL de Montenegro independente, desde 2006/07. A liga da república na Iugoslávia era regional (a liga nacional da época é a iugoslava), e de 1992/93 a 2005/06 os clubes montenegrinos jogaram a liga da Sérvia e Montenegro (no Campeonato Sérvio).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero: "liga-montenegrina", competição 198): base de todos os jogos, com data e rodada, e hora quase sempre desde 2009/10 (sem hora em 2006/07 e em parte de 2007/08, 2008/09, 2010/11 e 2012/13). Ficam de fora as barragens com a 2ª divisão ("POff" e "POut", sem rodada), os 25 jogos "ANU" de 2019/20 e 2 jogos repetidos de 2025/26; calendários em `data/cache/ogol-mne-1/`;
- Wikipédia (en): a matriz de resultados (duas por artigo até 2016/17, a dos 1º e 2º turnos e a do 3º; uma com dois jogos por par desde 2017/18), para a conferência jogo a jogo; as tabelas (ordem oficial, punições, notas) e os artilheiros (a ficha do artigo e a tabela "Top goalscorers");
- RSSSF: a página de cada temporada (tablesm/monteg07.html, monteg08.html, monteg09.html e monteg2010.html a monteg2026.html): as tabelas e, em 18 das 20 (todas menos 2011/12 e 2025/26), os jogos rodada a rodada, com a data (o 3º placar na conferência, os W.O. com o motivo e o placar de campo, e os autores dos gols de 2006/07 e da 1ª rodada de 2007/08); a lista de campeões (montegchamp.html) e a de artilheiros (montegtops.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1), e o voto da RSSSF é o jogo da mesma rodada (na liga de três turnos, o par tem dois jogos com o mesmo mando); o jogo do ogol diferente da RSSSF da mesma rodada e da matriz, que concordam, fica como elas se a tabela não piora. W.O. das rodadas da RSSSF ("awd"): o jogo do ogol do mesmo par e da mesma rodada fica com o placar dado, marcado como decidido fora de campo, com o motivo e o placar de campo na observação. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (o Čelik, que desistiu em 2014, não caiu). Pontos: 3 por vitória. A hora é a que o ogol dá, sem converter o fuso.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 14 tabelas, confronto direto em 6, número de vitórias em 0).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 35 tabelas fecham com os jogos e 5 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 2008/09.
- Temporadas com alguma tabela divergente: 2006/07, 2008/09, 2012/13, 2024/25.
- Temporadas com número de jogos diferente do turno e returno completo: 2024/25 (180 de 179).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000s | 792 | 100% | 47% | 100% | 0% | 0% | 0% | 0% | 23% | 0.0 |
| 2010s | 1901 | 100% | 92% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1080 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2006/07 a 2016/17: 12 clubes
- 2017/18 a 2025/26: 10 clubes

**Pontos por vitória:**

- 2006/07 a 2025/26: 3

**Nome oficial:**

- 2006/07 a 2025/26: Prva crnogorska fudbalska liga

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- nenhuma

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 14 temporadas
- pontos, confronto direto, saldo de gols: 6 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 2006/07: pontos oficiais: Zeta, 78 (1 ponto a menos por não ter jogado a 4ª rodada, o W.O. com o Budućnost (RSSSF, monteg07.html: "Zeta 1 point deducted for not playing in round 4"); a tabela da Wikipédia dá 79, sem a punição)
- 2007/08: punições: Sutjeska Nikšić -3 pontos
- 2008/09: punições: Zeta -10 pontos
- 2009/10: punições: Mornar -1 pontos
- 2011/12: punições: Berane -1 pontos
- 2012/13: punições: Mogren -1 pontos
- 2013/14: punições: Grbalj -3 pontos; Mogren -3 pontos
- 2016/17: punições: Zeta -6 pontos; Lovćen -3 pontos
- 2020/21: punições: Zeta -1 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Budućnost Podgorica: 7
- Sutjeska Nikšić: 6
- Mogren: 2
- Rudar Pljevlja: 2
- Zeta: 1
- OFK Titograd: 1
- Dečić: 1

**Rebaixamentos:** 35 no total; quem mais caiu: Jedinstvo Bijelo Polje (5), Berane (4), Bokelj (3), Kom (3), Mornar (3).

**Punições em pontos:**

- 2007/08: Sutjeska Nikšić -3
- 2008/09: Zeta -10
- 2009/10: Mornar -1
- 2011/12: Berane -1
- 2012/13: Mogren -1
- 2013/14: Grbalj -3
- 2013/14: Mogren -3
- 2016/17: Zeta -6
- 2016/17: Lovćen -3
- 2020/21: Zeta -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mne-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2013/14 · Čelik Nikšić:** 3º colocado, desistiu antes de 2014/15 por problemas financeiros, e o Mornar, que tinha perdido a barragem, ficou com a vaga (RSSSF, monteg2014.html: "as Čelik (Nikšić) withdrew before the 2014/15 season for financial reasons, Mornar remained at the top level"; Wikipédia: "Mornar were saved from the relegation due to the withdrawal of Čelik"); desistência não é queda em campo (D-18)

### Rebaixamentos fora de campo e casos especiais (observação da edição) (`FORA_DE_CAMPO`)

- re.compile('(?i)rated with|awarded|walk ?over|forfeit|technical|not (?:to )?conduct|interrupted|abandon|expell?ed|fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive)|would not travel|refused', re.IGNORECASE)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **2006/07:** a tabela da RSSSF dá ao Zeta 78 pontos (1 a menos pelo W.O. da 4ª rodada: "Zeta 1 point deducted for not playing in round 4") e a da Wikipédia 79, sem a punição; a classificação fica com os 78 (PONTOS_OFICIAIS), e a conferência da RSSSF diverge só nesse ponto (ela compara com o ajuste da tabela da Wikipédia, zero) / dois jogos ficam sem os autores dos gols, que a RSSSF escreve com erro (Petrovac 3-2 Jedinstvo, "Vukotić 69. 89"; Zeta 2-1 Berane, com três grupos de autores)
- **2008/09:** as duas tabelas publicadas não concordam entre si nos gols de 7 clubes, e cada uma concorda com uma parte dos jogos: a da Wikipédia com a matriz dela em Petrovac x Rudar (2-0) e Dečić x Kom (2-1), onde o ogol e as rodadas da RSSSF dão 2-1 e 3-2 (e a tabela da RSSSF fecha com eles); a da RSSSF com as rodadas dela em Zeta x Lovćen (2-1, como a matriz) e Jedinstvo x Lovćen (0-2), onde o ogol dá 2-0 e 0-1 (e a tabela da Wikipédia fecha com ele). Ficam os placares do ogol, que têm sempre uma das outras fontes a favor; sem 4ª fonte jogo a jogo. A tabela da RSSSF dá ao Zeta 46 pontos, sem os 10 a menos da Wikipédia (que cita as duas punições): fica a punição
- **2012/13:** a tabela da Wikipédia dá ao Budućnost 57-38 e ao Lovćen 36-52; os jogos (o ogol, com dois placares do Lovćen corrigidos pela RSSSF e pela matriz da Wikipédia, que concordam) dão 56-39 e 38-51, e a tabela da RSSSF fecha com eles
- **2024/25:** o Budućnost x Dečić da 36ª rodada (24/05/2025) foi interrompido aos 52 minutos, com 0-0, pelo mau comportamento da torcida da casa, e dado 0-3 ao Dečić (RSSSF, monteg2025.html: "awarded 0-3; abandoned at 0-0 in 52' due to misbehaviour home fans"); a tabela da RSSSF conta o 0-3 e fecha com os jogos; a da Wikipédia dá 35 jogos aos dois, sem esse jogo (por isso os 179 jogos esperados por ela)

## 8. O que não deu para coletar

- **Autores dos gols:** a RSSSF só os tem em 2006/07 (quase todos) e na 1ª rodada de 2007/08; a Wikipédia, só nas barragens (fora do escopo); a ESPN e o football-data não têm a liga. Sem cartões.
- **Rodadas da RSSSF de 2011/12 e 2025/26:** ela só tem a tabela final; a conferência jogo a jogo é só com a matriz da Wikipédia.
- **Hora:** o ogol não a dá em 2006/07 e em parte de 2007/08 a 2012/13.
- **Árbitro, estádio e público:** não procurados (a Wikipédia tem o público só por clube, em poucas temporadas).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Os autores dos gols só existem em 2006/07 (403 dos 414 gols; 2 jogos em que a RSSSF escreve os autores com erro ficaram sem eles) e na 1ª rodada de 2007/08 (13 gols). Não há cartões: a ESPN e o football-data não têm a liga, e a Wikipédia só traz autores nas barragens, que ficaram fora do escopo. Falta a hora em 2006/07 e em parte das temporadas de 2007/08 a 2012/13, porque o ogol não a dá.
- Em 2011/12 e 2025/26 a RSSSF só tem a tabela final, então os jogos foram conferidos só com a matriz da Wikipédia. Em 2008/09 as duas tabelas publicadas não concordam entre si nos gols de 7 clubes, e cada uma fecha com uma parte dos jogos; ficaram os placares do ogol, sem uma 4ª fonte jogo a jogo para desempatar. Em 2006/07, 2012/13 e 2024/25 uma das tabelas diverge e a outra fecha com os jogos: a Wikipédia não tem a punição do Zeta, erra gols do Budućnost e do Lovćen e não conta o W.O. de 2025.
- Ficaram fora do escopo, por decisão do Guilherme em 23/12/2026: as ligas regionais e da república na Iugoslávia (1922 a 2005/06), a fase na Sérvia e Montenegro (que está no srb-1), as barragens com a 2ª divisão e 2026/27.

**Com o agente de revisão:** decisões da coleta que ele confere.

- A base é o ogol em todas as temporadas, conferido com a matriz da Wikipédia pela trava do isr-1. O voto da RSSSF conta só para o jogo da mesma rodada, porque na liga de três turnos o mesmo par tem dois jogos com o mesmo mando. A RSSSF entra rodada a rodada em 18 das 20 temporadas. Vitória vale 3 pontos. Até 2016/17 são 12 clubes em três turnos; desde 2017/18, 10 em quatro. 2019/20 foi abandonada depois da 31ª rodada, com o Budućnost campeão e a queda do Grbalj e do Kom, que a RSSSF e a Wikipédia registram.
- Os W.O. vêm das rodadas da RSSSF (wo_rsssf): 10 jogos ficam com o placar dado, o motivo e o placar de campo. Um exemplo é o Budućnost x Dečić de 2024/25, que o ogol dá 0-0 e fica 0-3. Correções no ogol: o Kom x Petrovac de 2007/08 (o W.O. foi revogado e o jogo, disputado em 28/11/2007, terminou 1-0); os 2 jogos "SUSP" de 2017/18, com o placar da RSSSF e da matriz; a data do Sutjeska x OFK Titograd de 2018/19; e 2 jogos repetidos de 2025/26, que saíram. As barragens ("POff" e "POut") ficam de fora. O Zeta fica com 78 pontos em 2006/07, como na RSSSF. O Čelik não caiu em 2013/14: desistiu.
- Identidade 1 (23/12/2026): 23 clubes, um por artigo da Wikipédia. O OFK Titograd mantém a sigla e tem "Mladost Podgorica" como nome da época de 2006/07 a 2017/18. Os três Mladost de Podgorica ficam separados pelo código do ogol. O "Arsenal" das tabelas virou "Arsenal Tivat". Budućnost Podgorica, Sutjeska Nikšić, Zeta, Mogren, Kom, Rudar Pljevlja e Jedinstvo Bijelo Polje usam as chaves do clubes_srb.py.

## 10. Arquivos

- Código: `coleta/mne-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_mne.py`.
- Fontes baixadas: `data/coleta/mne-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-mne-1/`.
- Pacote: `data/coleta/mne-1/pacote/`; relatório: `docs/coleta/mne-1.md`.
- Refazer do zero: `python coleta/mne-1/baixar.py ...` (ver o docstring), `python coleta/mne-1/importar.py`, `python coleta/comum-europa/testar_carga.py mne-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

