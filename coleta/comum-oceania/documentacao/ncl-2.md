# Promotion d'Honneur da Nova Caledônia (`ncl-2`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/ncl-2/pacote/`, do código `coleta/ncl-2/` e do relatório `docs/coleta/ncl-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 21, de 2002 a 2026; 2 sem jogos.
- **Jogos:** 1287 (1170 com placar); **gols:** 6497; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 107; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 0 edições; **tabelas publicadas guardadas para conferência:** 267 linhas.
- **No banco:** ainda não; **último commit do pacote:** f6744817.
- **Observação da competição:** 2º nível da Nova Caledônia, abaixo da Division d'Honneur / Super Ligue: a Promotion d'Honneur, sempre regional e em paralelo (PH Nord e PH Sud da Grande Terre, ou a PH Grande Terre única em 2013-2015; desde 2012 o Championnat des Îles entre os campeões das PH de Lifou, Maré e Ouvéa), que aqui são os grupos de uma edição por temporada, de 2002 a 2026 (sem 2011, 2012, 2021, 2024 e 2025), com a barragem com a Super Ligue quando houve. Sem campeão (não há decisão entre os grupos): o 1º de cada um está na tabela do grupo. Jogos e tabelas da RSSSF; muitas edições com parte dos jogos ou só os promovidos. Pontuação de 4 pontos por vitória, 2 por empate e 1 por derrota.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Promotion d'Honneur da Nova Caledônia (ncl-2): o 2º nível, abaixo da Division d'Honneur / Super Ligue (ncl-1). Grava o
pacote em data/coleta/ncl-2/pacote/ e o relatório em docs/coleta/ncl-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Nova Caledônia", inclusive as decisões menores):
- nunca houve 2ª divisão nacional única: a Promotion d'Honneur (PH) é regional e em paralelo. Uma edição por temporada,
  com os nomes da ncl-1 ("2002", "2002/03" ... "2008/09", "2009", "2010", depois o ano civil), de 2002 a 2026, sem 2011,
  2012, 2021, 2024 e 2025 (nenhuma fonte tem a PH desses anos);
- a PH Nord e a PH Sud da Grande Terre (a PH Grande Terre única em 2013-2015) e, desde 2012, o Championnat des Îles (o
  torneio entre os campeões das PH de Lifou, Maré e Ouvéa) são grupos da 1ª fase ("Promotion d'Honneur"); as PH de
  Lifou, Maré e Ouvéa entram como grupos só onde há tabela ou jogos (2022 e 2026); de 2002 a 2011 as ligas de Lifou ficam
  fora (eram do 1º nível, na ncl-1);
- a barragem com os clubes do fim da Super Ligue (Promotion/Relegation Playoff: 2016, 2018, 2019, 2022 e 2023) entra como
  fase final ("Barragem"); a de 2017 foi cancelada (só na observação);
- os playoffs de 2020 (semifinais e final na PH Nord, quadrangular na PH Sud) entram como 2ª fase ("Playoff das PH"),
  sem a fase regular, que não tem fonte;
- 2013 (só os promovidos), 2015 (só os promovidos), 2019 e 2023 (só os campeões e a barragem) entram assim;
- sem campeão em todas as edições (D-31): não houve decisão entre os grupos (a barragem tem clubes da Super Ligue e não
  é decisão de título). O 1º de cada grupo vai na tabela do grupo e na observação; o promovido, na observação. Sem vice
  e sem classificação;
- pontuação 4-2-1 (vitória, empate, derrota), salvo a PH Nord de 2022 e 2026 (3-1-0); as deduções de pontos ficam nas
  tabelas publicadas como a RSSSF dá; as tabelas só com o topo ("Top of Table", 2003/04-2007/08) entram como a página traz,
  sem conferência;
- times B e de vila são clubes à parte; os nomes vêm da ncl-copa (clubes_ncl2.py), que já tem os da ncl-1.
Fora: tudo antes de 2002 (ligas de distrito, posição na pirâmide incerta), o 3º nível (Première Division) e as copas.

