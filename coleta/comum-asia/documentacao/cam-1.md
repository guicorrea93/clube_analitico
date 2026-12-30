# Campeonato Cambojano (`cam-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/cam-1/pacote/`, do código `coleta/cam-1/` e do relatório `docs/coleta/cam-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 41, de 1982 a 2025/26; 19 sem jogos.
- **Jogos:** 2219 (2219 com placar); **gols:** 8463; **gols com autor:** 682 (8%); **cartões:** 0.
- **Clubes:** 53; **artilheiros:** 5 edições com artilheiro (6 linhas, com empates).
- **Classificação final:** 22 edições; **tabelas publicadas guardadas para conferência:** 287 linhas.
- **No banco:** ainda não; **último commit do pacote:** d0c890a4.
- **Observação da competição:** campeonato nacional desde 1982 (de 1982 a 2002 só o campeão é conhecido; C-League e, desde 2022, Cambodian Premier League); 1965, os anos sem liga (2001, 2003 e 2004) e as copas não entram

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 41. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1982 a 2025/26, as 41 edições da contagem de títulos da RSSSF; as antigas só com o campeão onde não há mais nada; fora 1965, que a RSSSF lista mas não conta, e 2026/27, em andamento). Campeão e vice: a lista da RSSSF (`cambodchamp.html`). Títulos: Phnom Penh Crown 8, Preah Khan Reach Svay Rieng 5, Boeung Ket 4, Ministry of Commerce 3, Royal Cambodian Armed Forces 3, Nagaworld 3, Ministry of Transports 2, Department of Municipal Constructions 2, Civil Aviation 2, Body Guards Club 2, Royal Dolphins 2, Khemara Keila 2, Ministry of Health 1, Kampong Cham 1, MOI Kompong Dewa 1.

**Fontes:** RSSSF (`data/coleta/cam-1/rsssf/`, pasta `tablesc/`: uma página por temporada de 2000 em diante, menos 2001; tabela e jogos com a data; autores em 2005 e de 2007 a 2010); ogol (competição "liga-camboja", jogos de 2010 em diante, `data/coleta/cam-1/ogol/` e `data/cache/ogol-cam-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, de 2016 em diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/cam-1/wikipedia/`). Conferidos em 26/12/2026 (`coleta/cam-1/conferir_sw_gsa.py`): o Soccerway (desde 2010, os ~105 últimos jogos de cada temporada) e o globalsportsarchive (os jogos de 2009 em diante; 2006 a 2008 sem jogos): não decidem o mando de 2009, 2011 e 2014 (o de 2009 copia a RSSSF; os de 2011 e 2014 dão o mando do ogol) e corrigem a data de Phnom Penh Crown 3-3 Nagaworld de 2011 (04/09, não 04/08).

