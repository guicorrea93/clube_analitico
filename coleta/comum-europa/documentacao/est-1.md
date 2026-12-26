# Campeonato Estoniano (`est-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/est-1/pacote/` e do importador `coleta/est-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/est-1.md`.

## 1. O que temos

- **Edições:** 55, de 1921 a 2026.
- **Jogos:** 5733; **gols:** 19489; **gols com autor:** 4495 (23%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 61; **artilheiros:** 35 temporadas com artilheiro (37 linhas, com empates).
- **Classificação final:** 55 temporadas; **rodada a rodada:** 29 temporadas.
- **Tabelas publicadas guardadas para conferência:** 954 linhas, de 94 tabelas.
- **Observação da competição:** Os títulos da Estônia independente: o campeonato do entreguerras (mata-mata de 1921 a 1928, liga de 1929 a 1939/40) e a Meistriliiga desde 1992 (a primavera de 1992, outono-primavera de 1992/93 a 1997/98, o outono de transição de 1998 e ano civil desde 1999). Fora a guerra e a liga da RSS da Estônia (1941-1991).

## 2. Fontes e regras

**Fontes:**

- Wikipédia em estoniano: os jogos do mata-mata de 1921 a 1928 ("1924. aasta Eesti jalgpalli meistrivõistluste 1. klass", pelo interlink do artigo em inglês), com a data, o estádio, o público, o árbitro e os autores dos gols (`coleta/est-1/wiki_et.py`); em 1928, só a final do Liiduklass;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1929 a 1998, sem datas; desde 1999, conferência jogo a jogo do ogol) e as tabelas (ordem oficial, punições, notas); o desempate Flora 5-2 Norma de 1993/94, pela ficha;
- RSSSF: a esthist.html (as tabelas de 1929 a 1939/40 e os jogos do mata-mata, para conferir), as tabelas de resultados de 1992 a 1996/97 (base de 1992, com cada jogo uma vez; 3º placar de 1992/93 a 1996/97), as rodadas desde 1997/98 (a rodada, a data e os autores dos gols quando a conta fecha com o placar; o voto na conferência do ogol), as tabelas dos play-offs de 2020 e 2021, a lista de campeões (estchamp.html) e a de artilheiros (esttops.html). O encoding varia de página para página (UTF-16, UTF-8, cp1252): `texto_rsssf` lê os três;
- ogol (zerozero, "liga-estoniana"): base dos jogos desde 1999, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada; as edições de antes vêm vazias. Calendários em `data/cache/ogol-est-1/`.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução, exclusão e desclassificação não são queda; `NAO_REBAIXADOS`, com a fonte). Pontos: 2 por vitória até 1993/94; 3 desde 1994/95.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 50 tabelas, confronto direto em 5, número de vitórias em 3, média de gols em 1).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 108 tabelas fecham com os jogos e 10 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1932, 1921, 1922, 1923, 1924, 1925, 1926, 1927, 1928.
- Temporadas com alguma tabela divergente: 1932, 1933, 1935, 1938/39, 1939/40, 1994/95, 1997/98, 2001, 2007.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1920s | 63 | 73% | 22% | 0% | 68% | 27% | 67% | 0% | 64% | 0.0 |
| 1930s | 363 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 844 | 25% | 0% | 30% | 0% | 0% | 0% | 0% | 11% | 0.0 |
| 2000s | 1460 | 100% | 76% | 100% | 0% | 0% | 0% | 0% | 60% | 0.0 |
| 2010s | 1800 | 100% | 96% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1203 | 100% | 100% | 97% | 0% | 0% | 0% | 0% | 24% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1929: 6 clubes
- 1930: 4 clubes
- 1931 a 1934: 6 clubes
- 1935 a 1939/40: 8 clubes
- 1992: 14 clubes
- 1992/93 a 1993/94: 12 clubes
- 1994/95 a 2004: 8 clubes
- 2005 a 2026: 10 clubes
- 1921 a 1922: 4 clubes
- 1923: 3 clubes
- 1924: 4 clubes
- 1925: 6 clubes
- 1926 a 1927: 9 clubes
- 1928: 2 clubes

**Pontos por vitória:**

- 1929 a 1993/94: 2
- 1994/95 a 2026: 3
- 1921 a 1928: 2