Parte 1 = 2002 a 2010 (10 edições); parte 2 = 2013 a 2026 (11 edições), no mesmo pacote.

Fontes: RSSSF (tablesn/newcal02 ... newcal2026; Les Nouvelles Calédoniennes até 2010, foot-nc.com e footnc.fr depois),
copiadas de data/coleta/ncl-1/rsssf/ para data/coleta/ncl-2/rsssf/; a newcal2026 baixada de novo em 23/12/2026 (a versão
de 9/12/2026, com a PH 2026; a cópia da ncl-1 é anterior). Linhas = numeração de rsssf_oce.texto(), começando em 1.

Uso: python coleta/ncl-2/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 5.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2002, 2002/03, 2026.
- **Edições sem tabela para conferir** (13): 2003/04, 2005/06, 2006/07, 2007/08, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2022, 2023.
- **Edições com menos jogos que o esperado:** 2002 (124 de 155), 2002/03 (55 de 154), 2004/05 (129 de 128), 2008/09 (188 de 176), 2010 (41 de 36), 2014 (1 de 76), 2017 (2 de 232), 2020 (12 de 6), 2022 (10 de 204), 2026 (85 de 258).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000s | 9 | 1120 | 90% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 8 | 57 | 95% | 0% | 72% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 4 | 110 | 96% | 0% | 83% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2002: 19 clubes
- 2002/03: 20 clubes
- 2003/04: 19 clubes
- 2004/05: 17 clubes
- 2005/06: 18 clubes
- 2006/07: 19 clubes
- 2007/08: 20 clubes
- 2008/09: 21 clubes
- 2009 a 2010: 18 clubes
- 2013: 3 clubes
- 2014: 12 clubes
- 2015: 3 clubes
- 2016: 6 clubes
- 2017: 27 clubes
- 2018: 6 clubes
- 2019: 3 clubes
- 2020: 12 clubes
- 2022: 38 clubes
- 2023: 3 clubes
- 2026: 39 clubes

**Pontos por vitória:**

- 2002 a 2026: 4

**Nome oficial:**

