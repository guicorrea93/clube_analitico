# Campeonato Guianense (`guy-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/guy-1/pacote/`, do código `coleta/guy-1/` e do relatório `docs/coleta/guy-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 22, de 1977/78 a 2025; 4 sem jogos.
- **Jogos:** 1036 (1014 com placar); **gols:** 3548; **gols com autor:** 469 (13%); **cartões:** 0.
- **Clubes:** 45; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 22 edições; **tabelas publicadas guardadas para conferência:** 140 linhas.
- **No banco:** sim; **último commit do pacote:** e3514d61.
- **Observação da competição:** Campeonato nacional de clubes da Guiana de 1977/78 a 2025, uma edição por título, como a lista de campeões da RSSSF (22 títulos): Champions of Champions (1977/78 a 1992), Carib League (1994/95 a 1997), NBIC (1998), National Football League, Super League e Premier League (2000/01 a 2013/14) e Elite League (2015/16 em diante). Os anos sem campeonato não têm edição.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão da Guiana (guy-1), uma por título, como na lista de campeões da RSSSF (tablesg/guyanachamp.html,
"National Championship"). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: os 22 títulos da lista):

- Champions of Champions (1977/78, 1990, 1991/92, 1992): torneio entre os campeões regionais; 1977/78 e 1990 só com o campeão.
- Carib League (1994/95 a 1997), "considered the national club championship" (nota da lista): 1994/95 e 1995/96 com a página
  (parte dos jogos); 1996 e 1997 só com o campeão (as páginas de 1996 e 1997 são da Carib Brewery League das seleções
  regionais, e os campeões da lista, Omai Gold Seekers e Topp XX, não estão nelas).
- NBIC (1998): o torneio nacional de mata-mata de 1998/99 (final em 24/01/1999, Santos x Conquerors).
- National Football League / GFF Super League / Premier League (2000/01, 2009/10, 2010, 2012, 2012/13, 2013/14): sem os
  torneios classificatórios.
- Elite League (2015/16 a 2025): 2015/16 com o League Genesis e o League Finale como fases e a final entre os dois campeões;
  2016/17 só a fase de liga (o "League Leaders Tournament" e o "Big Four" não valiam o título). Os playoffs de acesso e
  descenso ficam de fora.
