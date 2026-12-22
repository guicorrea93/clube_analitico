# Campeonato Vicentino (`vin-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/vin-1/pacote/`, do código `coleta/vin-1/` e do relatório `docs/coleta/vin-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 19, de 1961 a 2026; 3 sem jogos.
- **Jogos:** 768 (749 com placar); **gols:** 2711; **gols com autor:** 228 (8%); **cartões:** 0.
- **Clubes:** 34; **artilheiros:** 1 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 19 edições; **tabelas publicadas guardadas para conferência:** 202 linhas.
- **No banco:** sim; **último commit do pacote:** b4f244c8.
- **Observação da competição:** Campeonato nacional de clubes de São Vicente e Granadinas (Premier Division) de 1961 a 2026, uma edição por título da lista de campeões da RSSSF (17 títulos), e os campeonatos de 2007/08 e 2020/21, abandonados sem campeão. Os campeonatos regionais da mesma lista ficam de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de São Vicente e Granadinas (vin-1), uma por título do campeonato nacional de clubes, como na lista
da RSSSF (tabless/stvinchamp.html, "National Club Championship", 17 títulos de 1961 a 2026). Escopo aprovado pelo Guilherme
em 16/12/2026 (opção A):

- os 17 títulos e os dois campeonatos abandonados (2007/08 e 2020/21), com os jogos da página e sem campeão;
- 1961, 2012 e 2014/15 só com o campeão (sem página, ou a página só diz o campeão); "not known" e "not held" sem edição;
- de cada página só o campeonato nacional (Premier Division; 1998/99 o "Hairoun Club Championship"; 2003/04 a "System 3
  National League", que a lista dá ao Hope International); os campeonatos regionais, a 1ª e a 2ª divisões e as copas ficam
  de fora.
```

**Edições:** 19, uma por título do campeonato nacional, como a lista de campeões da RSSSF (`stvinchamp.html`, 17 títulos de 1961 a 2026; os anos "not known" e "not held" sem edição), e os campeonatos de 2007/08 e 2020/21, abandonados sem campeão. Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página só o campeonato nacional (Premier Division); os campeonatos regionais da lista, a 1ª e a 2ª divisões e as copas ficam de fora.

**Clubes:** nomes e identidades no começo de `coleta/vin-1/clubes_vin.py` (sem os nomes de patrocinador: Nemwil Hope International = Hope International, Universal Mufflers Samba = Samba...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 7.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (12): 1961, 1998/99, 2003/04, 2004/05, 2005/06, 2009/10, 2010/11, 2012, 2013/14, 2014/15, 2016, 2018/19.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 1 | 3 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 5 | 104 | 65% | 0% | 0% | 0% | 0% | 0% | 4% | 0.0 |
| 2010s | 8 | 389 | 96% | 0% | 99% | 0% | 0% | 0% | 12% | 0.0 |
| 2020s | 4 | 272 | 100% | 0% | 100% | 0% | 0% | 0% | 4% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1961: 0 clubes
- 1998/99: 4 clubes
- 2003/04: 9 clubes
- 2004/05: 2 clubes
- 2005/06: 9 clubes
- 2007/08: 16 clubes
- 2009/10: 12 clubes
- 2010/11: 11 clubes
- 2012: 0 clubes
- 2013/14: 15 clubes
- 2014/15: 0 clubes
- 2016: 14 clubes
- 2017 a 2019/20: 12 clubes
- 2020/21: 10 clubes
- 2022/23: 9 clubes
- 2024/25 a 2026: 10 clubes

**Pontos por vitória:**

- 1961 a 2026: 3

**Nome oficial:**

- 1961 a 2026: Campeonato de São Vicente e Granadinas <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1961: sem jogos (só a tabela final)
- 1998/99: jogos incompletos; pontos corridos + mata-mata
- 2003/04 a 2005/06: jogos incompletos; pontos corridos
- 2007/08: pontos corridos
- 2009/10 a 2010/11: jogos incompletos; pontos corridos
- 2012: sem jogos (só a tabela final)
- 2013/14: jogos incompletos; pontos corridos
- 2014/15: sem jogos (só a tabela final)
- 2016: jogos incompletos; pontos corridos
- 2017: pontos corridos
- 2018/19: jogos incompletos; pontos corridos
- 2019/20 a 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1998/99: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 2013/14: Primeira fase (liga); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 13 edições
- lista de campeões da RSSSF: 6 edições

**Observações das edições:**

- 1961: só o campeão (lista da RSSSF, stvinchamp.html): a RSSSF não tem os jogos desta temporada
- 1998/99: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2003/04: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2004/05: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2005/06: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2007/08: campeonato abandonado (lista da RSSSF: "apparently abandoned"), sem título; a classificação é a tabela da página
- 2009/10: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2010/11: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2012: só o campeão (lista da RSSSF, stvinchamp.html): a RSSSF não tem os jogos desta temporada
- 2013/14: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2014/15: só o campeão (lista da RSSSF, stvinchamp.html): a RSSSF não tem os jogos desta temporada
- 2016: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2018/19: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2020/21: campeonato abandonado (lista da RSSSF: "abandoned"), sem título; a classificação é a tabela da página no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Hope International: 4
- Avenues United: 4
- BESCO Pastures: 2
- System 3: 2
- Eagles: 1
- Camdonia Chelsea: 1
- Samba: 1
- Jebelle: 1
- North Leeward Predators: 1
- Sem campeão: 2007/08, 2020/21

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1961 | Eagles | — |
| 1998/99 | Camdonia Chelsea | Hope International |
| 2003/04 | Hope International | System 3 |
| 2004/05 | Samba | — |
| 2005/06 | Hope International | System 3 |
| 2007/08 | — | — |
| 2009/10 | Avenues United | System 3 |
| 2010/11 | Avenues United | — |
| 2012 | Avenues United | — |
| 2013/14 | BESCO Pastures | Avenues United |
| 2014/15 | Hope International | — |
| 2016 | System 3 | Bequia United |
| 2017 | Avenues United | System 3 |
| 2018/19 | BESCO Pastures | North Leeward Predators |
| 2019/20 | Hope International | North Leeward Predators |
| 2020/21 | — | — |
| 2022/23 | Jebelle | North Leeward Predators |
| 2024/25 | North Leeward Predators | Hope International |
| 2026 | System 3 | Layou FC |

**Rebaixados marcados na classificação:** 17 em 8 edições (só onde a tabela publicada marca a queda); quem mais caiu: Greggs (2), Largo Height (2), SV United (2), Bequia United (2), Cane End (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2009/10: Cane End -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/vin-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **stvin2010 · 112:** «Digicel Jebelle  FC» → «Digicel Jebelle FC»: espaço duplo no nome

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 36)

- **2005/06:** Hope International 3-1 Samba (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Hope International 4-1 Stingers (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Hope International 0-0 Prospect United (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Hope International 3-0 System 3 (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Hope International 1-0 SVG Under-20 (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Hope International 0-0 Buccament Bay Warriors (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Hope International 4-0 Hotspurs (São Vicente) (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Hope International None-None Rose Place (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)
- **2005/06:** Samba 4-0 Stingers (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Samba 0-0 Prospect United (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Samba 0-1 System 3 (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Samba 2-1 SVG Under-20 (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Samba 1-0 Buccament Bay Warriors (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Samba 1-0 Hotspurs (São Vicente) (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Samba None-None Rose Place (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)
- **2005/06:** Stingers 2-2 Prospect United (, rsssf:stvin06:20) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Stingers 2-1 System 3 (, rsssf:stvin06:20) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Stingers 0-0 SVG Under-20 (, rsssf:stvin06:20) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Stingers 1-0 Buccament Bay Warriors (, rsssf:stvin06:20) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Stingers None-None Hotspurs (São Vicente) (, rsssf:stvin06:20) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)
- **2005/06:** Stingers 3-0 Rose Place (, rsssf:stvin06:20) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Prospect United 2-0 System 3 (, rsssf:stvin06:21) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Prospect United 1-1 SVG Under-20 (, rsssf:stvin06:21) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Prospect United 2-1 Buccament Bay Warriors (, rsssf:stvin06:21) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Prospect United 1-1 Hotspurs (São Vicente) (, rsssf:stvin06:21) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Prospect United None-None Rose Place (, rsssf:stvin06:21) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)
- **2005/06:** System 3 None-None SVG Under-20 (, rsssf:stvin06:22) grade de resultados do 1º turno (Cross-Table): mando não informado; "F" para os dois na grade: não jogado
- **2005/06:** System 3 3-1 Buccament Bay Warriors (, rsssf:stvin06:22) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** System 3 5-0 Hotspurs (São Vicente) (, rsssf:stvin06:22) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** System 3 1-0 Rose Place (, rsssf:stvin06:22) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** SVG Under-20 3-1 Buccament Bay Warriors (, rsssf:stvin06:23) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** SVG Under-20 2-1 Hotspurs (São Vicente) (, rsssf:stvin06:23) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** SVG Under-20 None-None Rose Place (, rsssf:stvin06:23) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)
- **2005/06:** Buccament Bay Warriors 2-0 Hotspurs (São Vicente) (, rsssf:stvin06:24) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Buccament Bay Warriors 3-3 Rose Place (, rsssf:stvin06:24) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2005/06:** Hotspurs (São Vicente) None-None Rose Place (, rsssf:stvin06:25) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2010/11 · stvin2011:46:** tabela dos resultados conhecidos (1 ou 2 jogos por clube): não é a classificação

### Divergências entre fontes já explicadas (`EXPLICACOES`, 10)

- **1998/99:** o "Hairoun Club Championship": as semifinais, a final e a classificação final (só a ordem dos 5 primeiros)
- **2003/04:** a "System 3 National League", que a lista dá ao Hope International: a página só tem os 16 jogos do System 3 e o total dele (2º); a "Guinness Club Championship" da mesma página (campeão Samba), que a página não sabe ligar ao campeonato, fica de fora; o System 3 tem dois jogos com a data de 05/02/2004 (a página repete a data)
- **2004/05:** a página só tem um jogo (Samba 1-0 Buccament Warriors) e o campeão
- **2005/06:** os jogos do 1º turno saem da grade de resultados ("Cross-Table (first half season only)"), com cada jogo uma vez, sem o mando e sem data; "F" na grade = W.O.; a classificação é a tabela final da página
- **2007/08:** campeonato abandonado ("apparently abandoned"): parte dos jogos e a tabela da página, sem campeão; os jogos preliminares ("probably not part of league") ficam de fora
- **2010/11:** a página tem parte dos jogos e uma tabela só dos resultados conhecidos (fora da classificação); a seleção sub-20 do país jogou (a página não sabe se valia para a tabela)
- **2013/14:** fase de zonas (Zone A e B, tabelas da página) e Super 8 (parte dos jogos; a página não tem a tabela final): campeão BESCO Pastures; a classificação vai pela fase alcançada
- **2016:** a "Final Table" só tem os 4 primeiros (13 jogos); os outros entram pela tabela de abril, na ordem dela
- **2018/19:** a página tem 127 dos 132 jogos e gols que não fecham com a tabela: a classificação é a tabela final
- **2020/21:** campeonato abandonado depois de 4 rodadas (pandemia de covid-19), sem campeão

### Identidade dos clubes

Regras em `coleta/vin-1/clubes_vin.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de São Vicente e Granadinas: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tabless/stvinchamp.html, em data/coleta/vin-1/rsssf/) e as páginas das temporadas (a cidade vem delas, entre parênteses;
sem cidade na página, fica vazia). Os nomes de patrocinador saem ("Nemwil", "Universal Mufflers", "Digicel", "JG & Sons",
"BESCO", "ECGC", "Metrocint General", "St Vincent Motors", "General Marine Agency", "Toni/Tony Store", "Pepsi"):
- Hope International = Nemwil Hope International = Nemwil = Hope (Kingstown); Avenues United = Avenues (Kingstown);
  Camdonia Chelsea = Chelsea (Lowmans); System 3 = System 3 FC = System 3 Sports Academy = St Vincent Motors S.3; Samba =
  Universal Mufflers Samba FC; Buccament Bay Warriors = Buccament Warriors; Jebelle = JeBelle = Je Belle = Digicel Jebelle(s)
  (Kingstown); Stingers = JG Stingers = JG & Sons Stingers; Hotspurs = Hot Spurs; Jugglers = Toni Store Jugglers = Tony Store
  Jugglers = Toni Store; Prospect United = Prospect; Greggs = Greiggs; Pride and Joy = Richland Park Pride and Joy; Cane End =
  Cane End United; Doves = Dove; K&R Strikers; Mespo United = ECGC Mespo United (Mesopotamia); Frenches;