**Clubes:** 53, todos do Camboja. Nome atual, sem o patrocinador ("Tiffy Army", "Metfone") e sem o "FC"; "Military Police de Phnom Penh" (o nome já é de um clube de Uganda) e "Royal Navy (Camboja)" (o "Royal Navy" é o do de Auckland no banco). Identidade pela regra D-29 a, pelos artigos dos clubes na Wikipédia e pelas notas da RSSSF (motivos no `coleta/cam-1/clubes_cam.py`): Phnom Penh Crown = Samart United = Hello United = Phnom Penh United = Phnom Penh Empire; Nagaworld = Naga Corp; Royal Cambodian Armed Forces = Ministry of Defense (campeão de 1985, 1986 e 1993; a RSSSF conta à parte) = Kang Yothipoi Khemara Phumin = National Defense Ministry = Tiffy Army; Preah Khan Reach Svay Rieng = Preah Khan Reach = Royal Sword = Svay Rieng (mudou para Svay Rieng em 2013); Boeung Ket = Boeung Ket Rubber Field = Boeung Ket Angkor; MOI Kompong Dewa = Nokorbal Cheat (National Police, campeão de 2000) = National Police Commissary = Ministry of Interior FA; Angkor Tiger = TriAsia Phnom Penh = Cambodian Tiger (mudou para Siem Reap em 2017); Khemara Keila = Khemara/Khemera; Wat Phnom = Spark; Post Tel = Intry Kraham Post; Western Phnom Penh = Western University; Asia Euro United = Asia Euro University; Kampong Cham (2019) = Kampong Cham Province (campeão de 1988; a confirmar). Separados: Prey Veng Province (2000) ≠ Prey Veng (2020); Khmer Empire ≠ Phnom Penh Crown; Red Eagle ≠ Royal Cambodian Armed Forces; Military Police de Phnom Penh ≠ MOI Kompong Dewa; Wat Phnom ≠ Chhlam Samuth (confirmado em 26/12/2026). Os campeões de 1982 a 1999 com nome de ministério ou de órgão (Ministry of Commerce, Ministry of Health, Ministry of Transports, Department of Municipal Constructions, Civil Aviation, Body Guards Club, Royal Dolphins) ficam com um cadastro cada.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora (o jogo de novo entra); data em intervalo ("[Jul 9-12]", "Round 6 [Jul 16,17]") fica vazia, com "data entre ..." na observação (D-228: 33 jogos, 2005 7, 2006 14, 2008 12). Jogos: a RSSSF; o ogol em 2011 e na primeira fase de 2012 (a RSSSF só tem a tabela), e para conferir. Correções com prova em `coleta/cam-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas de playoff, a final, o 3º lugar, os semifinalistas (pela posição na primeira fase) e depois a primeira fase, com os números da primeira fase; nas acumuladas, as tabelas finais dos grupos e o resto da fase regular. Pontos por vitória tirados da tabela. Rebaixado: o marcado na tabela e, com a nota da prova, o que a tabela não marca (2011 pela Wikipédia en e a temporada seguinte; 2019 pela nota da RSSSF); quem caiu e ficou pela desistência de outro fica rebaixado, com a nota (D-269; explicacoes.REBAIXADO_NOTA, 30/12/2026). Artilheiro: o publicado, só onde duas fontes dão o mesmo nome e os mesmos gols (D-75: RSSSF ou transfermarkt com a Wikipédia en; 2005, 2009, 2014, 2024/25 e 2025/26; explicacoes.ARTILHEIRO_FONTE); a soma dos gols com autor não chega a 95% em nenhuma.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 18.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (23): 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2002, 2005, 2007, 2008.
- **Edições com menos jogos que o esperado:** 2007 (24 de 56), 2008 (75 de 90).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 7 | 249 | 81% | 0% | 54% | 0% | 0% | 0% | 59% | 0.0 |
| 2010s | 10 | 1183 | 100% | 0% | 97% | 0% | 0% | 0% | 2% | 0.0 |
| 2020s | 6 | 787 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1982 a 1999:  clubes
- 2000: 10 clubes
- 2002:  clubes
- 2005 a 2006: 10 clubes
- 2007: 8 clubes
- 2008 a 2013: 10 clubes
- 2014 a 2015: 12 clubes
- 2016: 10 clubes
- 2017 a 2018: 12 clubes
- 2019: 14 clubes
- 2020 a 2021: 13 clubes
- 2022: 8 clubes
- 2023/24: 10 clubes
- 2024/25 a 2025/26: 11 clubes

**Pontos por vitória:**

- 1982 a 1999: 
- 2000: 3
- 2002: 
- 2005 a 2025/26: 3

**Nome oficial:**

- 1982 a 2002: Campeonato Nacional (Cambodian League) <ano>
- 2005 a 2021: C-League (Cambodian League) <ano>
- 2022 a 2025/26: Cambodian Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1982 a 1999: pontos corridos (sem a tabela: só o campeão)
- 2000: primeira fase em pontos corridos (10 clubes) e playoff dos 4 primeiros (a primeira fase sem jogos: só a tabela)
- 2002: pontos corridos (sem a tabela: só o campeão)
- 2005 a 2006: primeira fase em pontos corridos (10 clubes) e playoff dos 4 primeiros (jogos incompletos)
- 2007: pontos corridos, 8 clubes (jogos incompletos)
- 2008: pontos corridos, 10 clubes (jogos incompletos)
- 2009 a 2010: primeira fase em pontos corridos (10 clubes) e playoff dos 4 primeiros
- 2011: pontos corridos, 10 clubes
- 2012 a 2013: primeira fase em pontos corridos (10 clubes) e playoff dos 4 primeiros
- 2014: pontos corridos, 12 clubes
- 2015: primeira fase em pontos corridos (12 clubes) e playoff dos 4 primeiros em ida e volta
- 2016: pontos corridos, 10 clubes
- 2017: primeira fase em pontos corridos (12 clubes) e playoff dos 4 primeiros em escada (1ª rodada 3º x 4º, semifinal com o 2º, final com o 1º)
- 2018: pontos corridos, 12 clubes
- 2019: pontos corridos, 14 clubes
- 2020: primeira fase em pontos corridos (13 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 7) com os pontos da primeira
- 2021: primeira fase em pontos corridos (13 clubes), segunda fase em dois grupos (título, 8 clubes; rebaixamento, 5) com os pontos da primeira
- 2022: primeira fase em pontos corridos (8 clubes), segunda fase com os 4 primeiros (Top-4) e os pontos da primeira
- 2023/24: primeira fase em pontos corridos (10 clubes), segunda fase com os 4 primeiros (Top-4) e os pontos da primeira
- 2024/25 a 2025/26: primeira fase em pontos corridos (11 clubes), segunda fase em dois grupos (título, 6 clubes; rebaixamento, 5) com os pontos da primeira

**Fases e grupos de cada edição com mais de uma fase:**

- 2000: Primeira fase (liga); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005: Primeira fase (liga); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006: Primeira fase (liga); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2009: Primeira fase (liga); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010: Primeira fase (liga); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012: Primeira fase (liga); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: Primeira fase (liga); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015: Primeira fase (liga); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2017: Primeira fase (liga); Primeira rodada do mata-mata (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2021: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2022: Primeira fase (liga); Segunda fase (grupos, 1 grupos)
- 2023/24: Primeira fase (liga); Segunda fase (grupos, 1 grupos)
- 2024/25: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2025/26: Primeira fase (liga); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 22 edições

**Observações das edições:**

- 2000: 10 clubes, com os nomes em khmer na RSSSF (Nokorbal Cheat = National Police, Kang Yothipoi Khemara Phumin = Royal Cambodian Armed Forces, Sala Vekvoeun Yothes = Military Training School, Nokorbal Krung Phnom Penh = Phnom Penh Police, Kangtorp Choeung Tek = Navy); os 4 primeiros no playoff; a RSSSF não tem os jogos da primeira fase ("NB: total goal difference -3": a tabela não fecha no saldo); primeira fase: sem os jogos (a RSSSF só tem a tabela); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff)
- 2005: a RSSSF tem só o topo da tabela depois da 17ª rodada (sem os gols; do 3º ao 5º, só os pontos) e parte dos jogos; os 4 primeiros no playoff; Siem Reap Province e Kandal Province rebaixados; a lista da RSSSF dá o mesmo clube como mandante nos dois jogos em 5 pares (a página tem parte dos jogos e não diz o mando): fica como na RSSSF; primeira fase: 26 jogos na RSSSF (a página não tem os outros); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff); 7 jogo(s) com só o intervalo de datas na página ("[Jul 16,17]"): sem data, com a nota "data entre ..." na observação do jogo (D-228)
- 2006: a liga parou em abril e voltou em 2 de setembro ("a power struggle within the CFA which led to a temporary suspension by the AFC") e foi encurtada para 9 rodadas, em vez de 18; a RSSSF tem os jogos e a tabela das 4 primeiras rodadas e a ordem dos 4 primeiros no fim ("Top Final Table"); semifinais e final; classificação: campeão e vice pela final, os eliminados do playoff pela posição na primeira fase, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff); sem os números (a tabela da RSSSF é a da 4ª rodada; a ordem do topo pela "Top Final Table" e a do resto pela tabela da 4ª rodada); 14 jogo(s) com só o intervalo de datas na página ("[Jul 16,17]"): sem data, com a nota "data entre ..." na observação do jogo (D-228)
- 2007: tabela única em turno e returno (8 clubes, 14 rodadas); a RSSSF tem a tabela final só com os jogos, o saldo e os pontos e parte dos jogos ("Phnom Penh Emp. 13-0 Baksey Chamkrong", com os autores de 14 gols: "14-0?"; "Baksey Chamkrong 0-10 Army", com 11 autores: "0-11?"); liga: 24 jogos na RSSSF, de 56 (a página não tem os outros)
- 2008: a RSSSF tem 75 dos 90 jogos (os outros sem placar: "bt", "lt", "drw"; alguns placares sem o hífen, "12" é 1-2) e a tabela final com os gols dos jogos conhecidos ("[*i] missing goals i matches"; o saldo real entre parênteses); o Moha Garuda desistiu e os 4 jogos que faltavam viraram derrotas por 0-3 (não estão na lista); Build Bright University = Build Bright United, Royal Cambodian Armed Forces = National Defense Ministry, Intry Kraham Post = Post-Tel; a lista da RSSSF dá o mesmo clube como mandante nos dois jogos em 20 pares; sem outra fonte com os jogos (o ogol e a Wikipédia de 2008 não têm): fica como na RSSSF, e o mando desses jogos não é confiável; 12 jogo(s) com só o intervalo de datas na página ("[Jul 16,17]"): sem data, com a nota "data entre ..." na observação do jogo (D-228)
- 2009: a lista da RSSSF dá o mesmo clube como mandante nos dois turnos em 33 dos 45 pares; sem outra fonte com os jogos (o ogol e a Wikipédia de 2009 não têm): fica como na RSSSF, e o mando não é confiável; o globalsportsarchive (conferido em 26/12/2026) dá os mesmos 90 jogos, com o mesmo mando e a mesma data (cópia da RSSSF: não decide); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff)
- 2010: classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff)
- 2011: o ogol (a única fonte com os jogos) dá o mesmo clube como mandante nos dois turnos em 20 dos 45 pares; a Wikipédia de 2011 não tem a matriz de resultados: fica como no ogol, e o mando não é confiável; o Soccerway e o globalsportsarchive (conferidos em 26/12/2026) dão os mesmos 90 jogos com o mesmo mando (os mesmos 20 pares repetidos): não decidem; Phnom Penh Crown x Nagaworld (2011-08-04): corrigido: data 04/09/2011 (o ogol dá 04/08): é a 18ª rodada, a última, de 31/08 a 04/09, no próprio ogol; o Soccerway (rodada 17, 04/09 às 15h) e o globalsportsarchive (rodada 18, 04/09) dão 04/09, com o mesmo placar (3-3); em 04/08 o Phnom Penh Crown jogaria 2 dias antes do jogo de 06/08 (pendências de fonte, 26/12/2026)
- 2012: o ogol dá Preah Khan Reach 4-3 Police Commissary na disputa do 3º lugar e a RSSSF e a Wikipédia, 4-2: fica o da RSSSF; a final no ogol vem com o mando trocado (Nagaworld 1-3 Boeung Ket, como na Wikipédia); jogos da primeira fase pelo ogol (a RSSSF só tem a tabela); o playoff pela RSSSF; classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff)
- 2013: classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff)
- 2014: o ogol dá 37 jogos com o mando trocado (o mesmo placar, invertido, no mesmo dia); a Wikipédia de 2014 não tem a matriz de resultados: fica o mando da RSSSF. O Soccerway (105 jogos, só o fim da temporada) e o globalsportsarchive (os 132) dão o mando do ogol (22 e 32 jogos trocados; conferidos em 26/12/2026); o Soccerway copia a base do ogol (em 2010 os dois chamam o Wat Phnom de "Chhlam Sakmut"), e os dois repetem o mandante em 7 e 9 pares; na RSSSF (com os 6 jogos do ogol) só 1 par repete: fica a RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 6 jogo(s) com o mando do ogol (a RSSSF dá o mesmo mandante nos dois jogos do par)
- 2015: a tabela da Wikipédia tem 1 ou 2 gols de diferença em 4 clubes; a da RSSSF fecha com os jogos dela, e o ogol dá os mesmos 140 placares: fica a RSSSF; classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff)
- 2016: a tabela da Wikipédia dá 15 gols pró ao Asia Euro United, e a matriz de resultados dela, 16, como a RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2017: playoff em escada: na 1ª rodada o 3º (Nagaworld) e o 4º (National Defense Ministry); o vencedor contra o 2º na semifinal e depois contra o 1º na final; a matriz de resultados da Wikipédia diverge em 7 jogos (um deles com o placar invertido, Kirivong Sok Sen Chey 1-6 Angkor Tiger) e a tabela dela, em 5 clubes; a RSSSF e o ogol dão os mesmos 135 placares e a tabela da RSSSF fecha com eles: fica a RSSSF; classificação: campeão e vice pela final, os eliminados do playoff pela posição na primeira fase, depois a primeira fase, pela posição; os números são os da primeira fase (sem o playoff)
- 2018: o ogol dá Nagaworld 0-1 Preah Khan Reach Svay Rieng (4/3); a RSSSF e a matriz da Wikipédia, 0-0; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2019: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020: o National Defense Ministry voltou ao nome Royal Cambodian Armed Forces; Boeung Ket e Preah Khan Reach Svay Rieng empatados em 41 pontos no grupo do título, decidido pelo confronto direto; classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 13º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2021: classificação: o grupo do título (1º ao 8º) e o do rebaixamento (9º ao 13º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2022: fase regular em três turnos (8 clubes, 21 rodadas) e o Top-4 em turno único, com os pontos acumulados; Phnom Penh Crown e Visakha empatados em 52 pontos, decidido pelo confronto direto (RSSSF, entre colchetes); o ogol dá Phnom Penh Crown 4-2 Visakha no Top-4 (29/10); a RSSSF e a matriz do Top-4 na Wikipédia, 4-3; classificação: o grupo do título (1º ao 4º), pela tabela final da RSSSF (soma a fase regular e o Top-4), e o resto pela fase regular
- 2023/24: fase regular em três turnos (10 clubes, 27 rodadas) e o Top-4 em turno único, com os pontos acumulados; o ogol dá Royal Cambodian Armed Forces 2-2 ISI Dangkor Senchey (21/4); a RSSSF dá 3-2, que fecha a tabela final dela; classificação: o grupo do título (1º ao 4º), pela tabela final da RSSSF (soma a fase regular e o Top-4), e o resto pela fase regular
- 2024/25: classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 11º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo
- 2025/26: o Ministry of Interior FA passou a se chamar MOI Kompong Dewa (nova direção; a sede em Sihanoukville); classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 11º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Phnom Penh Crown: 8
- Preah Khan Reach Svay Rieng: 5
- Boeung Ket: 4
- Ministry of Commerce: 3
- Royal Cambodian Armed Forces: 3
- Nagaworld: 3
- Ministry of Transports: 2
- Department of Municipal Constructions: 2
- Civil Aviation: 2
- Body Guards Club: 2
- Royal Dolphins: 2
- Khemara Keila: 2
- Ministry of Health: 1
- Kampong Cham: 1
- MOI Kompong Dewa: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1982 | Ministry of Commerce | — |
| 1983 | Ministry of Commerce | — |
| 1984 | Ministry of Commerce | — |
| 1985 | Royal Cambodian Armed Forces | — |
| 1986 | Royal Cambodian Armed Forces | — |
| 1987 | Ministry of Health | — |
| 1988 | Kampong Cham | — |
| 1989 | Ministry of Transports | — |
| 1990 | Ministry of Transports | — |
| 1991 | Department of Municipal Constructions | — |
| 1992 | Department of Municipal Constructions | — |
| 1993 | Royal Cambodian Armed Forces | — |
| 1994 | Civil Aviation | — |
| 1995 | Civil Aviation | — |
| 1996 | Body Guards Club | — |
| 1997 | Body Guards Club | — |
| 1998 | Royal Dolphins | — |
| 1999 | Royal Dolphins | — |
| 2000 | MOI Kompong Dewa | Keila Rith |
| 2002 | Phnom Penh Crown | — |
| 2005 | Khemara Keila | Phnom Penh Crown |
| 2006 | Khemara Keila | Phnom Penh Crown |
| 2007 | Nagaworld | Khemara Keila |
| 2008 | Phnom Penh Crown | Royal Cambodian Armed Forces |
| 2009 | Nagaworld | Khemara Keila |
| 2010 | Phnom Penh Crown | Preah Khan Reach Svay Rieng |
| 2011 | Phnom Penh Crown | Nagaworld |
| 2012 | Boeung Ket | Nagaworld |
| 2013 | Preah Khan Reach Svay Rieng | Boeung Ket |
| 2014 | Phnom Penh Crown | Boeung Ket |
| 2015 | Phnom Penh Crown | Nagaworld |
| 2016 | Boeung Ket | Royal Cambodian Armed Forces |
| 2017 | Boeung Ket | Royal Cambodian Armed Forces |
| 2018 | Nagaworld | Boeung Ket |
| 2019 | Preah Khan Reach Svay Rieng | Visakha |
| 2020 | Boeung Ket | Preah Khan Reach Svay Rieng |
| 2021 | Phnom Penh Crown | Preah Khan Reach Svay Rieng |
| 2022 | Phnom Penh Crown | Visakha |
| 2023/24 | Preah Khan Reach Svay Rieng | Phnom Penh Crown |
| 2024/25 | Preah Khan Reach Svay Rieng | Phnom Penh Crown |
| 2025/26 | Preah Khan Reach Svay Rieng | Phnom Penh Crown |

**Rebaixados marcados na classificação:** 26 em 14 edições (só onde a tabela publicada marca a queda); quem mais caiu: Western Phnom Penh (3), Phuchung Neak (2), Kirivong Sok Sen Chey (2), Kandal Province (1), Siem Reap Province (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cam-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **2008 · 1:** «Min At Trey 83» → «Mit Attrey 83»: Kirivong Sok Sen Chey 2-1 Moha Garuda (24/7): o autor do Kirivong é o Mit Attrey, que a mesma página dá com dois gols do Kirivong na Hun Sen Cup de 2008 ("Mit Attrey 35, 42")
- **2025/26 · 1:** «6.MoI Kampong Dewa                 30  11  7 12  41-46  41» → «6.MoI Kampong Dewa                 30  11  7 12  41-46  40»: a tabela final do grupo do título dá 41 pontos ao MOI Kompong Dewa com 11 vitórias e 7 empates (40), sem nota de bônus; os jogos dão 40 (8-6-6 na fase regular, 30 pontos, como a tabela dela; 3-1-6 no grupo)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 12)

- **2005/mando:** a lista da RSSSF dá o mesmo clube como mandante nos dois jogos em 5 pares (a página tem parte dos jogos e não diz o mando): fica como na RSSSF
- **2008/mando:** a lista da RSSSF dá o mesmo clube como mandante nos dois jogos em 20 pares; sem outra fonte com os jogos (o ogol e a Wikipédia de 2008 não têm): fica como na RSSSF, e o mando desses jogos não é confiável
- **2009/mando:** a lista da RSSSF dá o mesmo clube como mandante nos dois turnos em 33 dos 45 pares; sem outra fonte com os jogos (o ogol e a Wikipédia de 2009 não têm): fica como na RSSSF, e o mando não é confiável; o globalsportsarchive (conferido em 26/12/2026) dá os mesmos 90 jogos, com o mesmo mando e a mesma data (cópia da RSSSF: não decide)
- **2011/mando:** o ogol (a única fonte com os jogos) dá o mesmo clube como mandante nos dois turnos em 20 dos 45 pares; a Wikipédia de 2011 não tem a matriz de resultados: fica como no ogol, e o mando não é confiável; o Soccerway e o globalsportsarchive (conferidos em 26/12/2026) dão os mesmos 90 jogos com o mesmo mando (os mesmos 20 pares repetidos): não decidem
- **2012:** o ogol dá Preah Khan Reach 4-3 Police Commissary na disputa do 3º lugar e a RSSSF e a Wikipédia, 4-2: fica o da RSSSF; a final no ogol vem com o mando trocado (Nagaworld 1-3 Boeung Ket, como na Wikipédia)
- **2014:** o ogol dá 37 jogos com o mando trocado (o mesmo placar, invertido, no mesmo dia); a Wikipédia de 2014 não tem a matriz de resultados: fica o mando da RSSSF. O Soccerway (105 jogos, só o fim da temporada) e o globalsportsarchive (os 132) dão o mando do ogol (22 e 32 jogos trocados; conferidos em 26/12/2026); o Soccerway copia a base do ogol (em 2010 os dois chamam o Wat Phnom de "Chhlam Sakmut"), e os dois repetem o mandante em 7 e 9 pares; na RSSSF (com os 6 jogos do ogol) só 1 par repete: fica a RSSSF
- **2015:** a tabela da Wikipédia tem 1 ou 2 gols de diferença em 4 clubes; a da RSSSF fecha com os jogos dela, e o ogol dá os mesmos 140 placares: fica a RSSSF
- **2016:** a tabela da Wikipédia dá 15 gols pró ao Asia Euro United, e a matriz de resultados dela, 16, como a RSSSF
- **2017:** a matriz de resultados da Wikipédia diverge em 7 jogos (um deles com o placar invertido, Kirivong Sok Sen Chey 1-6 Angkor Tiger) e a tabela dela, em 5 clubes; a RSSSF e o ogol dão os mesmos 135 placares e a tabela da RSSSF fecha com eles: fica a RSSSF
- **2018:** o ogol dá Nagaworld 0-1 Preah Khan Reach Svay Rieng (4/3); a RSSSF e a matriz da Wikipédia, 0-0
- **2022:** o ogol dá Phnom Penh Crown 4-2 Visakha no Top-4 (29/10); a RSSSF e a matriz do Top-4 na Wikipédia, 4-3
- **2023/24:** o ogol dá Royal Cambodian Armed Forces 2-2 ISI Dangkor Senchey (21/4); a RSSSF dá 3-2, que fecha a tabela final dela

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 1)

- **2011 · 2011-08-04 · Phnom Penh Crown · Nagaworld:** [data = 2011-09-04] data 04/09/2011 (o ogol dá 04/08): é a 18ª rodada, a última, de 31/08 a 04/09, no próprio ogol; o Soccerway (rodada 17, 04/09 às 15h) e o globalsportsarchive (rodada 18, 04/09) dão 04/09, com o mesmo placar (3-3); em 04/08 o Phnom Penh Crown jogaria 2 dias antes do jogo de 06/08 (pendências de fonte, 26/12/2026)

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 1)

- **2010 · Chhlam Sakmut:** [clube = Wat Phnom] o ogol põe os 18 jogos do Wat Phnom (ex-Spark) de 2010 com o nome e o código do Chhlam Sakmut, que só chega à liga em 2011: a RSSSF e a Wikipédia de 2010 têm o Wat Phnom e não o Chhlam, e os 18 jogos batem em data e placar com os do Wat Phnom na RSSSF

### Identidade dos clubes

Regras em `coleta/cam-1/clubes_cam.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga cambojana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome atual do clube, sem o patrocinador ("Tiffy Army", "Metfone") e sem o "FC"; os times de
província dos anos 2000 com "Province" (Kandal Province, Siem Reap Province), como a Wikipédia os chama; os nomes em
khmer da página de 2000 da RSSSF ("Sala Vekvoeun Yothes" = Military Training School, "Nokorbal Krung Phnom Penh" =
Phnom Penh Police) ficam como estão, com a tradução da RSSSF no relatório. "Military Police" já é de um clube de
Uganda no banco: aqui fica "Military Police de Phnom Penh". Pelo mesmo motivo, "Royal Navy" (o nome de fonte do Royal
Navy de Auckland no banco; a hkg-1 usa "Royal Navy (Hong Kong)") fica "Royal Navy (Camboja)" (revisão de 30/12/2026,
CAM1-004).