- Anos sem campeonato na lista ("not known", "not held") não têm edição; a 2026/27 (guyana2027.html) fica para depois da final.
```

**Edições:** 22, uma por título, como a lista de campeões da RSSSF (`guyanachamp.html`, "National Championship"). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: os 22 títulos): Champions of Champions (1977/78, 1990, 1991/92, 1992), Carib League (1994/95 a 1997, "considered the national club championship"), NBIC (1998, o torneio de 1998/99), National Football League / Super League / Premier League (2000/01 a 2013/14, sem os classificatórios) e Elite League (2015/16 a 2025, sem os playoffs de acesso). Os anos "not known" e "not held" não têm edição; a 2026/27 (`guyana2027.html`) fica para depois da final.

**Clubes:** nomes e identidades no começo de `coleta/guy-1/clubes_guy.py` (Conquerors = Fruta Conquerors; GDF = Guyana Defence Force; Police = Guyana Police Force; Bakewell Topp XX = Topp XX; dois Beacons, o YSM Beacons de Bartica e o Beacon FC de Georgetown). Homônimos de clubes do banco levam o país: Arsenal, Botafogo, Santos e Western Tigers (Guiana).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 11.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (11): 1977/78, 1990, 1991/92, 1992, 1994/95, 1995/96, 1996, 1997, 1998, 2000/01, 2012.
- **Edições com menos jogos que o esperado:** 2012/13 (90 de 87), 2013/14 (121 de 120).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 8 | 63 | 90% | 0% | 25% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2 | 153 | 96% | 0% | 29% | 0% | 0% | 0% | 20% | 0.0 |
| 2010s | 8 | 595 | 100% | 0% | 83% | 0% | 0% | 0% | 17% | 0.0 |
| 2020s | 3 | 225 | 100% | 0% | 60% | 0% | 0% | 0% | 6% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1977/78 a 1990: 0 clubes
- 1991/92: 2 clubes
- 1992 a 1994/95: 10 clubes
- 1995/96: 9 clubes
- 1996 a 1997: 0 clubes
- 1998 a 2000/01: 12 clubes
- 2009/10 a 2012/13: 10 clubes
- 2013/14: 16 clubes
- 2015/16: 8 clubes
- 2016/17: 6 clubes
- 2017/18 a 2025: 10 clubes

**Pontos por vitória:**

- 1977/78 a 2025: 3

**Nome oficial:**

- 1977/78 a 1992: Champions of Champions <ano>
- 1994/95 a 1997: Carib National League <ano>
- 1998: NBIC Football Tournament <ano>
- 2000/01: National Football League <ano>
- 2009/10 a 2010: GFF Super League <ano>
- 2012 a 2012/13: National Football League <ano>
- 2013/14: GFF Premier League <ano>
- 2015/16 a 2025: GFF Elite League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1977/78 a 1990: sem jogos (só a tabela final)
- 1991/92: jogos incompletos; pontos corridos
- 1992: pontos corridos + mata-mata
- 1994/95 a 1995/96: jogos incompletos; pontos corridos + mata-mata
- 1996 a 1997: sem jogos (só a tabela final)
- 1998: pontos corridos + mata-mata
- 2000/01: jogos incompletos; pontos corridos
- 2009/10: pontos corridos + mata-mata
- 2010: pontos corridos
- 2012: jogos incompletos; pontos corridos
- 2012/13 a 2013/14: pontos corridos
- 2015/16: pontos corridos + mata-mata
- 2016/17 a 2025: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1992: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1994/95: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1995/96: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 1998: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2009/10: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015/16: Genesis (liga); Semifinal do Genesis (mata_mata, jogo_unico); Disputa do 3º lugar do Genesis (mata_mata, jogo_unico); Final do Genesis (mata_mata, jogo_unico); Finale (mata_mata, ida_volta); Semifinal do Finale (mata_mata, jogo_unico); Disputa do 3º lugar do Finale (mata_mata, jogo_unico); Final do Finale (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 13 edições
- lista de campeões da RSSSF: 7 edições
- calculada: 2 edições

**Observações das edições:**

- 1977/78: só o campeão (lista da RSSSF, guyanachamp.html): a RSSSF não tem os jogos deste campeonato (a página de 1978 só tem a liga de Georgetown)
- 1990: só o campeão (lista da RSSSF, guyanachamp.html): a RSSSF não tem os jogos deste campeonato (a página de 1990 só tem as ligas regionais)
- 1991/92: jogos incompletos: a página da RSSSF tem só parte dos jogos (a fase final e alguns resultados da 1ª fase)
- 1994/95: jogos incompletos: a página da RSSSF tem só parte dos jogos (a fase final e alguns resultados da 1ª fase)
- 1995/96: jogos incompletos: a página da RSSSF tem só parte dos jogos (a fase final e alguns resultados da 1ª fase)
- 1996: só o campeão (lista da RSSSF, guyanachamp.html): a RSSSF não tem os jogos deste campeonato (a Carib Brewery League 1996 da página guyana97 é das seleções regionais)
- 1997: só o campeão (lista da RSSSF, guyanachamp.html): a RSSSF não tem os jogos deste campeonato (a Carib Brewery League 1997 da página guyana98 é das seleções regionais)
- 2000/01: jogos incompletos: a página da RSSSF tem parte dos jogos da fase final (101 dos 132); a classificação é a tabela publicada
- 2012: jogos incompletos: a página da RSSSF tem só as duas primeiras rodadas e a tabela final (o Top 8 sem resultados)
- 2013/14: pontuação: 3 por vitória; empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (RSSSF guyana2013) (a classificação é a tabela publicada)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Alpha United: 5
- Santos (Guiana): 3
- Fruta Conquerors: 3
- Guyana Defence Force: 3
- Topp XX: 2
- Slingerz FC: 2
- Pele FC: 1
- Western Tigers (Guiana): 1
- Milerock: 1
- Omai Gold Seekers: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1977/78 | Pele FC | — |
| 1990 | Santos (Guiana) | — |
| 1991/92 | Santos (Guiana) | — |
| 1992 | Topp XX | Thomas United |
| 1994/95 | Western Tigers (Guiana) | Topp XX |
| 1995/96 | Milerock | Pele FC |
| 1996 | Omai Gold Seekers | — |
| 1997 | Topp XX | — |
| 1998 | Santos (Guiana) | Fruta Conquerors |
| 2000/01 | Fruta Conquerors | Victoria Kings |
| 2009/10 | Alpha United | Guyana Defence Force |
| 2010 | Alpha United | Milerock |
| 2012 | Alpha United | Western Tigers (Guiana) |
| 2012/13 | Alpha United | Pele FC |
| 2013/14 | Alpha United | Guyana Defence Force |
| 2015/16 | Slingerz FC | Alpha United |
| 2016/17 | Guyana Defence Force | Fruta Conquerors |
| 2017/18 | Fruta Conquerors | Guyana Defence Force |
| 2019 | Fruta Conquerors | Western Tigers (Guiana) |
| 2023 | Guyana Defence Force | Western Tigers (Guiana) |
| 2024 | Guyana Defence Force | Slingerz FC |
| 2025 | Slingerz FC | Guyana Police Force |

**Rebaixados marcados na classificação:** 15 em 8 edições (só onde a tabela publicada marca a queda); quem mais caiu: Victoria Kings (2), Seawall United (1), Amelia's Ward United (1), Uitvlugt (1), Santos (Guiana) (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2000/01: Paradise -1
- 2013/14: Guyana Defence Force +1
- 2013/14: Den Amstel +2
- 2013/14: Grove Hi-Tech +2
- 2013/14: New Amsterdam United +1
- 2013/14: Rosignol United +4
- 2013/14: Silver Shattas +1
- 2013/14: Riddim Squad +2
- 2013/14: Winners Connection +1
- 2013/14: Santos (Guiana) +3
- 2013/14: BV/Triumph United +2
- 2015/16: Slingerz FC -3
- 2019: Milerock -3
- 2019: Victoria Kings -3
- 2023: Fruta Conquerors -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/guy-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2015/16 · guyana2015:381:** tabela acumulada das fases regulares do Genesis e do Finale (sem os playoffs)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 16)

- **1991/92:** Champions of Champions 1991/92 ("national championship"): a página só tem um resultado (Pele lt Santos) e as semifinais sem placar; campeão Santos pela página e pela lista
- **1991/92:** Pele lt Santos: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- **1992:** Champion of Champions 1992, mata-mata entre dez campeões regionais
- **1992:** quartas Topp XX x Pouderoyen "drw" ("aet, Topp XX on pen"): empate sem placar, fica de fora (os empates sem placar não entram)
- **1992:** Topp XX bt Beacons, Thomas United bt Uitvlugt e a final Topp XX bt Thomas United: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- **1994/95:** Carib National League ("considered the national club championship", nota da lista): da 1ª fase em dois grupos, só parte dos resultados; semifinais e final completas
- **1995/96:** Carib National League: só parte dos resultados da 1ª fase; final Milerock bt Pele FC
- **1995/96:** "bt" e "lt": vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- **1998:** NBIC Football Tournament 1998/99 (mata-mata nacional, final em 24/01/1999): a lista o dá como o título de 1998
- **1998:** a página: "it reportedly was Santos' third consecutive title: they also won 1990 and 1991"
- **2000/01:** National Football League ("Federation Cup"), 1ª edição: o torneio classificatório (Qualifying Tournament) fica de fora; a página tem 101 dos 132 jogos do turno final, e a classificação é a tabela publicada
- **2009/10:** GFF Super League 2009: os playoffs classificatórios regionais ficam de fora; fase de liga, semifinais, 3º lugar e final
- **2012:** National Football League 2012: o playoff classificatório fica de fora; a página só tem as duas primeiras rodadas e a tabela final (o "Top 8" está sem resultados): a classificação é a tabela publicada
- **2013/14:** Premier League 2013/14: empate decidido nos pênaltis, e o vencedor ganha um ponto a mais; a tabela dá os empates como "vencidos/perdidos nos pênaltis" ("1/2"), que viram a soma, e o ponto extra entra no ajuste
- **2015/16:** Elite League 2015/16: League Genesis e League Finale (fases da edição, cada uma com fase de liga, semifinais, 3º lugar e final) e o Championship Playoff entre os dois campeões (Slingerz FC 1-0 Alpha United) decide o título; a tabela acumulada (sem os playoffs) fica fora da conferência
- **2016/17:** Elite League 2016/17: só a fase de liga (o campeão é o 1º da tabela); o "League Leaders Tournament" e o "Big Four" ("not for the championship") ficam de fora

### Identidade dos clubes

Regras em `coleta/guy-1/clubes_guy.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão da Guiana: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesg/guyanachamp.html, em data/coleta/guy-1/rsssf/) e as tabelas das páginas de temporada, que dão o nome completo:
- o mesmo clube com outro nome: Conquerors = Fruta Conquerors (tabela de 2000/01: "Fruta Conquerors FC (Georgetown)"); GDF =
  Guyana Defence Force; Police = Police FC = Guyana Police Force FC; Topp XX = Bakewell Topp XX (Linden); Victoria Kings =
  Real Victoria Kings; Den Amstel = Den Amstel Porknockers; Uitvlugt = Uitvlugt FC = Uitvlugt Warriors; Seawall = Seawall
  United; BVTU = BV/Triumph United; Golden Star = Golden Stars; Liquid Goal = Liquid Gold (erro de digitação); GFC =
  Georgetown FC; Paradise = Paradise FC;