- BESCO Pastures = Pastures United (2007/08: o mesmo clube, com o patrocinador depois); Predators = Predators of Fitz Hughes =
  North Leeward Predators (Fitz Hughes fica no North Leeward: a lista de campeões dá "North Leeward Predators"; o "North
  Leeward" de 2013/14 também); Parkside Rollers = Parkside Rollerz = Parkside Rovers (2013/14) = Parkside; Pepsi (Sion Hill,
  1998/99) = Sion Hill; Bequia United = Bequia, separado do United Force e do Zodiac (também de Bequia);
- a seleção sub-20 do país jogou o campeonato ("Under-20" em 2003/04 e 2005/06, "National U-20" em 2010/11): "SVG Under-20";
- homônimo de clube do banco leva o país: Hotspurs (São Vicente).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (3) e com parte dos jogos (9):** 1961, 2012 e 2014/15 só com o campeão; até 2018/19 as páginas têm só parte dos jogos.
- **Edições sem jogos** (3): 1961, 2012, 2014/15.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1961, 2012 e 2014/15 só com o campeão; 1998/99, 2003/04, 2004/05, 2005/06, 2009/10, 2010/11, 2013/14, 2016 e 2018/19 com parte dos jogos. Fonte que resolveria: a SVGFF (St. Vincent and the Grenadines Football Federation) ou o Searchlight / The Vincentian da época.
- 2003/04: a "System 3 National League" (só os jogos do System 3); 2005/06: o 1º turno pela grade de resultados (EXTRAS). 2007/08 e 2020/21: abandonados, sem campeão.
- Identidades: sem os nomes de patrocinador; BESCO Pastures = Pastures United (o ogol também); North Leeward Predators = Predators of Fitz Hughes = North Leeward; a seleção sub-20 do país ("SVG Under-20") jogou o campeonato.
- Os campeonatos regionais da lista ficam de fora. A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-vin-1/).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/vin-1.md`):

- VIN1-001 (alta) A títulos 2003/04 a 2005/06 — 2003/04; 2004/05; 2005/06: As três edições são UM campeonato só, a 1ª National League (Premiership), de nov/2004 a 2005, e o título de 2004 é de outro torneio. Searchlight 30/04/2004 e 07/05/2004: a "2004 Guinness National Club Championship" (28 c
- VIN1-002 (alta) B rebaixados — 2016: A "Final Table" da stvin2016 tem as linhas "11.Toni's Store Jugglers Relegated" e "12.Prospect United Relegated" (sem números), com Parkside e Dove, e "NB: top level reduced to 12 clubs for 2016/17". O Searchlight de 29/
- VIN1-003 (media) B classificação — 2016: Searchlight 29/04/2016 dá a ordem final dos 13 jogos: "Je Belle 5th; Sion Hill 6th, Avenues 7th, Pastures 8th, Greiggs 9th and SV United 9th" (o 2º "9th" é o 10º). Os 4 primeiros (System 3 32, Bequia 28, Hope 26, Camdoni
- VIN1-004 (media) B classificação e jogos — 2013/14: Searchlight 21/01/2014: Pastures campeão com 16 pts no Super 8, Avenues 2º ("had to settle for second"), "System 3 placed third with 13 points", "Campdonia Chelsea finished fourth with 12 points, as they laced Layou 8-2 
- VIN1-005 (media) C jogos (fonte nova) — 2014/15: O cache do ogol que a coleta baixou (data/cache/ogol-vin-1/78880.json, edição "2014/15") tem 77 jogos de 13/09 a 05/12/2014: as zonas (7 rodadas, 49 jogos) e o Super 8 completo (28 jogos, de 02/11 a 05/12/2014). A soma d
- VIN1-006 (media) A dados de edições só com o campeão — 2010/11; 2012: 2012: Searchlight 21/12/2012: Avenues e BESCO Pastures terminam com 16 pts e o Avenues fica com o título pelo saldo; "Layou closed out the top three with 15 points from their eight matches". 2010/11: Searchlight 12/04/20
- VIN1-007 (media) D artilheiros — 2010/11: A página só tem 10 jogos da temporada (de 66) e nenhuma lista de artilheiros; a contagem de 10 jogos não é o artilheiro da liga (LCA1-003, ZAM1-012) e é uma fonte só (D-75). Nenhuma temporada da vin-1 tem duas fontes que
- VIN1-008 (media) C jogos fora do pacote — 2018/19: A stvin2018, em "Moved Matches", tem "[Mar 9] Camdonia Chelsea drw Bequia United": empate sem placar, que ficou fora (defeito comum ATG1-006: os "drw" não entram, e os "bt/lt" entram). É um dos 5 jogos que faltam para os
- VIN1-009 (baixa) C W.O. que são vitórias sem placar — 2013/14; 2018/19: A página escreve "bt"/"lt" (venceu/perdeu, placar não conhecido), não W.O.: é o CIV1-014/LCA1-007 herdado. O de 2014 tem placar no Searchlight (0-3, VIN1-004). Dois têm o placar provável na página ("[2-1?]" e "[2-4?]"). 
- VIN1-010 (baixa) C observação de jogo — 2024/25: Na stvin2025 a nota do SV United x Avenues continua em duas linhas à direita dos jogos de baixo: "[awarded 0-3; originally 4-2, SV United fielded ineligible player]". O fim da nota foi para o jogo do Jebelle, e "player]"
- VIN1-011 (baixa) C datas — 2009/10; 2013/14; 2017: A página dá intervalos: "[Nov 14,15]" (stvin2010) e "[Jul 22-23?]" (stvin2017); o leitor guardou o 1º dia (ATG1-013 herdado). O replay de 2013/14 tem "[Jan 12?]". | SUGESTÃO: nesses 7 jogos, data vazia ou o 1º dia com a 
- VIN1-012 (baixa) B fases — 1998/99: A stvin98 chama de "Semifinals (?)": é mata-mata de jogo único, como a final. É o "mata-mata lido como liga" (GUY1-006, PUR1-012). A classificação já segue a "Final Ranking" da página. | SUGESTÃO: fase "Semifinal" (mata_
- VIN1-013 (baixa) E clubes (fonte) — 1961: O título de 1961 vem da RSSSF (stvin61: "St Vincent championship 1961 (Verall Shield): Eagles", e stvinchamp); a lista da Wikipédia en começa em 1998-99 (como o ATG1-015). | SUGESTÃO: "rsssf:Eagles:1961"; fonte: https://
- VIN1-014 (baixa) F textos da ficha — : O banco local já tem a vin-1 igual ao pacote (revisao/VIN1/pacote_banco_site.txt) e o commit é b4f244c8. A Wikipédia en dá Samba em 2003-04 (o pacote dá Hope): a conferência com ela não foi feita. 9 edições têm parte dos

## 10. Arquivos e comandos

Código em `coleta/vin-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de São Vicente e Granadinas para data/coleta/vin-1/rsssf/: a lista de campeões |
| `clubes_vin.py` | Identidade dos clubes da 1ª divisão de São Vicente e Granadinas: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de São Vicente e Granadinas (vin-1), uma por título do campeonato nacional de clubes, como na lista |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de São Vicente e Granadinas, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de São Vicente e Granadinas e grava o pacote em data/coleta/vin-1/pacote/ e o relatório em docs/coleta/vin-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de São Vicente e Granadinas nas páginas da RSSSF (data/coleta/vin-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Antígua e Barbuda não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/vin-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-vin-1/`.
- Pacote: `data/coleta/vin-1/pacote/`; relatório: `docs/coleta/vin-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/vin-1/baixar_rsssf.py
python coleta/vin-1/importar.py
python coleta/vin-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py vin-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