**Nome oficial:**

- 1929 a 1930: Campeonato Estoniano (Liiduklass)
- 1931 a 1939/40: Campeonato Estoniano
- 1992 a 2026: Meistriliiga
- 1921 a 1923: Campeonato Estoniano (A-klass)
- 1924 a 1927: Campeonato Estoniano (1. klass)
- 1928: Campeonato Estoniano (Liiduklass)

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1992: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1993/94: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1994/95: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1995/96: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1996/97: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 1997/98: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2020: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo intermediário (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2021: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1921: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1922: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1923: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1924: Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1925: Eliminatória (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1926: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1927: Rodada preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1928: Final (mata_mata, jogo_unico)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 42 temporadas
- jogo único; empate, jogo extra: 19 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 7 temporadas
- pontos, confronto direto, saldo de gols: 5 temporadas
- pontos, número de vitórias, saldo de gols: 3 temporadas
- eliminação dupla: o clube sai depois da segunda derrota: 2 temporadas
- pontos, média de gols (goal average): 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1994/95: pontos de bônus levados do outono para a primavera (a metade dos pontos da 1ª fase, pela tabela publicada) (em ajuste_pontos): Flora (Tallinn) 17; Lantana Tallinn 17; Narva Trans 13; Tallinna Sadam 13; Eesti Põlevkivi Jõhvi 9; Norma Tallinn 5
- 1995/96: pontos de bônus levados do outono para a primavera (a metade dos pontos da 1ª fase, pela tabela publicada) (em ajuste_pontos): Lantana Tallinn 17; Flora (Tallinn) 11; TVMK 10; Tallinna Sadam 11; Narva Trans 11; Pärnu Tervis 9
- 1996/97: pontos de bônus levados do outono para a primavera (a metade dos pontos da 1ª fase, pela tabela publicada) (em ajuste_pontos): Lantana Tallinn 18; Flora (Tallinn) 15; Tallinna Sadam 8; Pärnu Tervis 11; TVMK 11; Narva Trans 10
- 1997/98: pontos de bônus levados do outono para a primavera (a metade dos pontos da 1ª fase, pela tabela publicada) (em ajuste_pontos): Flora (Tallinn) 19; Tallinna Sadam 16; Lantana Tallinn 10; Narva Trans 8; Viljandi Tulevik 10; TVMK 7
- 2022: punições: Tallinna Legion -4 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Flora (Tallinn): 16
- Levadia Tallinn: 12
- Tallinna Sport: 9
- Estonia Tallinn: 5
- ESS Kalev Tallinn: 2
- Norma Tallinn: 2
- Lantana Tallinn: 2
- Nõmme Kalju: 2
- Tallinna JK: 2
- Tartu Olümpia: 1
- TVMK: 1
- FCI Tallinn: 1

**Rebaixamentos:** 50 no total; quem mais caiu: Kuressaare (5), Tallinna Kalev (4), Kohtla-Järve Lootus (3), Võitleja Narva (2), Narva THK (2).

**Punições em pontos:**

- 2022: Tallinna Legion -4

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/est-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1992 · Pärnu JK:** desistiu do campeonato de 1992/93, o que manteve o Viljandi na liga (RSSSF, est92.html: "as Pärnu JK withdrew from the 1992/93 championship, Viljandi JK stayed in Meistriliiga")
- **1992/93 · Kohtla-Järve Keemik:** desistiu do campeonato de 1993/94, o que manteve o Kalev Sillamäe na liga (RSSSF, est93.html: "As Keemik Kohtla-Järve withdrew from 1993/94 championship, Kalev Sillamäe stayed in Meistriliiga"; Wikipédia: "Keemik were disbanded after the season")
- **1992/93 · Vigri Tallinn:** comprado em 1993 por Sergei Belov para formar o FC Tevalte, que jogou 1993/94 (Wikipédia, artigo FC Lantana Tallinn: "In 1993 Sergei Belov purchased KSK Vigri to establish FC Tevalte"; o Tevalte tem o link do FC Lantana Tallinn)
- **1993/94 · TVMK:** a licença do Nikol passou ao novo Lantana-Marlekor de 1994/95 (Wikipédia, artigo FC Lantana Tallinn: "he went on to establish a new club using FC Nikol license"); o TVMK voltou em 1995/96, como Tevalte-Marlekor, com a vaga devolvida ao Tevalte
- **1996/97 · Vall Tallinn:** vendeu a vaga na Meistriliiga ao FC Lelle (RSSSF, est97.html: "Vall Tallinn had financial problems, sold its Master League place to FC Lelle (2nd level), who were then renamed Lelle SK")
- **1996/97 · Pärnu Tervis:** o Lelle SK (o antigo Tervis Pärnu) mudou-se para Viljandi e passou a ser o Tulevik Viljandi (RSSSF, est97.html: "Lelle SK moved to Viljandi and are now Tulevik Viljandi")
- **1998 · Tallinna Sadam:** fundiu-se com o Levadia Maardu antes de 1999 (RSSSF, est99.html: "Before the 1999 season, Tallina Sadam and FC Levadia Maardu merged")
- **1999 · Lantana Tallinn:** dissolvido antes de 2000 (RSSSF, est00.html: "Before the 2000 season, FC Lantana Tallinn dissolved and were replaced by FC Lootus")
- **2003 · Levadia II:** vendeu a licença da Meistriliiga ao JK Merkuur Tartu (RSSSF, est04.html: "FC Levadia Tallinn sold their license to JK Merkuur Tartu")
- **2005 · Valga:** passou a se chamar FC Warrior Valga (RSSSF, est06.html: "FC Valga were renamed FC Warrior Valga"); a Wikipédia tem artigos diferentes para os dois (identidade 1)
- **2006 · Tartu Merkuur:** fundiu-se com o Tammeka, que ficou com a vaga como Maag Tammeka (RSSSF, est06.html: "following merger of Maag and Tammeka"; Wikipédia, artigo Tartu JK Merkuur)
- **2008 · TVMK:** ficou sem licença para 2009 por problemas financeiros e foi posto em 10º na tabela oficial, embora tenha terminado em 3º em campo (Wikipédia: "the Estonian Football Association decided not to grant TVMK a license ... the club itself was dropped to 10th place"; RSSSF, est08.html: 10º, "Relegated"); o rebaixamento à força não é queda em campo (D-18)
- **2010 · Viljandi Tulevik:** passou a se chamar FC Viljandi (RSSSF, est2011.html: "JK Tulevik Viljandi were renamed FC Viljandi"); a Wikipédia tem artigos diferentes para os dois (identidade 1)
- **2012 · Viljandi:** desistiu de 2013, o que manteve o Tammeka na liga (RSSSF, est2012.html: "FC Viljandi later withdrew for 2013 ... because of this, Tartu JK Tammeka remained in Meistriliiga")
- **2016 · Pärnu Linnameeskond:** dividido nos clubes que o formaram, com o Vaprus herdando a vaga (RSSSF, est2017.html: "Pärnu linnameeskond ... split into its original parts, with Pärnu JK Vaprus inheriting the top level place")
- **2017 · FCI Tallinn:** fundiu-se com o Levadia, formando o FCI Levadia (RSSSF, est2017.html: "the merger of Levadia and Infonet into FCI Levadia")
- **2017 · Sillamäe Kalev:** excluído por problemas financeiros (RSSSF, est2017.html: "the exclusion of Kalev Sillamäe for financial reasons"); a exclusão não é queda em campo (D-18)
- **2021 · Viljandi Tulevik:** desistiu por problemas financeiros depois da temporada, o que manteve o Vaprus na liga (RSSSF, est2021.html: "after the season, Viljandi Tulevik voluntary withdrew because of financial reasons; because of this Pärnu Vaprus remained at the top level")
- **1999 · Lelle:** ganhou a barragem, mas o Flora o trocou pelo FC Valga no seu sistema de clubes (RSSSF, est99.html: "As FC Flora decided to replace Lelle SK by FC Valga in their system, FC Valga will replace Lelle SK in Meistriiliga 2000")
- **2022 · Tallinna Legion:** 9º, ganhou a barragem (Elva 0-3 Legion), mas desistiu antes de 2023, o que manteve o Vaprus na liga (RSSSF, est2022.html: "as Legion withdrew before the 2023 season, Vaprus were reprieved from relegation")

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **2012 · Tartu Tammeka:** o Viljandi desistiu de 2013 (RSSSF, est2012.html: "because of this, Tartu JK Tammeka remained in Meistriliiga")
- **2021 · Pärnu Vaprus:** o Viljandi Tulevik desistiu depois da temporada (RSSSF, est2021.html: "because of this Pärnu Vaprus remained at the top level")
- **2022 · Pärnu Vaprus:** o Legion desistiu antes de 2023 (RSSSF, est2022.html: "as Legion withdrew before the 2023 season, Vaprus were reprieved from relegation")

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **1999 · Levadia Tallinn · Eesti Põlevkivi Jõhvi · 1999-10-27:** [3, 0] W.O.: o Eesti Põlevkivi não apareceu (nota da matriz da Wikipédia: "The victory was awarded to Levadia, as the Eesti Põlevkivi Jõhvi did not show up")
- **2010 · Sillamäe Kalev · Kuressaare · 2010-05-29:** [0, 3] W.O. dado ao Kuressaare, sem gols nas tabelas: o Sillamäe escalou um jogador irregular, 6-0 em campo (RSSSF, est2010.html: "awarded 0-0 win to Kuressaare; originally 6-0"; nota da matriz da Wikipédia); "WO" no ogol
- **2010 · Narva Trans · Paide Linnameeskond · 2010-10-23:** [3, 0] W.O. dado ao Trans, sem gols nas tabelas: o Paide escalou um jogador irregular, 0-0 em campo (RSSSF, est2010.html: "awarded 0-0 win to Trans"; nota da matriz da Wikipédia)
- **2011 · Kuressaare · Levadia Tallinn · 2011-07-09:** [3, 0] W.O. dado ao Kuressaare: o Levadia escalou um jogador suspenso, 0-2 em campo (nota da matriz da Wikipédia: "The original score was 0–2, but was awarded 0–X to Kuressaare as Levadia used a suspended player"); "DA" no ogol
- **2014 · Nõmme Kalju · FCI Tallinn · 2014-03-01:** [0, 3] W.O. dado ao Infonet, sem gols nas tabelas: o Kalju escalou um jogador suspenso, 1-0 em campo (RSSSF, est2014.html: "awarded 0-0 win to Infonet; originally 1-0"; nota da matriz da Wikipédia); o ogol dá 0-0
- **2021 · Pärnu Vaprus · Viljandi Tulevik · 2021-06-21:** [3, 0] W.O. dado ao Vaprus, sem gols nas tabelas (RSSSF, est2021.html: "awarded 0-0 win to Vaprus; originally 0-1, Tulevik fielded unregistered player"); no ogol, "IJ" sem placar

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1931:** a Wikipédia marca o Narva THK como rebaixado, mas ele jogou 1932; a RSSSF (esthist.html): "Relegated: none"
- **1932:** a matriz da Wikipédia dá ao Narva THK 1 gol a menos e ao Puhkekodu 1 gol sofrido a menos que as tabelas da Wikipédia e da RSSSF, que concordam entre si (um placar do Narva THK x Puhkekodu); sem outra fonte jogo a jogo, a classificação fica com os números publicados
- **1993/94:** o Tevalte (FC Lantana Tallinn) fica fora da tabela oficial (desclassificado), mas os 22 jogos dele contam para os adversários: por isso 132 jogos para os 11 clubes da tabela
- **1994/95:** a RSSSF dá dois rebaixados, o Norma e o DAG ("Relegated: FC Norma Tallinn, DAG Tartu"); a Wikipédia marca só o Norma
- **2005:** o Kuressaare (9º) perdeu a barragem com o Ajax Lasnamäe, da Esiliiga (RSSSF, est05.html: "Ajax promoted, Kuressaare relegated"): rebaixado, como na regra; a Wikipédia marca só o Dünamo
- **2008:** o TVMK terminou em 3º em campo, mas a federação o pôs em 10º por falta de licença (nota da tabela da Wikipédia; a RSSSF dá o mesmo 10º lugar): por isso nenhum critério reproduz a ordem só pelos números
- **2025:** o ogol dá dois jogos do Flora e do Paide em 21/06/2025, às 13:00 (o Flora 1-2 Paide da 16ª rodada e o Paide 2-1 Flora da 20ª); os dois placares fecham com as tabelas e com a matriz da Wikipédia, mas a data de um deles está errada; a RSSSF de 2025 não tem as rodadas: sem fonte para saber qual (ficam as do ogol)
- **1998:** a Wikipédia marca o Lelle como rebaixado, mas ele ficou na liga com a fusão do Tallinna Sadam e do Levadia Maardu (RSSSF, est99.html: "Thanks to this, Lelle SK kept its place in the Meistriiliga for 1999")

## 8. O que não deu para coletar

- **Datas de 1929 a 1997/98:** a matriz da Wikipédia e a RSSSF não as têm (só a final de 1928 e o mata-mata, pela Wikipédia em estoniano, e o desempate de 1993/94); em 1997/98, as rodadas da RSSSF dão a data de parte dos jogos (as rodadas com só o intervalo de dias ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação: D-228).
- **Mando de 1992:** a RSSSF dá só a tabela de resultados (cada jogo dos dois lados); o mandante do pacote é o da linha de cima.
- **Autores dos gols:** a RSSSF não os tem de 1992 a 1996/97 nem de 2008 a 2021 e de 2023 a 2025; nos outros anos, ficam só os jogos em que a conta fecha com o placar. Sem a ESPN, sem cartões.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1929 a 1997/98, a não ser no mata-mata de 1921 a 1928 (Wikipédia em estoniano), no desempate de 1993/94 e em parte das rodadas de 1997/98 (RSSSF): a matriz da Wikipédia e as tabelas de resultados da RSSSF não as têm, e o ogol vem vazio antes de 1999. Os 22 jogos das 6 rodadas de 1997/98 que a RSSSF dá só como intervalo de dias ficam sem data, com 'data entre ... (a página dá só o intervalo)' (D-228). Os 3 jogos da 9ª rodada da primavera de 1998 ('[Jun 7,8?]') também ficam sem data, com 'data entre 7 e 8/06 (a página dá só o intervalo, com "?")'. O Narva Trans x TVMK de '[Jun 10?]' fica com o dia, com 'data incerta (a página: 10/06?)' (D-246, 26/12/2026). Em 1992, a RSSSF só dá a tabela de resultados, com cada jogo dos dois lados: o mandante do pacote é o clube da linha de cima, e o mando real não está nas fontes. Sem cartões (a ESPN e o football-data não têm a liga). Autores dos gols: só no mata-mata (Wikipédia em estoniano), no desempate de 1993/94 e nas rodadas da RSSSF de 1997/98 a 2007, 2022 e 2026; a RSSSF não os tem de 1992 a 1996/97, de 2008 a 2021 e de 2023 a 2025.
- Em 1932, a matriz da Wikipédia dá um gol a menos ao Narva THK e um gol sofrido a menos ao Puhkekodu que as duas tabelas: a classificação fica com os números publicados. Em 2025, o ogol dá dois jogos do Flora e do Paide em 21/06, e a RSSSF desse ano não tem as rodadas para dizer qual data está errada. A ordem de 1995/96 (a fase regular) e a de 2017 não saem de nenhum critério calculado; ficam as oficiais.
- Fora do escopo (decisão do Guilherme, 23/12/2026): 1941 e 1944 (não disputados), 1942 e 1943 (guerra), a liga da RSS da Estônia (1945 a 1991), os torneios de acesso, as barragens com a Esiliiga e 2027. Em 1928 entra só a final do Liiduklass (TJK 4-1 Merkur), sem as rodadas distritais. Os jogos de 1993/94 do Tevalte, desclassificado, valem para os adversários, e ele fica no fim da classificação sem números, como na tabela oficial.
- A hora do ogol vai convertida para a de Tallinn. De 1999 a 2002, ela cai depois da meia-noite local, é a do jogo sem horário, e fica sem hora: a hora dos jogos do ogol existe desde 2003. A data desses jogos sem hora bate com a da RSSSF (406 de 431 conferidos), ao contrário do lva-1 e do ltu-1, e fica a do ogol.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: de 1921 a 1928, o mata-mata pela Wikipédia em estoniano (coleta/est-1/wiki_et.py: data, hora, estádio, público, árbitro e autores), conferido com os jogos da esthist.html da RSSSF. De 1929 a 1998, a matriz da Wikipédia, com o 3º placar das tabelas de resultados da RSSSF de 1992/93 a 1996/97 e com a rodada, a data e os autores das rodadas da RSSSF em 1997/98 e 1998 (casar_rsssf). 1992 sai das tabelas de resultados da RSSSF (liga_1992), com os jogos levados dos grupos regionais para os torneios finais e a classificação pelas tabelas desses torneios (D-74). Desde 1999, o ogol, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF como voto; 2020 e 2021 em fases pelas tabelas da RSSSF (liga_playoffs). 2 pontos até 1993/94, 3 desde 1994/95.
- Correções com fonte. No ogol: jogos copiados de outra rodada em 2023 e 2026, datas trocadas em 2018 e 2021, um placar de 2000, um mando de 2014 e o mesmo Levadia dos dois lados nos clássicos de 2001 e 2002. W.O. pelas notas da RSSSF e da matriz em 1999, 2010, 2011, 2014 e 2021; a derrota para os dois de 2009; o jogo cancelado pela covid em 2020, fora do pacote. Na matriz: um placar de 1995/96. No mata-mata: o 16-0 de 1927 (a Wikipédia em estoniano dá 16:1) e os dois jogos de 1927 dados depois aos adversários do Võitleja Narva. 1935 fica na ordem da RSSSF, porque a tabela da Wikipédia tem um erro de digitação. Não caíram (D-18): Pärnu JK 1992, Keemik e Vigri 1992/93, TVMK 1993/94, Vall e Tervis 1996/97, Sadam 1998, Lantana e Lelle 1999, Levadia II 2003, Valga 2005, Merkuur 2006, TVMK 2008, Tulevik 2010, Viljandi 2012, Pärnu LM 2016, FCI Tallinn e Sillamäe 2017 e Tulevik 2021. 1939/40 pela marca da Wikipédia.
- Identidade 1 (23/12/2026), com dois mapas à mão aprovados. Levadia: de 2001 a 2003, o 'FC Levadia Tallinn' é o 'Levadia II' (FCI Levadia U21); o ogol já separa os dois códigos. Lelle SK: o de 1996/97 é o Pärnu Tervis, e o de 1997/98 a 1999 é o FC Lelle, pela RSSSF; o artigo do FC Lelle diz outra coisa. O 'Tartu FC Merkuur' (fundado em 2013) que a Wikipédia liga em algumas temporadas é o Tartu JK Merkuur. O Tartu Kalev, o EsDAG e o DAG, links vermelhos, ficam num clube só pelo artigo da Wikipédia em estoniano (Tartu FC DAG). Os clubes do entreguerras com o nome de um clube de hoje ficam separados (ESS Kalev Tallinn, SS Tervis Pärnu, SS Kalju Nõmme, SS Kalev Pärnu). 'Flora (Tallinn)' leva a cidade por causa do Flora do Suriname.
- Ajustes de 26/12/2026 (parecer da revisão do lote 1). Rebaixamento (D-18): o Legion de 2022 ganhou a barragem e desistiu antes de 2023, então não caiu. O Vaprus de 2021 e de 2022 e o Tammeka de 2012 levam 'rebaixado em campo, readmitido' (READMITIDOS), pelo texto da RSSSF. Trava 'pontos fora de ordem': os 7 casos do TVMK de 2008, posto em 10º pela federação, estão declarados em EXCECOES_ORDEM. Datas: os jogos de junho da primavera de 1997/98 ficavam em 1997 (o ano de início valia desde junho); agora ficam em 1998. Nomes de época (D-03): saem da função comum (epocas_d03, com epocas.faixas), sem a cidade do começo do nome de exibição; 4 formas curtas ficam em EPOCAS_IGNORAR (Kalju, Paide e o 'Jalgpalliklubi' por extenso).

## 10. Arquivos

- Código: `coleta/est-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_est.py`.
- Fontes baixadas: `data/coleta/est-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-est-1/`.
- Pacote: `data/coleta/est-1/pacote/`; relatório: `docs/coleta/est-1.md`.
- Refazer do zero: `python coleta/est-1/baixar.py ...` (ver o docstring), `python coleta/est-1/importar.py`, `python coleta/comum-europa/testar_carga.py est-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