- 2002 a 2026: Promotion d'Honneur <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2002: jogos incompletos: Promotion d'Honneur em 2 grupos (PH Nord 9, PH Sud 10 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2002/03: jogos incompletos: Promotion d'Honneur em 2 grupos (PH Nord 10, PH Sud 10 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2003/04: jogos incompletos: Promotion d'Honneur em 2 grupos (PH Nord 9, PH Sud 10 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2004/05: Promotion d'Honneur em 2 grupos (PH Nord 7, PH Sud 10 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2005/06: jogos incompletos: Promotion d'Honneur em 2 grupos (PH Nord 8, PH Sud 10 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2006/07: jogos incompletos: Promotion d'Honneur em 2 grupos (PH Nord 9, PH Sud 10 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2007/08: jogos incompletos: Promotion d'Honneur em 2 grupos (PH Nord 10, PH Sud 10 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2008/09: Promotion d'Honneur em 2 grupos (PH Nord 11, PH Sud 10 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2009: Promotion d'Honneur em 2 grupos (PH Nord 8, PH Sud 10 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2010: jogos incompletos: Promotion d'Honneur em 2 grupos (PH Nord 8, PH Sud 10 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2013: só os campeões ou os promovidos (sem jogos nem tabela): Promotion d'Honneur em 2 grupos (PH Grande Terre 2, Championnat des Îles 1 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2014: jogos incompletos: Promotion d'Honneur em 2 grupos (PH Grande Terre 10, Championnat des Îles 2 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2015: só os campeões ou os promovidos (sem jogos nem tabela): Promotion d'Honneur em 2 grupos (PH Grande Terre 2, Championnat des Îles 1 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2016: jogos incompletos: Promotion d'Honneur em 3 grupos (PH Nord 1, PH Sud 1, Championnat des Îles 4 clubes) + barragem com a Super Ligue; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2017: jogos incompletos: Promotion d'Honneur em 3 grupos (PH Nord 12, PH Sud 12, Championnat des Îles 3 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2018: jogos incompletos: Promotion d'Honneur em 3 grupos (PH Nord 1, PH Sud 1, Championnat des Îles 4 clubes) + barragem com a Super Ligue; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2019: jogos incompletos: Promotion d'Honneur em 3 grupos (PH Nord 1, PH Sud 1, Championnat des Îles 1 clubes) + barragem com a Super Ligue; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2020: jogos incompletos: Promotion d'Honneur em 1 grupo (Championnat des Îles 4 clubes) + playoffs da PH Nord e da PH Sud; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2022: jogos incompletos: Promotion d'Honneur em 5 grupos (PH Nord 10, PH Sud 13, PH Lifou 9, PH Ouvéa 4, Championnat des Îles 6 clubes) + barragem com a Super Ligue; 4 pontos por vitória, 2 por empate e 1 por derrota (PH Nord: 3-1-0)
- 2023: jogos incompletos: Promotion d'Honneur em 3 grupos (PH Nord 1, PH Sud 1, Championnat des Îles 1 clubes) + barragem com a Super Ligue; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2026: jogos incompletos: Promotion d'Honneur em 6 grupos (PH Nord 10, PH Sud 12, PH Lifou 7, PH Maré 5, PH Ouvéa 5, Championnat des Îles 3 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota (PH Nord: 3-1-0)

**Fases e grupos de cada edição com mais de uma fase:**

- 2016: Promotion d'Honneur (grupos, 3 grupos); Barragem (mata_mata, ida_volta)
- 2018: Promotion d'Honneur (grupos, 3 grupos); Barragem (mata_mata, jogo_unico)
- 2019: Promotion d'Honneur (grupos, 3 grupos); Barragem (mata_mata, jogo_unico)
- 2020: Promotion d'Honneur (grupos, 1 grupos); Playoff das PH (grupos, 2 grupos)
- 2022: Promotion d'Honneur (grupos, 5 grupos); Barragem (mata_mata, jogo_unico)
- 2023: Promotion d'Honneur (grupos, 3 grupos); Barragem (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.


**Observações das edições:**

- 2002: PH Nord: 1º AS Poum ("Champions, Promoted" na tabela; a nota da RSSSF diz que subiu o FC Koh, "que terminou em 2º", mas a tabela põe o FC Koh em 3º e o Sporting Ponérihouen em 2º); PH Sud: 1º USC Nouméa, que subiu com o Olympique Nouméa (3º, "promovido no lugar do JS Ouvéa", 2º); sem campeão: não houve decisão entre os grupos (D-31)
- 2002/03: PH Nord: 1º e promovido ASLN Kouaoua (todos os clubes perderam 9 pontos por falta de técnico diplomado); PH Sud: 1º CA Saint-Louis na tabela, mas a RSSSF dá como campeão e promovido o Gaïtcha FC (2º, com um jogo a menos); muitas rodadas só com o calendário; sem campeão: não houve decisão entre os grupos (D-31)
- 2003/04: PH Sud: 1º e promovido CA Saint-Louis; ESN rebaixado; PH Nord: 1º e promovido RS Koumac (o FC Koh, 2º com 9 pontos a menos, e o AO Népoui e o AS Diahot-Bondé foram rebaixados à força, com o AS Méhoué); o JS Paouta desistiu antes do começo; as tabelas finais só têm parte dos números; sem campeão: não houve decisão entre os grupos (D-31)
- 2004/05: PH Sud: 1º Thio Sport; PH Nord: 1º Hienghène Sport, mas nem ele nem o JS Tiéta (2º) cumpriam as condições para a Division d'Honneur, e o Stade Koniambo (3º) foi convidado a subir; a tabela da PH Nord não tem os gols da 5ª rodada; sem campeão: não houve decisão entre os grupos (D-31)
- 2005/06: PH Sud: 1º e promovido AS Lössi (o AS Auteuil foi excluído depois de 3 faltas e os jogos dele do 2º turno foram anulados); PH Nord: 1º e promovido AS Témala-Ouélisse (o AS Paouta foi excluído); só o topo das tabelas finais; sem campeão: não houve decisão entre os grupos (D-31)
- 2006/07: PH Sud: 1º e promovido Gaïtcha FC (Tiga Sport e Olympique rebaixados); PH Nord: campeão e promovido Hienghène Sport (57 pontos; o Stade Koniambo desistiu antes do começo e o JS Tiéta foi rebaixado por W.O.); a PH Nord não tem tabela final (a última é de 25/03); sem campeão: não houve decisão entre os grupos (D-31)
- 2007/08: PH Nord: campeão Hienghène Sport (sem tabela final; o RS Koumac virou AS Grand Nord); PH Sud: 1º e promovido AS Mouli (Mouli Sport), AS Wet rebaixado; a PH Sud só tem o topo da tabela final; fica fora o "AS Wet 2-0 Thio Sport [?]" de 20/10/2007, que a RSSSF põe entre os jogos da PH Sud com "?": o Thio Sport jogava a 1ª divisão (NCL2-002); sem campeão: não houve decisão entre os grupos (D-31)
- 2008/09: PH Nord: 1º e promovido RC Poindimié; PH Sud: 1º e promovido Gaïtcha FC (o JS Maré foi excluído por dívidas e todos os jogos dele anulados); deduções de pontos por falta de treinadores e de times de base; sem campeão: não houve decisão entre os grupos (D-31)
- 2009: PH Nord: 1º e promovido JS Baco (US Gélima rebaixado); PH Sud: 1º e promovido AS Kunié (o JS Ny caiu no lugar do FC Thuahaïck); deduções por falta de árbitros e de times de base; sem campeão: não houve decisão entre os grupos (D-31)
- 2010: só as primeiras rodadas (PH Nord até a 3ª, PH Sud até a 6ª); sem o 1º de cada grupo; o FC Thuahaïck foi excluído da PH Sud e os jogos dele anulados; em 2010 os campeões das PH jogavam um "play-in" com os dois últimos da Super Ligue (Wikipédia em francês), sem fonte dos jogos; sem campeão: não houve decisão entre os grupos (D-31)
- 2013: PH Grande Terre única: subiram os dois primeiros, FC Auteuil e AGJP (a RSSSF não diz a ordem); Championnat des Îles: AS Kirikitr (campeão e promovido); sem jogos nem tabela; sem campeão: não houve decisão entre os grupos (D-31)
- 2014: PH Grande Terre única: 1º e promovido JS Baco, 2º e promovido FC Bélep (o JS Maré saiu depois do 1º turno; a tabela tem as deduções decididas depois do fim); Championnat des Îles: só a final (ES Wacaélé 3-1 FC Lito, a RSSSF escreve "AS Lito"); sem campeão: não houve decisão entre os grupos (D-31)
- 2015: só os promovidos: RC Poindimié e USC Nouméa (Grande Terre; a RSSSF não diz se a PH foi única ou em Nord e Sud) e AS Horizon Patho (campeão do Championnat des Îles); sem jogos nem tabela; sem campeão: não houve decisão entre os grupos (D-31)
- 2016: PH Nord: promovido JS Baco; PH Sud: promovido AGJP (sem tabela); Championnat des Îles: ES Wacaélé (semifinais, 3º lugar e final em Lifou); barragem em ida e volta (março de 2017) entre o ES Wacaélé e o AS Horizon Patho (pior clube das ilhas na Super Ligue): os dois ficaram onde estavam; sem campeão: não houve decisão entre os grupos (D-31)
- 2017: PH Nord: 1º AS Grand Nord (o AS Goa e o FC Mahamaté desistiram no meio e perderam todos os pontos); PH Sud: 1º Thio Sport; Championnat des Îles: Trio Kedeigne; a barragem (FC Bélep, Thio Sport, AS Grand Nord e Trio Kedeigne) foi cancelada porque o FC Bélep e o AS Grand Nord não tiveram licença: subiram Thio Sport e Trio Kedeigne; deduções enormes por falta de árbitros e de times de base; sem campeão: não houve decisão entre os grupos (D-31)
- 2018: PH Nord: campeão JS Baco; PH Sud: campeão Dumbéa FC (sem tabela); Championnat des Îles: ES Wacaélé; barragem em 09/03/2019 (semifinais; só o ES Wacaélé subiu); sem campeão: não houve decisão entre os grupos (D-31)
- 2019: PH Nord: campeão JS Baco; PH Sud: campeão AS Kunié; Championnat des Îles: AS Qanono (a RSSSF tem a classificação de Lifou sem números, o playoff de Lifou e o calendário de Maré, que ficam de fora); barragem em 14/12 (semifinais): subiram JS Baco e AS Kunié, o Trio Kedeigne caiu; sem campeão: não houve decisão entre os grupos (D-31)
- 2020: só os playoffs: PH Nord, campeão e promovido RC Poindimié (semifinais e final); PH Sud, promovido Dumbéa FC (quadrangular); Championnat des Îles 2020/21 (janeiro de 2021): AS Qanono, promovido; os jogos das ilhas antes dele (Qanono 5-0 Trio Sport em Lifou; Étoile de Banoutr 3-1 Perruches na final de Ouvéa) só aqui; sem campeão: não houve decisão entre os grupos (D-31)
- 2022: PH Nord (3-1-0, com bônus administrativos): 1º SC Ponérihouen (US Gélima e AS Grand Nord excluídos); PH Sud: 1º ASC Gaïca (o SC IAAI Dumbéa excluído e os jogos dele anulados); PH Lifou: 1º Trio Kedeigne (o Drehu AC ficou com a 2ª vaga pelo playoff); PH Maré: ES Wacaélé e Central Sport (só os nomes dos 4 clubes, fora: sem tabela nem jogos); PH Ouvéa: 1º Étoile de Banoutr; Championnat des Îles: Trio Kedeigne; barragem em dezembro: o ASC Gaïca subiu; sem campeão: não houve decisão entre os grupos (D-31)
- 2023: PH Nord: campeão RC Poindimié; PH Sud: campeão CA Saint-Louis; Championnat des Îles: Waguelilo Kapital (sem tabelas nem jogos); barragem em 11 e 12/11 em Nouméa: subiu o CA Saint-Louis, caiu o AS Wetr; sem campeão: não houve decisão entre os grupos (D-31)
- 2026: PH Nord (3-1-0): 1º e promovido Frégate Nakéty (o Vook Olympique saiu depois do 1º turno); PH Sud: 1º e promovido FC Bélep (tabela de 01/12/2026, pode faltar rodada; CMO La Foa e AS Mouli saíram depois do 1º turno); PH Lifou: 1º AS Qanono; PH Maré: 1º ES Wacaélé; PH Ouvéa: 1º Inter Bounatcha; Championnat des Îles: AS Qanono, promovido (fonte: footnc.fr); sem campeão: não houve decisão entre os grupos (D-31)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Sem campeão: 2002, 2002/03, 2003/04, 2004/05, 2005/06, 2006/07, 2007/08, 2008/09, 2009, 2010, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2022, 2023, 2026

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2002 | — | — |
| 2002/03 | — | — |
| 2003/04 | — | — |
| 2004/05 | — | — |
| 2005/06 | — | — |
| 2006/07 | — | — |
| 2007/08 | — | — |
| 2008/09 | — | — |
| 2009 | — | — |
| 2010 | — | — |
| 2013 | — | — |
| 2014 | — | — |
| 2015 | — | — |
| 2016 | — | — |
| 2017 | — | — |
| 2018 | — | — |
| 2019 | — | — |
| 2020 | — | — |
| 2022 | — | — |
| 2023 | — | — |
| 2026 | — | — |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ncl-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Identidade dos clubes

Regras em `coleta/ncl-2/clubes_ncl2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Promotion d'Honneur da Nova Caledônia (ncl-2): os da Coupe de Calédonie (ncl-copa, que já
inclui os da ncl-1; coleta/ncl-copa/clubes_copa.py, carregado com importlib) e os que só jogam a PH (EXTRA).

Ordem: ANTES (regras que vêm antes da copa, por grafia e ano), depois a copa, depois REGRAS. Decisões do agente
(23/12/2026), sem fonte que ligue os clubes:
- "AS Wet" e "AS Wetr" da PH Sud até 2010 = "AS Wet" (a separação da ncl-copa: zona Sul x Lifou; a RSSSF de 2007/08
  escreve "AS Wet [aka AS Wetr]" e a de 2009-2010 "AS Wetr"); de 2013 em diante o AS Wetr é o de Lifou (Super Ligue até
  2023, PH Sud em 2026). Pela D-171 (23/12/2026), um clube só: "AS Wetr", da Grande Terre;
- "AS Auteuil" de 2007/08 (um jogo) = FC Auteuil (o mesmo time no mesmo grupo; a tabela só tem o FC Auteuil); o AS
  Auteuil até 2005/06 e o FC Auteuil de 2007/08 em diante ficam separados, como na ncl-1;
- "FC Thuahaïck" (2008/09-2010) separado do "SC Thuahaïck" da copa (2004-2005): nenhuma fonte liga os dois;
- "Frégate Nakety" (PH Nord 2026) é outro clube que o AS Frégate (Nouméa) e o AS Nakéty da copa;
- "UF Païta" (2004/05) separado do AS Païta, do Païta FC e do US Païta 2000;
- "AS Lito" (Îles 2014) e "FC Lito Gaitcha" (Lifou 2022) = "FC Lito" (a tribo de Lito, em Lifou; a copa de 2022 escreve
  "FC Lito"); separado do ASC Gaïca (que jogou a PH Sud de 2022 no mesmo ano);
- "Sporting Ponérihouen" (2002) = SC Ponérihouen; "Olympique Nea" (2017) = Olympique Nouméa; "AS Tonnerre Tchami" (2017)
  = Tonnerre de Tchamba; "Trio Sport Kejëny" = Trio Kedeigne; "ASS Etoile de Banoutr" = Étoile de Banoutr; "UJ Wedrumel"
  = USJ Wédrumel; "SJB Hnathalo" = Saint Jean-Baptiste Nathalo; "Inter Bounaca" = Inter Bounatcha; "ES Nengone" (Maré
  2026) à parte do "CS Nengone" da copa (D-173, 23/12/2026: nenhuma fonte liga os dois; "ES" costuma ser "Entente Sportive");
  o "FC Thuahaïck" fica à parte do "SC Thuahaïck" (D-172); "Central" (Maré 2026) e "Central
  Sport" (Maré 2022) = "Central Sport de la Roche" (o nome completo, que a RSSSF dá em 2016; "Central Sport" já é um
  clube do Taiti no banco); "USPC" = US Pénélo-Cuaden; "ASC Emo" = AS Emo Bélep; "FC Mahamate" (2017) = AS Mahamaté
  (2004/05); "FC Bourail" separado do "AC Bourail" e do "CS Bourail" (3º nível);
- "OC Hmeleck" da PH de Lifou (2022) é outro clube que o "CO/OC Hmeleck Nouméa" da PH Sud do mesmo ano (o da copa):
  "OC Hmeleck (Lifou)". (Conferido em 23/12/2026: a ncl-copa está certa; o jogo da fase de Lifou de 2022 fica nas
  eliminatórias, fora do escopo da copa, e os jogos do OC Hmeleck na copa, 2022 e 2026, são do de Nouméa);
- "AS Weneky" (Ouvéa 2026) = o "Wénéki" da copa (2000; a tribo de Wénéki, em Ouvéa);
- "ES Maré" (PH Grande Terre 2014) = ES Maréenne (a copa já junta as duas grafias em 2012-2013);
- "ESN" (PH Sud 2002/03-2004/05) é outro clube que o "Entente du Sud" ("ES Sud", "E. Sud", PH Sud 2002): em 2009 os dois
  jogam divisões diferentes no mesmo ano; "Thio" em 2002 é o AC Thio (o da tabela), depois o Thio Sport; "Gélima"
  em 2002 é o Entente Gélima, depois o US Gélima;
- times B ("Horizon Patho 2", Maré 2026) são clubes à parte;
- "CMO La Foa 2" (PH Sud 2002/03, um jogo com o AS Wet) = CMO La Foa: é o jogo do CMO na rodada (a tabela só tem o CMO).

Uso: clube(nome, ano) -> nome de exibição (ou None). ano = ano de início da temporada.
```

## 8. O que não deu para coletar

- **Edições sem jogos** (2): 2013, 2015.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Promotion d'Honneur, 2002-2026 (sem 2011, 2012, 2021, 2024, 2025), em duas partes: sem campeão em todas as edições (D-31); 2013 e 2015 só com os promovidos, 2019 e 2023 só com a barragem.
- Identidades sem fonte: AS Wet x AS Wetr, ESN, FC/SC Thuahaïck e ES/CS Nengone (o OC Hmeleck de Lifou e o de Nouméa estão separados; conferido em 23/12: a ncl-copa está certa).
- Tabelas só com o topo em 2003/04-2007/08; a tabela da PH Sud de 2026 é de 01/12/2026.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/ncl-2.md`):

- NCL2-001 (media) E identidade — 2002/03-2010, 2013-2026: O AS Wetr da Super Ligue é da Grande Terre, não de Lifou: (1) newcal2013, a tabela marca '[Lifou]' só no SC Ne Drehu e no AS Qanono, e o Qanono (8º) cai como 'the worst club from Lifou', enquanto o AS Wetr (9º) fica; (2)
- NCL2-002 (media) C clube nas duas divisões — 2007/08: O Thio Sport jogou a Division d'Honneur de 2007/08 (ncl-1: 6º, grupo do rebaixamento; newcal08 linhas 82 e 282). Não está na tabela nem em outro jogo da PH Sud. A própria RSSSF marca o jogo com '[?]'. Não é jogo da PH (p
- NCL2-003 (baixa) C vitória sem placar — 2002-2010: Mesmo defeito do CIV1-014 e do LCA1-007: 'bt' na RSSSF é 'beat', vitória de placar desconhecido, não ausência. Os W.O. de verdade ('forfait', 'dns', 'awarded') já estão separados ('awd' ou 'W.O.: vitória sem placar; RSSS
- NCL2-004 (baixa) E identidade — 2026: A mesma página (newcal2026) escreve 'CS Nengone' na copa (Trio Sport 3-2 CS Nengone, 17/05) e 'ES Nengone' na PH Maré; nenhuma fonte diz que são o mesmo clube. Há também a 'Entente Sportive de Maré' (newcal2009, 3º nível
- NCL2-005 (baixa) E identidade — 2008/09-2010: Há um só Thuahaïck por ano nas páginas: 'SC Thuahaick' (newcal04), 'Thuahaick SC (D2)' (newcal05), 'Thuahaïck (D1)' e 'Thuahaick FC (D1)' (newcal06), 'Thuahaïck' (newcal07), 'FC Thuahaick' (newcal08), 'FC Thuahaïck' (new

## 10. Arquivos e comandos

Código em `coleta/ncl-2/`:

| Arquivo | O que faz |
|---|---|
| `clubes_ncl2.py` | Identidade dos clubes da Promotion d'Honneur da Nova Caledônia (ncl-2): os da Coupe de Calédonie (ncl-copa, que já |
| `importar.py` | Promotion d'Honneur da Nova Caledônia (ncl-2): o 2º nível, abaixo da Division d'Honneur / Super Ligue (ncl-1). Grava o |

- Fontes baixadas: `data/coleta/ncl-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/ncl-2/pacote/`; relatório: `docs/coleta/ncl-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ncl-2/importar.py
python coleta/ncl-2/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py ncl-2 <scratchpad>
python coleta/comum-oceania/documentar.py
```