- dois "Beacons": o de Bartica (YSM Beacons: "Beacons (Bartica)" em 1992 e na Carib League 1994/95; "YSM Beacons (Bartica)"
  no NBIC) e o de Georgetown (Beacon FC: "Beacons" entre os clubes de Georgetown na Carib League 1995/96; "Beacon FC
  (Georgetown)" e "Beacon G." em 2000/01);
- homônimo de clube do banco leva o país: Arsenal (Guiana) (de New Amsterdam, Berbice), Botafogo (Guiana) (de Linden), Santos
  (Guiana) (de Georgetown) e Western Tigers (Guiana) (de Georgetown).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (4) e com parte dos jogos (5):** 1977/78, 1990, 1996 e 1997 só o campeão; 1991/92, 1994/95 e 1995/96 com a fase final e alguns jogos; 2000/01 e 2012 com a tabela publicada e parte dos jogos.
- **Edições sem jogos** (4): 1977/78, 1990, 1996, 1997.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 4 edições só com o campeão (1977/78, 1990, 1996, 1997); 1996 e 1997: as páginas da Carib Brewery League são das seleções regionais, e os campeões da lista (Omai Gold Seekers, Topp XX) não estão nelas. Fonte que resolveria: Stabroek News / Kaieteur News da época ou a GFF.
- 1991/92, 1994/95 e 1995/96 com parte dos jogos; 2000/01 e 2012 com a tabela publicada e parte dos jogos.
- 2013/14: empates decididos nos pênaltis (ponto extra ao vencedor), no ajuste de pontos.
- Dois Beacons: YSM Beacons (Bartica) e Beacon FC (Georgetown), separados pelo que as páginas dizem de cada ano.
- A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-guy-1/).
- A 2026/27 (guyana2027.html) entra depois da final.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/guy-1.md`):

- GUY1-001 (media) E clubes — 1992; 1994/95; 1998 | 2009/10; 2010; 2012: RSSSF guyana2010, nota da tabela da Super League 2009: "[*] Seawall FC were formerly called Pouderoyen FC". Pela D-29 a (3), troca de nome na mesma região = mesmo clube | SUGESTÃO: um cadastro só ("Seawall United", com "
- GUY1-002 (media) E clubes — 1992; 1998 (e 1994/95, sem jogos): "YSM Beacon" é o nome antigo do clube de GEORGETOWN: o Guyana Chronicle (aniversário de 31 anos do Beacon FC) conta que "In the beginning it was called YSM Beacon, but in 1992 the YSM, meaning Young Socialist Movement, w
- GUY1-003 (media) C jogos (decididos fora de campo) — 1995/96: RSSSF guyana96: "Uitvlugt awd Pele [abandoned at 0-2 in 84' due to Uitvlugt / players refusing to play with a new ball; / awarded to Pele]" e "Cougars abd Uitvlugt [abandoned at 1-2 in 89'; Cougars players / walked off; 
- GUY1-004 (baixa) C jogos (notas) — 2000/01; 2019: RSSSF guyana01: "[abd at 2-1 in 70'; Beacon walked off; / awarded to Beacon due to ineligible / player Topp XX; on appeal awarded loss / to both teams]" (o awd sem gols já é a "derrota para os dois" do plano 2.2: certo; 
- GUY1-005 (media) B fases / F aba Resumo — 2015/16: RSSSF guyana2015 e Wikipédia en 2015-16: o League Finale é fase de liga ("Regular Stage", tabela de 14 jogos), como o Genesis; a causa é eh_mata() (conferir.py), que toma tudo o que começa por "Final" como mata-mata ("Fi
- GUY1-006 (media) B fases / F aba Resumo — 1992; 1998; 1994/95; 1995/96: RSSSF guyana92: Champion of Champions 1992 é mata-mata do começo ao fim ("Round 1", quartas com "bye", semifinal, final); guyana99: NBIC 1998/99 "play for the title in two-legged knock-out system" (Round 1 com "First Leg
- GUY1-007 (media) D artilheiros — 2000/01; 2019 (e 2016/17, 2017/18, 2023, 2024, 2025): Duas fontes se conferem (D-75) em 2000/01: RSSSF guyana01 "Top Scorers: 16 Matthew Pollard (Netrockers)" e Wikipédia en (GFF National Super League, "Best scorers 2000-01 Matthew Pollard Netrockers 16"); e em 2019: RSSSF 
- GUY1-008 (baixa) B rebaixados — 2010; 2016/17: A Wikipédia en marca como rebaixados: 2010 GFF National Super League ("relegated = Bakewell Topp XX, Liquid Gold"); 2016-17 GFF Elite League (Topp XX e Monedderlust "R"). A RSSSF não marca: na tabela de 2010 não há "Rele
- GUY1-009 (baixa) B classificação (ajuste) — 2000/01: RSSSF guyana01, tabela final: "11.Paradise FC 22 7 2 13 22-52 22 (?)": a própria página põe dúvida nos 22 pontos (a conta dá 23), sem falar de punição; Victoria Kings e Camptown com "[15 2 5 47?]" (outra campanha possíve
- GUY1-010 (baixa) B classificação — 1991/92; 1994/95; 1995/96: RSSSF guyana95: semifinais completas (Topp XX 1-0 Thomas United, Western Tigers 3-0 Pele); a D-37 manda pódio só com campeão e vice em tabela parcial, então a classificação curta está certa, mas o painel vai mostrar os c
- GUY1-011 (baixa) A edições (nome) — 2009/10: RSSSF guyana2010: "Guyana Football Federation Super League 2009" (jogos de agosto a 29/11/2009); Stabroek News 01/12/2009 "Alpha United hammer GDF to take Super League title" (a final de 29/11/2009). O rótulo 2009/10 é o
- GUY1-012 (baixa) E clubes (cidade) — 2012 a 2025: Den Amstel é uma vila da costa oeste do Demerara, não Pouderoyen; a Wikipédia en (GFF Elite League, "2023 teams") dá "Uitvlugt" como local e a de 2013-14 "Uitvlugt Community Centre Ground" | SUGESTÃO: cidade "Den Amstel"
- GUY1-013 (baixa) A ficha / relatório — 2012/13; 2013/14: São jogos A MAIS (3 "não jogados" em 2012/13 e o jogo recusado de 2013/14), o mesmo texto do DOM1-015 (documentar.py); o pacote atual é do e3514d61 | SUGESTÃO: "com mais jogos que o esperado" (ou "jogos não disputados in

## 10. Arquivos e comandos

Código em `coleta/guy-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão da Guiana para data/coleta/guy-1/rsssf/: a lista de campeões |
| `clubes_guy.py` | Identidade dos clubes da 1ª divisão da Guiana: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão da Guiana (guy-1), uma por título, como na lista de campeões da RSSSF (tablesg/guyanachamp.html, |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão da Guiana, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão da Guiana e grava o pacote em data/coleta/guy-1/pacote/ e o relatório em docs/coleta/guy-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão da Guiana nas páginas da RSSSF (data/coleta/guy-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Na Guiana não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/guy-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-guy-1/`.
- Pacote: `data/coleta/guy-1/pacote/`; relatório: `docs/coleta/guy-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/guy-1/baixar_rsssf.py
python coleta/guy-1/importar.py
python coleta/guy-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py guy-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