Identidade (regra D-29 a: (1) mudança de cidade do mesmo clube = mesmo clube; (2) compra de vaga ou de franquia que
cria time novo, e refundação = outro clube; (3) troca só de nome ou de sociedade na mesma cidade = mesmo clube; (4) fusão
= continuação quando o clube resultante assume a história de um dos dois). Do agente, pelos artigos dos clubes na
Wikipédia em inglês (data/coleta/cam-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas da RSSSF e pela lista de
campeões da RSSSF (rsssf/cambodchamp.html, que conta os títulos juntos onde diz "includes"):
- Phnom Penh Crown = Samart United (2002) = Hello United (2004-2005) = Phnom Penh United (2006; o clube foi vendido
  inteiro a Rithy Samnang, que trocou o nome: regra 3) = Phnom Penh Empire (2007-2008; fusão com o "Empire", em que o
  Phnom Penh United fica com a história: regra 4) = Phnom Penh Crown (2009); a RSSSF conta os 8 títulos juntos. O
  Khmer Empire de 2006 fica separado (é o outro lado da fusão);
- Nagaworld = Naga Corp = Nagacorp = Naga Resort (2005); a RSSSF conta os 3 títulos juntos;
- Khemara Keila = Khemara = Khemera = Kheimara/Khemara Keyla (1997-2011, extinto; a RSSSF: "Khemera Keila are the same as
  Khemera"); o "Khemara" de 2000 é o mesmo (o artigo da temporada liga a ele);
- Royal Cambodian Armed Forces = Ministry of Defense (1982; campeão de 1985, 1986 e 1993) = Kang Yothipoi Khemara
  Phumin (2000, "= Royal Cambodian Armed Forces") = RCAF/"Army" (2005-2007) = National Defense Ministry (2008-2019) =
  Tiffy Army (2020-2025, patrocínio) = RCAF (2025/26). O artigo do clube: "Originally founded in 1982 as Ministry of
  Defence, the team changed its name to Royal Cambodian Armed Forces ... in 1993 and renamed again in 2008"; a RSSSF
  conta os 3 títulos do Ministry of Defense à parte (pelo nome). Conferido em 24/12/2026: a lista de campeões da
  Wikipédia khmer ("លីគកំពូលកម្ពុជា") liga os títulos de 1985, 1986 e 1993 ("ក្រសួងការពារជាតិ F.C.") ao artigo do
  clube ("កម្ពុជាអាមី F.C.", o Tiffy Army), e esse artigo conta o título de 1993 como dele. O Red Eagle de 2007
  ("team from National Defense Ministry", RSSSF) é outro time;
- Preah Khan Reach Svay Rieng = Preah Khan Reach (1997, Phnom Penh) = Royal Sword (2007-2010) = Svay Rieng (2013-2015);
  em maio de 2013 o clube se mudou para Svay Rieng (regra 1; a RSSSF conta os 5 títulos juntos, com o de 2013);
- Boeung Ket = Boeung Ket Rubber Field (2008, Kampong Cham) = Boeung Ket Angkor (2015); mudou para Kandal em 2018 e para
  Phnom Penh em 2019 (regra 1; a RSSSF conta os 4 títulos juntos);
- MOI Kompong Dewa = Nokorbal Cheat (2000; RSSSF: "National Police (=Nokorbal Cheat)") = National Police Commissary /
  Police Commissary (2011-2021) = Ministry of Interior FA (2024/25) = MOI Kompong Dewa (2025/26, nova direção e mudança
  para Sihanoukville; regras 1 e 3). O artigo do clube: "Historically known as the National Police, the club changed its
  name to the Ministry of Interior FA in 2024 ... renamed again in 2025, to MOI Kompong Dewa"; o "National Police
  Commissary FC" da Wikipédia redireciona para ele. O Nokorbal Krung Phnom Penh (Phnom Penh Police, 2000) é outro;
- Angkor Tiger = TriAsia Phnom Penh (2012) = Cambodian Tiger (2015, o clube vendido a Akihiro Kato; regra 3) = Angkor
  Tiger (2018); mudou para Siem Reap em 2017 (regra 1). O ogol chama de "Cambodia Tiger" na 2023/24;
- Build Bright United = Build Bright University (até 2007; RSSSF: "were renamed"); extinto em 2016;
- Post Tel = Intry Kraham Post (RSSSF: "renamed Post-Tel FC early August 2008") = Post Tel Club (2009);
- Wat Phnom = Spark FC (RSSSF: "Wat Phnom formerly known as Spark"). Wat Phnom ≠ Chhlam Samuth (confirmado em
  26/12/2026, sem mudança): a RSSSF de 2010 dá o Wat Phnom "Relegated" (9º) e o Chhlam Samuth entra em 2011; o
  globalsportsarchive tem os dois com códigos diferentes (Wat Phnom 14223 em 2009 e 2010, Chhlam Samuth 14220 em 2011);
  a Wikipédia (Say Piseth) dá o jogador no Chhlam Samuth de 2008 a 2010, emprestado ao Wat Phnom em 2010. O nome
  "Chhlam Sakmut" que o ogol e o Soccerway dão ao Wat Phnom de 2010 é erro deles (explicacoes.OGOL_CORRIGE);
- Chhma Khmao = Intry Bopear (RSSSF: "promoted side Intry Bopear were renamed Chhma Khmao");
- Asia Euro United = Asia Euro University (2013-2014; o clube da universidade; "Asia Europe University" no ogol);
- Western Phnom Penh = Western University (até 2014) = "Sparta" (ogol 2015; o artigo: "formerly known as Western Uni.
  before January 2015 and Sparta Phnom Penh");
- Électricité du Cambodge = EDC FC ("EDL FC" no ogol), extinto em 2023;
- Bati Academy = Bati Academy U-18 = "National Sports Academy" (ogol 2020): o time sub-18 da federação;
- Royal Navy (Camboja) = Kangtorp Choeung Tek (2000; RSSSF: "= Navy");
- Siem Reap Province: o "Siem Reap" de 2000 e o de 2005 (o time da província);
- Kampong Cham (2019) = Kampong Cham Province (campeão de 1988): a lista de campeões da Wikipédia liga o título de 1988
  ao Kampong Cham FC (a confirmar: os dois são o time da província; "Klœ̆b Băltoăt Khétt Kâmpóng Cham", o clube da
  província, convidado pela FFC em 2019). Sem fonte depois das pesquisas de 24/12 e 26/12/2026: o artigo do clube (sem
  fundação nem história), a Wikipédia khmer (só a lista de campeões, que cita o globalsportsarchive), o
  globalsportsarchive (campeões só de 2007 em diante), o cncc-football.com e o cambodianfootball.com no Web Archive
  (data/cache/ident-cam-1/) e a RSSSF (só "Kampong Cham Province" na lista e o "Kompong Cham" da Division A1 de 2009);
- separados: Prey Veng Province (2000, o time da província) ≠ Prey Veng (fundado em 2020, extinto em 2024); Khmer
  Empire ≠ Phnom Penh Crown; Red Eagle ≠ Royal Cambodian Armed Forces; Military Police de Phnom Penh ≠ MOI Kompong Dewa
  (a Gendarmaria; o redirecionamento da Wikipédia para o artigo do MOI não tem texto que ligue os dois).
Os campeões de 1982 a 1999 com nome de ministério ou de órgão (Ministry of Commerce, Ministry of Health, Ministry of
Transports, Department of Municipal Constructions, Civil Aviation, Body Guards Club, Royal Dolphins) não têm ligação
provada com os clubes de hoje: um cadastro cada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1965; os anos sem liga (2001 "not held", 2003 e 2004 "not played"; a Wikipédia dá 2004 ao Naga Corp, mas a página da RSSSF de 2004 diz que a liga foi cancelada e só houve a CFF Cup, um mata-mata de 40 clubes); a Hun Sen Cup, a League Cup, a Super Cup, a Charity Cup, a Second League / League 2, a Division A1/A2 e a repescagem de acesso.
- **Edições sem jogos:** 19 (1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2002).
- **Edições sem jogos** (19): 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2002.
- **Décadas com menos da metade dos gols com autor:** 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- 1982 a 1999 e 2002 só com o campeão: nenhuma fonte acessível tem vice, tabela ou jogos. A RSSSF diz "1966-82 not known" e só lista os campeões; as Wikipédias en e km e o globalsportsarchive (campeões só desde 2007) também não ajudam (pesquisa de 26/12/2026). Resolveria o arquivo da federação (FFC) ou jornais cambojanos da época (Réalités Cambodgiennes, Cambodge Soir).
- 2005 a 2008 com jogos e tabelas parciais (30, 22, 24 e 75 jogos): 2005 só com o topo da tabela; 2006 só com a tabela da 4ª rodada de 9; 2007 só com jogos, saldo e pontos; 2008 sem os gols dos jogos sem placar. 2000 está sem os jogos da primeira fase. Em 26/12/2026 não deram nada: as colunas do nationalradio.com no Web Archive (só prosa), o globalsportsarchive (2006 a 2008 sem jogos) e o Soccerway (começa em 2010). Resolveriam os arquivos do Cambodge Soir ou do Phnom Penh Post (o site bloqueia, 403).
- Mando não confiável em 2008 e 2009 (RSSSF) e em 2011 (ogol): o mesmo mandante nos dois turnos em 20, 33 e 20 pares. O globalsportsarchive de 2009 copia a RSSSF; o Soccerway e o globalsportsarchive de 2011 dão o mesmo mando do ogol (conferido em 26/12/2026, coleta/cam-1/conferir_sw_gsa.py). Em 2014 o ogol, o Soccerway e o globalsportsarchive invertem o mando de 22 a 32 jogos; fica o da RSSSF, que só repete 1 par (eles repetem 7 a 9). Resolveriam os boletins da FFC ou uma matriz de resultados de fonte independente.
- Identidade sem fonte depois das pesquisas de 24/12 e 26/12/2026 (onde se procurou está na docstring do clubes_cam.py): Kampong Cham (2019) x Kampong Cham Province (campeão de 1988), juntos como "a confirmar".

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/cam-1.md`):

- CAM1-001 (alta) B rebaixados — 2011: Wikipédia en 2011 Cambodian League (result9=R, result10=R, "Relegation"); os dois não estão em 2012 (RSSSF cambod2012 e o próprio pacote: entram Boeung Ket e Western Phnom Penh); a RSSSF cambod2011 não marca | SUGESTÃO: 
- CAM1-002 (alta) B rebaixados — 2019: RSSSF cambod2019: "NB: eventually only Kampong Cham were relegated"; Wikipédia en 2019 (status_KPC=R, "Relegation to 2020 Cambodian Second League"); não está em 2020 | SUGESTÃO: Kampong Cham "rebaixado"; mexer em: coleta
- CAM1-003 (baixa) B rebaixados (nota D-269) — 2008; 2015: RSSSF cambod08: "NB: Spark FC and Kampot FC were promoted ...; as Kampot withdrew, Phuchung Neak remain in CPL for 2009"; RSSSF cambod2016: o Western Phnom Penh está na 1ª divisão de 2016 (a do Build Bright United, que d
- CAM1-004 (baixa) E nome de clube — 2000; 2005; 2006: o banco já tem "Royal Navy" como nome de fonte do Royal Navy (Auckland) (nzl-copa, clube_nome) e a hkg-1 usa "Royal Navy (Hong Kong)"; a própria coleta trocou "Military Police" por "Military Police de Phnom Penh" pelo me
- CAM1-005 (baixa) D artilheiros (fonte nova) — 2011 a 2025/26: os artigos das temporadas na Wikipédia en dão o artilheiro (ex.: 2011 Oiboh Julius 28) e o transfermarkt KHM1 tem a lista de artilheiros (2ª fonte, D-75) | SUGESTÃO: preencher onde as duas batem; mexer em: coleta/cam-1/e

## 10. Arquivos e comandos

Código em `coleta/cam-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga cambojana no ogol ("liga-camboja", id 1814) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga cambojana para data/coleta/cam-1/rsssf/: a lista de campeões (cambodchamp.html) e as |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/cam-1/wikipedia/: |
| `campeoes.py` | Campeão e vice de cada temporada da liga cambojana pela lista da RSSSF (data/coleta/cam-1/rsssf/cambodchamp.html, a |
| `clubes_cam.py` | Identidade dos clubes da liga cambojana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `conferir_sw_gsa.py` | Conferência do Soccerway e do globalsportsarchive (pendências de fonte, 26/12/2026): os jogos de 2009, 2010, 2011 e |
| `explicacoes.py` | Correções e casos especiais da liga cambojana, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga cambojana, já com o nome de exibição dos clubes (clubes_cam.py). A temporada é |
| `importar.py` | Monta o pacote do Campeonato Cambojano (cam-1) em data/coleta/cam-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga cambojana (data/coleta/cam-1/rsssf/, pasta tablesc/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga cambojana em fases, pela página da RSSSF. Cópia adaptada do coleta/vie-1/parte2.py (o mesmo |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/cam-1.md) a partir do pacote e de data/coleta/cam-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/cam-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-cam-1/`.
- Pacote: `data/coleta/cam-1/pacote/`; relatório: `docs/coleta/cam-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/cam-1/baixar_ogol.py
python coleta/cam-1/baixar_rsssf.py
python coleta/cam-1/baixar_wikipedia.py
python coleta/cam-1/importar.py
python coleta/cam-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py cam-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

