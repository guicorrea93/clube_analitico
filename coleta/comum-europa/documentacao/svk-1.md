# Campeonato Eslovaco (`svk-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/svk-1/pacote/` e do importador `coleta/svk-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/svk-1.md`.

## 1. O que temos

- **Edições:** 33, de 1993/94 a 2025/26.
- **Jogos:** 6464; **gols:** 17000; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 33; **artilheiros:** 33 temporadas com artilheiro (39 linhas, com empates).
- **Classificação final:** 33 temporadas; **rodada a rodada:** 24 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1090 linhas, de 66 tabelas.
- **Observação da competição:** A liga da Eslováquia independente, desde 1993/94. Não inclui a liga do Estado eslovaco da Segunda Guerra (1939/40 a 1943/44) nem os anos na liga tchecoslovaca (1945 a 1993, no Campeonato Tchecoslovaco).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-eslovaca"): base dos jogos desde 2002/03, com data, hora (no horário de Brasília; no pacote, a hora local da Eslováquia) e rodada (as edições de antes vêm vazias); calendários em `data/cache/ogol-svk-1/`;
- Wikipédia (en): matriz de resultados (base dos jogos de 1993/94 a 2001/02, sem datas; depois, conferência jogo a jogo) e tabelas (ordem oficial, punições, notas);
- RSSSF: a página de cada temporada (tabless/slowYY.html; a tabela, conferida com a da Wikipédia), a lista de campeões (slowchamp.html) e a de artilheiros (slowtops.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência e dissolução viram "não caiu").

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 47 tabelas, confronto direto em 11, número de vitórias em 0).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 102 tabelas fecham com os jogos e 13 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1997/98, 1999/00.
- Temporadas com alguma tabela divergente: 1993/94, 1994/95, 1995/96, 1997/98, 1999/00, 2005/06, 2006/07.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 1536 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 1862 | 81% | 55% | 81% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 1902 | 100% | 97% | 92% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1164 | 100% | 100% | 73% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1993/94 a 1995/96: 12 clubes
- 1996/97 a 1999/00: 16 clubes
- 2000/01 a 2005/06: 10 clubes
- 2006/07 a 2015/16: 12 clubes
- 2016/17: 11 clubes
- 2017/18 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1993/94 a 2010/11: Superliga
- 2011/12 a 2025/26: I. liga (Niké liga)

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1993/94: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1994/95: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1995/96: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2006/07: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2017/18: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2018/19: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2019/20: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2020/21: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2021/22: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2022/23: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2023/24: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2024/25: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2025/26: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 26 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 21 temporadas
- pontos, confronto direto, saldo de gols: 7 temporadas
- jogo único; empate, jogo extra: 5 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 4 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1999/00: pontos oficiais (punição que a tabela da Wikipédia não traz): Futura Humenné, 34 (3 pontos a menos (RSSSF, slow00.html: "HFC Humenné 3 points deducted"; a ordem da tabela da Wikipédia, sem a punição, já o põe abaixo do Dubnica))
- 2012/13: punições: Nitra -3 pontos
- 2013/14: punições: DAC Dunajská Streda -6 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Slovan Bratislava: 16
- Žilina: 7
- VSS Košice: 2
- Inter Bratislava: 2
- Petržalka: 2
- AS Trenčín: 2
- Ružomberok: 1
- Spartak Trnava: 1

**Rebaixamentos:** 39 no total; quem mais caiu: Nitra (5), Tatran Prešov (4), Spartak Dubnica (3), DAC Dunajská Streda (3), Dukla Banská Bystrica (3).

**Punições em pontos:**

- 2012/13: Nitra -3
- 2013/14: DAC Dunajská Streda -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/svk-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2007/08 · Senec:** fundiu-se com o DAC Dunajská Streda, que ficou com a vaga dele na Superliga de 2008/09 (Wikipédia: "merged with FC Senec and took their place in Superliga")
- **2014/15 · VSS Košice:** licença negada para 2015/16, 6º colocado (RSSSF, slow2015.html: "Denied License"; "as MFK Košice did not obtain a first level license for 2015/16, ŽP Šport Podbrezová remain at the top level")
- **2021/22 · Sereď:** licença negada para 2022/23, 5º colocado (RSSSF, slow2022.html: "Sereď were denied a license for the 2022/23 season")
- **2021/22 · Senica:** licença negada para 2022/23, 10º colocado, fora da zona (RSSSF, slow2022.html: "Senica were denied a license for the 2022/23 season, thus Zlaté Moravce did not need to play off against relegation")

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **2014/15 · Železiarne Podbrezová:** ficou na liga porque o Košice não teve a licença (RSSSF, slow2015.html: "ŽP Šport Podbrezová remain at the top level")

## 8. O que não deu para coletar

- **Datas de 1993/94 a 2001/02:** o ogol não tem os jogos; a Wikipédia só tem a matriz.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga eslovaca.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1993/94 a 2001/02 (o ogol não tem os jogos; a base é a matriz da Wikipédia) e sem autores dos gols e cartões (a ESPN e o football-data não têm a liga).
- 1997/98 e 1999/00: a matriz não fecha com as tabelas em 2 clubes (um gol): ficam os números publicados.
- 2006/07: o grupo de acesso e rebaixamento (com clubes da 2ª divisão) fica fora, como a Kvalsvenskan no swe-1.
- Fora do escopo (decisão do Guilherme, 22/12/2026): a liga do Estado eslovaco da Segunda Guerra (1939/40 a 1943/44), os anos na liga tchecoslovaca (no tch-1), as barragens com a 2ª divisão e 2026/27.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2002/03 e a matriz da Wikipédia antes (com a trava do isr-1); 1993/94 com 2 pontos por vitória.
- 2006/07: o grupo do título leva só o confronto direto da 1ª fase (14 + 14 jogos). A classificação traz os números da tabela publicada do grupo (28 jogos, ajuste 0; D-74, ULTIMA_FASE, 26/12/2026), e os 4 eliminados, os da fase regular (22). Mando invertido no ogol corrigido pela matriz (2006/07, 2017/18); duas datas de 2016/17 pela RSSSF.
- Identidade 1 (22/12/2026): VSS Košice (o antigo) e FC Košice (de 2018) separados; 11 clubes são os mesmos do tch-1 (nomes iguais nos dois cadastros). Não caiu: o Senec em 2007/08 (fusão com o DAC).
- Parecer de 26/12/2026. Item 2: o Humenné 1999/00 com 3 pontos a menos (RSSSF: "HFC Humenné 3 points deducted"; a ordem da Wikipédia já o punha abaixo do Dubnica). Item 1 (D-18): não caíram o VSS Košice 2014/15 e o Sereď e o Senica 2021/22, com a licença negada (RSSSF); o Podbrezová 2014/15 fica "rebaixado em campo, readmitido".

## 10. Arquivos

- Código: `coleta/svk-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_svk.py`.
- Fontes baixadas: `data/coleta/svk-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-svk-1/`.
- Pacote: `data/coleta/svk-1/pacote/`; relatório: `docs/coleta/svk-1.md`.
- Refazer do zero: `python coleta/svk-1/baixar.py ...` (ver o docstring), `python coleta/svk-1/importar.py`, `python coleta/comum-europa/testar_carga.py svk-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

