# Campeonato Norte-Marianense (`nmi-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/nmi-1/pacote/`, do código `coleta/nmi-1/` e do relatório `docs/coleta/nmi-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 33, de 2006/07 a 2026; 2 sem jogos.
- **Jogos:** 718 (671 com placar); **gols:** 3316; **gols com autor:** 104 (3%); **cartões:** 0.
- **Clubes:** 35; **artilheiros:** 3 edições com artilheiro (3 linhas, com empates).
- **Classificação final:** 32 edições; **tabelas publicadas guardadas para conferência:** 192 linhas.
- **No banco:** ainda não; **último commit do pacote:** 0b347abd.
- **Observação da competição:** a liga nacional da NMIFA: o Invitational Championship e a Men's League (2006/07 a 2011), a M-League Division 1 (2012 a 2020) e a Marianas Soccer League 1 (2021 em diante); um torneio (Spring ou Fall) por edição, dois por ano de 2012 a 2025; 2018 Fall e 2020 Spring abandonadas, sem campeão

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 33. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões da RSSSF inteira (`nmarianaschamp.html`, de Hans Schöggl, atualizada em 3/12/2026), de 2006/07 a 2026, um torneio por edição, como o Apertura e o Clausura do Belize: até 2011 um por ano; de 2012 a 2025 dois, Spring e Fall (2013/14 é o Fall longo de 2013; não houve 2014 Spring); 2026 um só. São os 31 títulos e 2018 Fall (tufão Yutu) e 2020 Spring (covid-19), abandonados, sem campeão, com a tabela do abandono. Títulos: Latte 6, Inter Godfather's 5, MP United 5, Matansa 4, Kanoa 4, Wild Bill's 3, Teen Ayuyu 2, L&S/Kyung-Seung 1, All Blue 1.

**Fontes:** RSSSF (`data/coleta/nmi-1/rsssf/`, pasta `tablesn/`: a lista de campeões e as 22 páginas de temporada, `nmarianas05` a `nmarianas2013` e `nmi2014` a `nmi2026`; o trecho de cada edição em `ler_rsssf.TRECHO`); Wikipédia em inglês (o artigo "Marianas Soccer League 1", os artigos de temporada de 2006/07 a 2010, 2012, 2019, 2024 e 2025, com tabela e às vezes matriz de resultados, e os artigos dos clubes em `data/coleta/nmi-1/wikipedia/clubes/`); ogol (competição "liga-das-ilhas-marianas-setentrionais", id 2957: 17 edições anuais, todas só com o campeão, sem jogos; o campeão em `data/coleta/nmi-1/ogol/campeoes.json`, as páginas em `data/cache/ogol-nmi-1/`).

**Clubes:** 35, todos de Saipan (país NMI). Identidade pela regra D-29 a (motivos no `coleta/nmi-1/clubes_nmi.py`): Inter Godfather's = Fiesta Inter Saipan; Wild Bill's = Independents = Independent FC = Wild Bill's Independents FC; MP United = Marianas Pacific United = MP United-PTI = Pacific Telecom = PTI Guardians; KFAS = Korean FA = FC Arirang = Korean Senior; Latte = Tan Holdings (o nome sem o patrocinador, desde agosto de 2023); Matansa = Eleven Tiger; Kanoa = Kanoa Resort; Paire = Paire/Inter Godfather's = Paire/Hawaiian Rock (o time conjunto de 2016 e 2017 ficou com a história do Paire); Teen Ayuyu = CNMI U-16 National Team = U-18 National Team A = NMI U18. Clubes à parte: o Korean FA Juniors (Korean Junior), o Korean One, o Young Guns (o sub-18 do Independents), o The Old B Bank (time novo, com ex-jogadores do Okadaya), o All Blue (sub-19), o Northern Mariana Islands U-18 B, U-17 e U-15, o Marianas Development Team ("Men's Development Team") e o Marianas Development Team 2. Homônimos com a cidade: Alliance (Saipan), Hana (Saipan), Victory (Saipan).

**Regras:** placar oficial (o da "skunk rule" de 2021 em diante); jogo dado com o placar dado (`awd`); W.O. sem o placar dado como `wo_m`/`wo_v`; vitória sem placar conhecido como `vit_m`/`vit_v` e empate sem placar como `emp` (a regra da Oceania de 23/12/2026); "-" e "n/p" (não jogado ou sem resultado) fora dos jogos, na observação. Datas da RSSSF (a data incerta fica com a nota: o dia com "?" com "data incerta (a página: 09/09?)", D-246; o ano é o da edição, e nas que cruzam o ano, julho a dezembro no ano de início). O mando é o da lista da RSSSF (a liga joga num campo só por vez). Classificação: a tabela final da RSSSF (ou a do abandono, ou a última que houver), com o campeão e o vice (o finalista) em cima, depois a fase alcançada no playoff (D-02, D-263: o 3º e o 4º pela disputa do 3º lugar; os perdedores da semifinal, das quartas e da rodada preliminar, cada um na ordem da tabela) e os outros na ordem da tabela, como no aus-1; os números são os da fase regular; 2008 Fall e 2023 Spring pelo playoff, sem os números; 2011 só com o campeão. Pontos por vitória: 3. Artilheiro: o publicado (RSSSF ou Wikipédia).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 26.
- **Edições com alguma tabela divergente** (6; motivo no relatório, na edição): 2010, 2013/14, 2016 Fall, 2022 Spring, 2023 Fall, 2024 Spring.
- **Edições sem tabela para conferir** (1): 2023 Spring.
- **Edições com menos jogos que o esperado:** 2008 Spring (26 de 27), 2010 (36 de 56), 2013/14 (55 de 84), 2022 Spring (8 de 14), 2023 Fall (8 de 30), 2024 Spring (19 de 24).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2000s | 5 | 108 | 95% | 0% | 93% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 16 | 364 | 93% | 0% | 77% | 36% | 36% | 0% | 4% | 0.0 |
| 2020s | 12 | 246 | 98% | 0% | 51% | 7% | 7% | 0% | 3% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2006/07: 8 clubes
- 2007: 5 clubes
- 2008 Spring: 6 clubes
- 2008 Fall: 4 clubes
- 2009: 7 clubes
- 2010: 8 clubes
- 2011: 6 clubes
- 2012 Spring a 2012 Fall: 5 clubes
- 2013 Spring: 2 clubes
- 2013/14: 8 clubes
- 2014 Fall a 2015 Spring: 6 clubes
- 2016 Spring: 5 clubes
- 2016 Fall a 2017 Spring: 6 clubes
- 2017 Fall a 2019 Spring: 7 clubes
- 2019 Fall: 5 clubes
- 2020 Spring: 6 clubes
- 2021 Spring: 8 clubes
- 2021 Fall: 6 clubes
- 2022 Spring a 2022 Fall: 5 clubes
- 2023 Spring a 2023 Fall: 6 clubes
- 2024 Spring: 5 clubes
- 2024 Fall: 4 clubes
- 2025 Spring: 5 clubes
- 2025 Fall: 4 clubes
- 2026: 5 clubes

**Pontos por vitória:**

- 2006/07 a 2026: 3

**Nome oficial:**

- 2006/07 a 2007: Northern Mariana Championship <ano>
- 2008 Spring: Northern Mariana Championship <ano> Spring
- 2008 Fall: Northern Mariana Championship <ano> Fall
- 2009: Northern Mariana Championship <ano>
- 2010 a 2011: NMIFA Men's League <ano>
- 2012 Spring: M-League Division 1 <ano> Spring
- 2012 Fall: M-League Division 1 <ano> Fall
- 2013 Spring: M-League Division 1 <ano> Spring
- 2013/14: M-League Division 1 <ano>
- 2014 Fall: M-League Division 1 <ano> Fall
- 2015 Spring a 2016 Spring: M-League Division 1 <ano> Spring
- 2016 Fall: M-League Division 1 <ano> Fall
- 2017 Spring: M-League Division 1 <ano> Spring
- 2017 Fall: M-League Division 1 <ano> Fall
- 2018 Spring: M-League Division 1 <ano> Spring
- 2018 Fall: M-League Division 1 <ano> Fall
- 2019 Spring: M-League Division 1 <ano> Spring
- 2019 Fall: M-League Division 1 <ano> Fall
- 2020 Spring: M-League Division 1 <ano> Spring
- 2021 Spring: Marianas Soccer League 1 <ano> Spring
- 2021 Fall: Marianas Soccer League 1 <ano> Fall
- 2022 Spring: Marianas Soccer League 1 <ano> Spring
- 2022 Fall: Marianas Soccer League 1 <ano> Fall
- 2023 Spring: Marianas Soccer League 1 <ano> Spring
- 2023 Fall: Marianas Soccer League 1 <ano> Fall
- 2024 Spring: Marianas Soccer League 1 <ano> Spring
- 2024 Fall: Marianas Soccer League 1 <ano> Fall
- 2025 Spring: Marianas Soccer League 1 <ano> Spring
- 2025 Fall: Marianas Soccer League 1 <ano> Fall
- 2026: Marianas Soccer League 1 <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 2006/07: pontos corridos, 8 clubes, turno único
- 2007: pontos corridos, 5 clubes, turno único e playoff (semifinal, disputa do 3º lugar e final)
- 2008 Spring: jogos incompletos; pontos corridos, 6 clubes, turno e returno (a tabela final tem 9 jogos de cada: a 10ª rodada não aparece na RSSSF)
- 2008 Fall: jogos incompletos; fase de grupo com 4 clubes (só a ordem final) e playoff (semifinal, disputa do 3º lugar e final)
- 2009: pontos corridos, 7 clubes, turno e returno
- 2010: jogos incompletos; pontos corridos, 8 clubes, turno e returno
- 2011: jogos incompletos; pontos corridos, 6 clubes, turno e returno
- 2012 Spring a 2012 Fall: pontos corridos, 5 clubes, turno e returno
- 2013 Spring: sem jogos (só os 2 primeiros da tabela final, com 10 jogos cada)
- 2013/14: jogos incompletos; pontos corridos, 8 clubes, três turnos
- 2014 Fall: pontos corridos, 6 clubes, turno único e playoff (quartas de final, semifinal e final)
- 2015 Spring: pontos corridos, 6 clubes, turno e returno
- 2016 Spring: sem jogos (só a tabela de 21/04, com 5 clubes e 6 ou 7 jogos cada)
- 2016 Fall: jogos incompletos; pontos corridos, 6 clubes, turno único
- 2017 Spring: pontos corridos, 6 clubes, turno e returno
- 2017 Fall: pontos corridos, 7 clubes, turno único e playoff (quartas de final, semifinal e final)
- 2018 Spring: pontos corridos, 7 clubes, turno e returno e playoff (quartas de final, semifinal, disputa do 3º lugar e final)
- 2018 Fall: pontos corridos, 7 clubes (abandonada: a tabela do abandono)
- 2019 Spring: pontos corridos, 7 clubes, turno único e playoff (quartas de final, semifinal, disputa do 3º lugar e final)
- 2019 Fall: pontos corridos, 5 clubes, turno e returno
- 2020 Spring: pontos corridos, 6 clubes, turno único (abandonada: a tabela do abandono)
- 2021 Spring: pontos corridos, 8 clubes, turno e returno
- 2021 Fall: pontos corridos, 6 clubes, turno único e playoff (quartas de final, semifinal e final)
- 2022 Spring: jogos incompletos; fase regular, 5 clubes (tabela de 3/06) e playoff com 8 clubes (5 da divisão A e 3 da divisão B; só a final)
- 2022 Fall: pontos corridos, 5 clubes, turno único e jogos finais
- 2023 Spring: jogos incompletos; pontos corridos, 6 clubes, turno e returno e playoff (semifinal, disputa do 3º lugar e final)
- 2023 Fall: jogos incompletos; pontos corridos, 6 clubes, turno e returno
- 2024 Spring: jogos incompletos; pontos corridos, 5 clubes, turno e returno e playoff (semifinal, disputa do 3º lugar e final)
- 2024 Fall: pontos corridos, 4 clubes, turno e returno e playoff (semifinal, disputa do 3º lugar e final)
- 2025 Spring: pontos corridos, 5 clubes, turno e returno e playoff (rodada preliminar, semifinal, disputa do 3º lugar e final)
- 2025 Fall: pontos corridos, 4 clubes, três turnos
- 2026: pontos corridos, 5 clubes, três turnos

**Fases e grupos de cada edição com mais de uma fase:**

- 2007: Liga (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008 Fall: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2014 Fall: Liga (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017 Fall: Liga (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018 Spring: Liga (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019 Spring: Liga (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021 Fall: Liga (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022 Fall: Liga (liga); Jogos finais (mata_mata, jogo_unico)
- 2023 Spring: Liga (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024 Spring: Liga (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2024 Fall: Liga (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2025 Spring: Liga (liga); Rodada preliminar (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 32 edições

**Observações das edições:**

- 2006/07: o Northern Mariana Islands Invitational Championship de dezembro de 2006 a janeiro de 2007, em turno único com 8 clubes; o Onwell Manufacturing ("Thai Squad") entrou nas férias de fim de ano, depois da 2ª rodada; os jogos que faltavam não foram jogados ("remaining matches not played"): o Real Mariana e o Independents (o Wild Bill's) ficaram com 5 jogos e o Onwell com 4; o PTI Guardians x Korean One da 2ª rodada foi abandonado com 0-2 no 2º tempo, e o resultado ficou; a Marcos Alonso Cup de fevereiro de 2007 fica de fora (copa)
- 2007: a liga de julho a setembro de 2007, em turno único com 5 clubes (um de folga por rodada), e o playoff dos 4 primeiros (semifinal, 3º lugar e final; a RSSSF: "season to end September with an intra-island derby between the top two teams"); o Korean FA virou FC Arirang e o Independents virou Wild Bill's depois da 1ª rodada; a semifinal FC Arirang x Wild Bill's só tem o vencedor ("bt"); a President's Cup de agosto fica de fora (copa)
- 2008 Spring: a Winter (Spring) League de janeiro a abril de 2008, em turno único de 9 rodadas com 6 clubes; a 5ª e a 9ª rodadas só têm o vencedor ("bt", "drw"), e o Independents x Ol' Aces da 9ª não tem resultado; a classificação: os 3 primeiros pela "Top of Table" final (9 jogos, sem os gols); do 4º ao 6º, a ordem da última tabela completa (8ª rodada, 7 jogos), sem os números (com 10 pontos, o Independents só pode ter acabado em 4º; o Multinational, que perdeu a 5ª e a 9ª rodadas, ficou com 7; o Ol' Aces tinha 0 e no máximo 3); o campeão é o Fiesta Inter Saipan ("Champions: Fiesta Inter Saipan"), que a lista chama de Inter Godfather's; a President's Cup e a Saipan Cup de 2008 ficam de fora (copas); sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Wild Bill's x Ol' Aces; a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 4 par(es) (Onwell Manufacturing x Ol' Aces; Inter Godfather's x Wild Bill's; Wild Bill's x KFAS; KFAS x Multinational FC): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista; a "Top of Table" final (9 jogos) fecha com os jogos, contando os da 5ª e da 9ª rodadas só com o vencedor; a tabela da 8ª rodada da RSSSF é igual à "Latest known full table" da Wikipédia, e a matriz da Wikipédia (um jogo por par) é igual aos jogos dela
- 2008 Fall: a Fall League de 2008, com 4 clubes: a fase de grupo só tem a ordem final ("Final Ranking"; os jogos e os números não são conhecidos, nem se foi turno único: "it is also not known whether teams played each other once or twice", Wikipédia) e o playoff: semifinais, 3º lugar e final (Inter Godfather's 1-1 MP United-PTI, 5-4 nos pênaltis; data incerta); a classificação é a do playoff; a ordem da fase de grupo está em tabelas_publicadas
- 2009: a Men's League de junho a setembro de 2009, em turno e returno com 7 clubes (um de folga por rodada); o FC Arirang voltou a se chamar Korean FA; o Remington estreou; a Han Nam Market Cup, a President's Cup e o Yearend Tournament de 2009 ficam de fora (copas)
- 2010: a NMIFA Men's Invitational Football League de março a julho de 2010, em turno e returno com 8 clubes (14 jogos cada): a RSSSF tem só parte dos jogos (a 5ª e a 8ª rodadas em parte só com o vencedor, "bt" [inferred]; a 12ª só com os vencedores, sem os adversários: "Inter Godfather's bt [?]", "[?] bt Young Guns"; da 13ª à final, a 13ª e o MP United 5-0 Young Guns de 25/07); a classificação são só os 3 primeiros da "Top Final Table" (o MP United, 13-1-0, 64-8; o Korean Senior e o Inter Godfather's sem os gols), e a última tabela completa é a da 11ª rodada (em tabelas_publicadas); o Young Guns era o time sub-18 do Independents ("the only U-18 team in this adult league"); a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 4 par(es) (MP United x Young Guns; MP United x KFAS; Inter Godfather's x Latte; MP United x Inter Godfather's): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista; a "Top Final Table" (14 jogos) conta os jogos que a página não tem: há 36 dos 56 (5 só com o vencedor); a matriz "Known results" da Wikipédia (um jogo por par) é igual nos 28 jogos que ela tem; o ogol (edição "2010", só com o campeão) dá o Inter Godfather's: erro do ogol (a RSSSF, a Wikipédia e o Saipan Tribune de 27/07/2010, "MP United rules men's league", dão o MP United); artilheiro fora (D-75, uma fonte só): a lista da Wikipédia ("Marianas Soccer League 1") dá 15 gols ao Joe Miller (MP United), citando o Saipan Tribune de 27/07/2010 (fora do ar; o Web Archive recusou em 30/12/2026); a nota do Marianas Variety ("MP United Football Club crowned champions", mvariety.com/?p=119882, lida só no trecho da busca: o site recusou) dá a Chuteira de Ouro ao Miller com 21
- 2011: a Division A de março a maio de 2011, em turno e returno com 6 clubes: a RSSSF tem 30 jogos (alguns só com o vencedor ou o empate, "bt"/"lt"/"drw", e 4 sem resultado), a tabela da 5ª rodada e o campeão ("Champions: Inter Godfather's"): a classificação é só o campeão; o Inter Godfather's 4-2 Paire da 1ª rodada foi dado depois ao Paire ("apparently later awarded as a win to Paire"; a tabela da 5ª rodada conta a vitória do Paire); a Cup de outubro a dezembro ("also known as Fall League", com os clubes das divisões A e B em 2 grupos e playoff, ganha também pelo Inter Godfather's, 4-1 no Wild Bill's na final de 18/12) fica de fora: a lista de campeões da RSSSF tem um título só em 2011, o da Division A (a que ela marca "Champions"); o torneio de dezembro é uma copa: a RSSSF o chama de "Cup" e o Saipan Tribune dá à mesma final o título "Inter Godfather's rules FA Cup" (saipantribune.com/?p=157509; o site está fora do ar em 30/12/2026, visto só o título na busca); o Marianas Variety de 19/12/2011, citado pela Wikipédia, a chama de "men's league title"; o campeão é o mesmo nos dois torneios); sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): KFAS x Wild Bill's (2011-04-24); Paire x Inter Godfather's (2011-04-26); Inter Godfather's x Wild Bill's; Inter Godfather's x MP United; a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 5 par(es) (Baek Du San x Wild Bill's; Inter Godfather's x Baek Du San; MP United x KFAS; Paire x Baek Du San; Paire x KFAS): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista; o ogol (edição "2011", só com o campeão) dá o MP United: erro do ogol (a RSSSF e o Marianas Variety de 19/12/2011, "Inter Godfather's bags men's league title", dão o Inter Godfather's)
- 2012 Spring: a Spring League (A Division, a 1ª das duas divisões; o nome M-League é de agosto de 2012) de março a maio de 2012, em turno e returno com 5 clubes, todos os jogos no Oleai Sports Complex; o SKY FC caiu e o Tan Holdings subiu; os jogos entre as divisões de depois ("Inter-Group Play", "only some results are known and the goal of the tournament is not clear") ficam de fora; a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 8 par(es) (Paire x SKY FC; Inter Godfather's x KFAS; KFAS x SKY FC; Wild Bill's x Inter Godfather's; Wild Bill's x SKY FC; Paire x KFAS; Wild Bill's x Paire; Inter Godfather's x SKY FC): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista
- 2012 Fall: a Fall League (A Division) de setembro a dezembro de 2012, em turno e returno com 5 clubes, no Oleai Sports Complex; as rodadas 3 e 4 foram jogadas no fim; no KFAS x Wild Bill's da 8ª rodada, o KFAS saiu de campo com 1-1 e o jogo foi dado ao Wild Bill's por 0-3 (os autores do 1-1 em gols_texto); a tabela não tem os gols de 2 jogos ("without goals rd i; Wild Bill's scored 12 goals in both matches together"); o Paire caiu e o MP United subiu; correção na página da RSSSF: 7ª rodada, Tan Holdings 3-0 Wild Bill's: falta a vírgula entre o 2º gol do Wai Wo Lee (87) e o autor seguinte (Li Guang Lin, ~65)
- 2013 Spring: a Spring League (M-League Division 1) de 10/03 a 20/05/2013: a RSSSF só tem os 2 primeiros ("Top Final Table": Wild Bill's, 10 jogos, 8-0-2, 24 pontos; MP United, 10 jogos, 19 pontos), sem os jogos nem os outros clubes; o Kanoa subiu da divisão 2 (artigo da temporada vazio na Wikipédia)
- 2013/14: a Fall League 2013/14 (M-League Division 1) de setembro de 2013 a junho de 2014, em três turnos com 8 clubes (21 jogos cada); a RSSSF tem parte dos jogos, por data (alguns com a data incerta, "[Oct ?]"), e a classificação final com os gols de só 3 clubes; o "Independent" de 18/05/2014 é o Wild Bill's (o Wild Bill's Independents); sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Wild Bill's x Paire (2014-02-05); MP United x Wild Bill's; 4 jogos com clubes da divisão 2 ("Inter-Division Matches"), fora do pacote: Matansa 3-0 Thundercats; Kanoa 5-0 Women's National Team; Paire 8-0 Sun Palace; Latte 6-0 Shirley's; a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 17 par(es) (Kanoa x MP United; Latte x Inter Godfather's; Wild Bill's x Paire; KFAS x Matansa; Wild Bill's x KFAS; Paire x Kanoa; Inter Godfather's x Matansa; Inter Godfather's x Kanoa; Wild Bill's x Latte; MP United x Matansa; KFAS x Paire; Inter Godfather's x Paire; Wild Bill's x Matansa; Latte x Kanoa; Wild Bill's x MP United; KFAS x MP United; Latte x MP United): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista; a classificação final ("Final Standings", 21 jogos de cada clube, os três turnos da divisão 1) conta os jogos que a página não tem: há 55 dos 84; os jogos com a divisão 2 não entram nela (a conta fecha em 21 por clube sem eles)
- 2014 Fall: a Fall League de 2014 (Division 1; não houve Spring em 2014): a fase regular em turno único com 6 clubes, de outubro a novembro (3 jogos não foram jogados, e 5 resultados são deduzidos pela RSSSF, sem a data: "dates unknown; results inferred"), e a M-League Cup, o playoff dos 6 (quartas, semifinal e final), que deu o título: o MP United, 3º da fase regular, ganhou a final do Inter Godfather's, 1º, nos pênaltis (1-1, 4-3), no Oleai Sports Complex; sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Wild Bill's x MP United; Inter Godfather's x KFAS; Latte x Paire
- 2015 Spring: a Spring League de 2015 (Division 1), de fevereiro a maio, em turno e returno com 6 clubes; o Fall de 2015 não foi disputado (tufão Soudelor: "only youth leagues were organised"); a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 12 par(es) (Paire x Inter Godfather's; Wild Bill's x Latte; Paire x Wild Bill's; Latte x KFAS; MP United x Inter Godfather's; Wild Bill's x MP United; Inter Godfather's x KFAS; Latte x Paire; MP United x Paire; KFAS x Wild Bill's; Wild Bill's x Inter Godfather's; Latte x MP United): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista
- 2016 Spring: a Spring League de 2016 (Division 1), com 5 clubes: a RSSSF só tem a tabela de 21/04 (6 ou 7 jogos, sem os gols, com o Tan Holdings campeão, [C]); sem os jogos, e sem o vice conhecido; o Paire/Inter Godfather's é o time conjunto do Paire com o Inter Godfather's (o Paire no pacote)
- 2016 Fall: a Fall League de 2016 (Division A) de outubro a novembro, em turno único com 6 clubes; a RSSSF tem 14 jogos (3 sem resultado) e a classificação final só com os pontos (o MP United com 7 jogos, 6-0-1, 18 pontos; o Tan Holdings, 2º, sem os números); o Matansa e o KFAS caíram; sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): KFAS x Matansa (2016-11-13); Sun Palace x Latte (2016-11-13); MP United x Matansa (2016-11-20); a classificação final conta resultados que a página não tem: o MP United com 7 jogos e uma derrota (a página tem 6 vitórias e o MP United x Matansa sem resultado, que não pode ser a derrota: o Matansa ficou com os 4 pontos dos jogos listados), o Paire com 7 pontos (4 nos jogos listados) e o KFAS com 3 (0 nos jogos listados; o KFAS x Matansa da 6ª rodada está sem resultado)
- 2017 Spring: a Spring League de 2017 (Division A) de abril a junho, em turno e returno com 6 clubes, no Hopwood Middle School; o Teen Ayuyu jogou como "CNMI U-16 National Team" ("in some reports, the CNMI U-18 National Team is mentioned instead"); as rodadas 2 e 3 só têm o vencedor ("bt", "lt", "drw"), sem a data; o Sun Palace não foi aos últimos jogos (W.O., "awarded 3-0"; "goal records possibly do not include goals from forfeited matches"); o MP United foi campeão no saldo (22 pontos, como o Teen Ayuyu); a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 2 par(es) (MP United x Sun Palace; Latte x Kanoa): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista
- 2017 Fall: a Fall League de 2017 (Division A): a fase regular de outubro a novembro, em turno único com 7 clubes (o Tan Holdings x Sun Palace da 1ª rodada não foi jogado, "due to irrelevance"), e o playoff dos 6 primeiros (quartas, semifinal e final), no Hopwood Middle School; o Paire/Hawaiian Rock voltou a se chamar Paire; o Teen Ayuyu é a seleção sub-16 e sub-18; sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Latte x Sun Palace (2017-10-08)
- 2018 Spring: a Spring League de 2018 (Division A): a fase regular de fevereiro a maio, com 7 clubes (10 rodadas, um de folga por rodada; 8 ou 9 jogos cada), e o playoff dos 6 primeiros (quartas, semifinal, 3º lugar e final), no Hopwood Middle School; o Winners & Pacific Eco. perdeu 3 jogos por W.O. ("awarded 3-0"); o Teen Ayuyu era a seleção sub-16; a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 6 par(es) (Latte x Teen Ayuyu; MP United x Kanoa; MP United x Paire; Latte x Okadaya; MP United x Okadaya; Paire x Winners & Pacific Eco.): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista
- 2018 Fall: abandonada, sem campeão: a liga parou depois de 2 rodadas pelos estragos do tufão Yutu (24 e 25/10/2018); a tabela é a do abandono; o The Old B Bank é um time novo, "formed mostly out of former Okadaya players" (clube à parte do Okadaya)
- 2019 Spring: a Spring League de 2019 (Division A): a fase regular de março a abril, em turno único com 7 clubes, a rodada de playoff (do 2º ao 7º: os 3 vencedores e o Teen Ayuyu, 1º, na "Final Four") e a Final Four (semifinal, 3º lugar e final); o Teen Ayuyu era a seleção sub-18; o ogol (edição "2019", só com o campeão) dá o "NMI Women National Team" (a seleção feminina, que jogou a divisão B): erro do ogol
- 2019 Fall: a Fall League de 2019 (Division A) de setembro a dezembro, em turno e returno com 5 clubes (8 jogos cada), sem playoff; o All Blue, a seleção sub-19, foi campeão; 2 jogos só com o vencedor ("lt"); o ogol (edição "2019", só com o campeão) dá o "NMI Women National Team": erro do ogol
- 2020 Spring: abandonada, sem campeão: a liga parou em 16/03/2020, depois de 3 rodadas, pela pandemia de covid-19 ("suspended as of Mar 16 and later abandoned"); a tabela é a do abandono; o Fall de 2020 não foi disputado; artilheiro fora (D-75, uma fonte só): a lista da Wikipédia ("Marianas Soccer League 1") dá 8 gols ao "Andrw Omelau", sem o clube
- 2021 Spring: a 1ª Marianas Soccer League, de fevereiro a junho de 2021, em turno e returno com 8 clubes; vale a "skunk rule" (a vitória conta por no máximo 5 gols: o placar de campo está na observação do jogo); o Teen Ayuyu jogou como "U-18 National Team A", e o "U-18 National Team B" é outro time
- 2021 Fall: a fase regular ("MSL Cup") de outubro a novembro de 2021, em turno único com 6 clubes, e o playoff (1ª rodada, semifinal e final); a RSSSF só tem os 2 primeiros da fase regular (Tan Holdings, 5 jogos, 5-0-0, 15 pontos; U-18 National Team A, 4-0-1, 12 pontos) e o playoff: os 15 jogos da fase regular e a campanha dos outros 4 (Kanoa 3-0-2, Paire 2-0-3, Eleven Tiger 1-0-4, The Old B Bank 0-0-5) são das notas do Saipan Tribune e do Marianas Variety republicadas no site da NMIFA (nmifa.com, de 21/10 a 30/11/2021; cache em data/coleta/nmi-1/nmifa/posts.json), e fecham com a tabela da RSSSF; 5 deles só com o vencedor (as notas dão a campanha, não o placar); o campeão é o "CNMI U-18" da RSSSF (o Teen Ayuyu, "NMI U18" nos jogos, que ganhou a final do Tan Holdings nos pênaltis, 2-2 e 4-3; decisão do Guilherme de 23/12/2026); a lista de campeões da Wikipédia ("Marianas Soccer League 1") dá o título ao All Blue; o Eleven Tiger é o Matansa
- 2022 Spring: a fase regular de abril a maio de 2022, com 5 clubes (a RSSSF tem 8 jogos e a tabela de 3/06, sem os gols), e o playoff dos 5 da divisão A com os 3 primeiros da divisão B (Hana, Matansa B e The Old B Bank), do qual a RSSSF só tem a final (Tan Holdings 2-4 Eleven Tiger, 15/06): o Eleven Tiger (o Matansa) campeão; a classificação é a tabela de 3/06, com o campeão e o vice em cima; a tabela de 3/06 conta 14 jogos da fase regular; a página tem 8
- 2022 Fall: a fase regular de outubro a novembro de 2022, em turno único com 5 clubes (um de folga por rodada), e 3 jogos finais ("Final Matches", 25 e 27/11, sem o formato na RSSSF); o Tan Holdings foi campeão invicto
- 2023 Spring: a MSL 1 de março a junho de 2023: a fase regular, em turno e returno com 6 clubes, só tem a tabela de 5/04 (depois da 4ª rodada) e parte dos jogos (as rodadas 6, 9 e 10 e 2 jogos da 3ª sem resultado); o playoff tem as semifinais só com o vencedor ("bt"), o 3º lugar e a final (no NMI Soccer Training Center); a classificação são os 4 do playoff, sem os números (o 5º lugar, Paire x Hana, não tem resultado); o Kanoa 9-0 Eleven Tiger valeu 5-0 e o Hana 0-11 Tan Holdings valeu 0-5 ("counted as", "skunk rule"); sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Hana (Saipan) x Kanoa (2023-04-06); Latte x Kanoa (2023-04-23); MP United x Matansa (2023-04-23); Hana (Saipan) x Paire (2023-04-23); Hana (Saipan) x Matansa (2023-05-21); Kanoa x Paire (2023-05-21); Latte x MP United (2023-06-01); Paire x Latte (2023-05-28); Matansa x Kanoa (2023-05-28); MP United x Hana (Saipan) (2023-05-28); Paire x Hana (Saipan) (2023-06-04)
- 2023 Fall: a MSL 1 de outubro a novembro de 2023, com 6 clubes: a RSSSF tem 11 jogos, a tabela de 6/11 ("Reported Table", 8 jogos cada; "two more losses than wins; total goal difference -8") e o 1º da tabela final (Eleven Tiger, 10 jogos, 8-2-0, 26 pontos); o Tan Holdings virou Latte FC; o 2º é o Kanoa ("Runners-up: 2023 Fall", artigo do Kanoa FC na Wikipédia), sem os números; o Eleven Tiger representou as Marianas no Marianas Club Championship de 16/12/2023 (fora do pacote); sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Paire x MP United (2023-11-07); Kanoa x Latte (2023-11-07); Paire x MP United (2023-11-09); a tabela final conta 10 jogos do Eleven Tiger (o Matansa); a página tem 4 dele
- 2024 Spring: a fase regular de março a maio de 2024, em turno e returno com 5 clubes (a tabela final da RSSSF sem os gols; a da Wikipédia tem os gols), e o playoff dos 4 primeiros (semifinal, 3º lugar e final, no NMI Soccer Training Center); o Eleven Tiger voltou a se chamar Matansa; a tabela final da RSSSF (sem os gols) conta os 20 jogos da fase regular; a página tem 15; a tabela da Wikipédia tem os mesmos números e os gols (Kanoa 29-9, MP United 21-12, Matansa 21-12, Paire 16-28, Development Team 6-32); artilheiro fora (D-75, as fontes não se conferem): Markus Toves (Kanoa), 13 gols na lista da Wikipédia ("Marianas Soccer League 1") e 14 na NMIFA ("Kanoa FC bags MSL 1 and 2 titles", 29/05/2024: "The Golden Boot Award winner for MSL 1 was Markus Toves who scored 14 goals"), a fonte que a Wikipédia cita
- 2024 Fall: a fase regular de setembro a novembro de 2024, em turno e returno com 4 clubes, e o playoff dos 4 (semifinal, 3º lugar e final); correção na página da RSSSF: a data do Men's Development Team 0-5 Kanoa abre com chave ("{Oct 16]"); sem a correção, o jogo ficaria com a data de cima (13/10)
- 2025 Spring: a fase regular de fevereiro a abril de 2025, em turno e returno com 5 clubes, e o playoff (rodada preliminar do 4º com o 5º, semifinal, 3º lugar e final); os muitos 5-0 vêm da "skunk rule" (a Wikipédia dá os placares de campo: Kanoa 42-3 na tabela, 8-0 na semifinal com o Development Team); a tabela da RSSSF fecha com os jogos dela; a da Wikipédia (e a matriz) tem os placares de campo, sem a "skunk rule" (Kanoa 42-3, MP United 34-21, Development Team 2 3-55; MP United 14-0 Development Team 2, Matansa 7-0 MP United, Development Team 2 2-10 MP United, Development Team 2 0-13 Kanoa), e o MP United x Development Team de 30/03 com 2-1 (a RSSSF dá 2-0; o Development Team fica com 6 gols pró na Wikipédia e 5 na RSSSF): fica a RSSSF
- 2025 Fall: a Fall League de 2025, de setembro a novembro, em três turnos com 4 clubes (9 jogos cada), sem playoff; os 5-0, 6-1 e 7-2 vêm da "skunk rule"; a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 6 par(es) (MP United x Marianas Development Team; Kanoa x Marianas Development Team 2; Marianas Development Team 2 x Marianas Development Team; Marianas Development Team x Kanoa; Marianas Development Team 2 x MP United; MP United x Kanoa): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista
- 2026: um torneio só em 2026, em três turnos com 5 clubes (12 jogos cada, um de folga por rodada): parado em abril, depois da 5ª rodada, pelos estragos do tufão Sinlaku, e terminado de setembro a dezembro; os 5-0 e 6-1 vêm da "skunk rule"; o Latte (o antigo Tan Holdings) voltou da MSL 2 ([N]); a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 10 par(es) (Kanoa x MP United; Latte x Marianas Development Team; Marianas Development Team x Matansa; MP United x Latte; Latte x Kanoa; Matansa x MP United; MP United x Marianas Development Team; Kanoa x Matansa; Matansa x Latte; Marianas Development Team x Kanoa): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Latte: 6
- Inter Godfather's: 5
- MP United: 5
- Matansa: 4
- Kanoa: 4
- Wild Bill's: 3
- Teen Ayuyu: 2
- L&S/Kyung-Seung: 1
- All Blue: 1
- Sem campeão: 2018 Fall, 2020 Spring

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2006/07 | L&S/Kyung-Seung | Inter Godfather's |
| 2007 | Inter Godfather's | KFAS |
| 2008 Spring | Inter Godfather's | KFAS |
| 2008 Fall | Inter Godfather's | MP United |
| 2009 | Inter Godfather's | MP United |
| 2010 | MP United | KFAS |
| 2011 | Inter Godfather's | — |
| 2012 Spring | Wild Bill's | Inter Godfather's |
| 2012 Fall | Latte | Wild Bill's |
| 2013 Spring | Wild Bill's | MP United |
| 2013/14 | Wild Bill's | Latte |
| 2014 Fall | MP United | Inter Godfather's |
| 2015 Spring | Latte | Wild Bill's |
| 2016 Spring | Latte | — |
| 2016 Fall | MP United | Latte |
| 2017 Spring | MP United | Teen Ayuyu |
| 2017 Fall | Latte | Teen Ayuyu |
| 2018 Spring | MP United | Paire |
| 2018 Fall | — | — |
| 2019 Spring | Teen Ayuyu | The Old B Bank |
| 2019 Fall | All Blue | Paire |
| 2020 Spring | — | — |
| 2021 Spring | Latte | Teen Ayuyu |
| 2021 Fall | Teen Ayuyu | Latte |
| 2022 Spring | Matansa | Latte |
| 2022 Fall | Latte | Northern Mariana Islands U-17 |
| 2023 Spring | Matansa | MP United |
| 2023 Fall | Matansa | Kanoa |
| 2024 Spring | Kanoa | Matansa |
| 2024 Fall | Matansa | Kanoa |
| 2025 Spring | Kanoa | MP United |
| 2025 Fall | Kanoa | MP United |
| 2026 | Kanoa | MP United |

**Rebaixados marcados na classificação:** 5 em 4 edições (só onde a tabela publicada marca a queda); quem mais caiu: Matansa (2), SKY FC (1), Paire (1), KFAS (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/nmi-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **2012 Fall · 1:** «Wai Wo Lee 42, 87 Li Guang Lin ~65» → «Wai Wo Lee 42, 87, Li Guang Lin ~65»: 7ª rodada, Tan Holdings 3-0 Wild Bill's: falta a vírgula entre o 2º gol do Wai Wo Lee (87) e o autor seguinte (Li Guang Lin, ~65)
- **2024 Fall · 1:** «{Oct 16]» → «[Oct 16]»: a data do Men's Development Team 0-5 Kanoa abre com chave ("{Oct 16]"); sem a correção, o jogo ficaria com a data de cima (13/10)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 11)

- **2008 Spring:** a "Top of Table" final (9 jogos) fecha com os jogos, contando os da 5ª e da 9ª rodadas só com o vencedor; a tabela da 8ª rodada da RSSSF é igual à "Latest known full table" da Wikipédia, e a matriz da Wikipédia (um jogo por par) é igual aos jogos dela
- **2010:** a "Top Final Table" (14 jogos) conta os jogos que a página não tem: há 36 dos 56 (5 só com o vencedor); a matriz "Known results" da Wikipédia (um jogo por par) é igual nos 28 jogos que ela tem; o ogol (edição "2010", só com o campeão) dá o Inter Godfather's: erro do ogol (a RSSSF, a Wikipédia e o Saipan Tribune de 27/07/2010, "MP United rules men's league", dão o MP United)
- **2011:** o ogol (edição "2011", só com o campeão) dá o MP United: erro do ogol (a RSSSF e o Marianas Variety de 19/12/2011, "Inter Godfather's bags men's league title", dão o Inter Godfather's)
- **2013/14:** a classificação final ("Final Standings", 21 jogos de cada clube, os três turnos da divisão 1) conta os jogos que a página não tem: há 55 dos 84; os jogos com a divisão 2 não entram nela (a conta fecha em 21 por clube sem eles)
- **2016 Fall:** a classificação final conta resultados que a página não tem: o MP United com 7 jogos e uma derrota (a página tem 6 vitórias e o MP United x Matansa sem resultado, que não pode ser a derrota: o Matansa ficou com os 4 pontos dos jogos listados), o Paire com 7 pontos (4 nos jogos listados) e o KFAS com 3 (0 nos jogos listados; o KFAS x Matansa da 6ª rodada está sem resultado)
- **2019 Spring:** o ogol (edição "2019", só com o campeão) dá o "NMI Women National Team" (a seleção feminina, que jogou a divisão B): erro do ogol
- **2019 Fall:** o ogol (edição "2019", só com o campeão) dá o "NMI Women National Team": erro do ogol
- **2022 Spring:** a tabela de 3/06 conta 14 jogos da fase regular; a página tem 8
- **2023 Fall:** a tabela final conta 10 jogos do Eleven Tiger (o Matansa); a página tem 4 dele
- **2024 Spring:** a tabela final da RSSSF (sem os gols) conta os 20 jogos da fase regular; a página tem 15; a tabela da Wikipédia tem os mesmos números e os gols (Kanoa 29-9, MP United 21-12, Matansa 21-12, Paire 16-28, Development Team 6-32)
- **2025 Spring:** a tabela da RSSSF fecha com os jogos dela; a da Wikipédia (e a matriz) tem os placares de campo, sem a "skunk rule" (Kanoa 42-3, MP United 34-21, Development Team 2 3-55; MP United 14-0 Development Team 2, Matansa 7-0 MP United, Development Team 2 2-10 MP United, Development Team 2 0-13 Kanoa), e o MP United x Development Team de 30/03 com 2-1 (a RSSSF dá 2-0; o Development Team fica com 6 gols pró na Wikipédia e 5 na RSSSF): fica a RSSSF

### Identidade dos clubes

Regras em `coleta/nmi-1/clubes_nmi.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da liga das Ilhas Marianas do Norte: o nome de exibição de cada grafia das fontes (RSSSF, Wikipédia, ogol).

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são as notas
da RSSSF ("[*1] Korean FA were renamed FC Arirang after round 1"), os artigos dos clubes e das temporadas na Wikipédia
em inglês (data/coleta/nmi-1/wikipedia/clubes/ e temporadas/) e o campeão de cada edição no ogol
(data/coleta/nmi-1/ogol/campeoes.json). As regras foram conferidas casando a tabela da RSSSF com os jogos e com a tabela
da Wikipédia pelos números (importar.py). Quase todos os clubes têm o nome do patrocinador (um bar, um hotel, uma
empresa): o nome do patrocinador é o nome do clube nas fontes, e só sai quando o clube trocou de nome (Tan Holdings ->
Latte).

Os casos:
- Inter Godfather's = Fiesta Inter Saipan (2006/07 a 2008 Spring; "Fiesta Inter", "Inter") = Inter-Godfather's (2008
  Fall): "The Inter Godfather's, previously known as Fiesta Inter Saipan ... based in Garapan" (Wikipedia, Inter
  Godfather's); a lista de campeões da RSSSF soma os dois ("incl. Fiesta Inter Saipan"); o ogol dá os títulos de 2007 a
  2010 ao "Inter Godfather's Saipan" (48641). A última campanha com o nome próprio é a 2015 Spring.
- Paire = Paire FC = Paire/Inter Godfather's (2016 Spring) = Paire/Inter (2016 Fall) = Paire/Hawaiian Rock (2017 Spring):
  o time conjunto do Paire com o Inter Godfather's ("Inter apparently renamed Hawaiian Rock") voltou a se chamar só
  Paire ("Paire/Hawaiian Rock renamed Paire", RSSSF 2017 Fall) e seguiu com a história do Paire: fica o Paire (D-29 a:
  a fusão continua o clube que ficou com a história). O Inter Godfather's para em 2015 Spring.
- Wild Bill's = Independents (2006/07, renomeado depois da 1ª rodada de 2007: "Independents were renamed Wild Bill's after
  round 1"; de novo Independents em 2008 Spring) = Independent FC / Independent Football Club (2009) = Will Bill's (2008
  Fall, erro de digitação) = Wild Bills = Wild Bill's Independents FC (2015 Spring) = Independent (2013/14). O artigo da
  Wikipédia é "IFC Wild Bills" (o logo diz "Wild Bill's Independents Futbol Club"); o ogol dá os títulos de 2012 a 2014
  ao "Wild Bills Independents Futbol Club" (98412). Fica "Wild Bill's", o nome dos 3 títulos na lista da RSSSF. O
  "Independents FC" da divisão B de 2011 e o "IFC/Thundercats" da divisão B de 2017 (fora do pacote) são outros times do
  mesmo grupo. O Young Guns de 2010 ("Independents Young Guns were only U-18 team") fica à parte.
- MP United = Marianas Pacific United = MP United A (2011; o MP United B jogou a divisão B) = MP United-PTI (2008 Fall) =
  Pacific Telecom (2007) = PTI Guardians (2006/07): "[*3] new name for PTI Guardians" (RSSSF 2007); "Pacific Telecom
  competing under the name MP United - PTI" (Wikipédia, 2008 Northern Mariana Championship); a Wikipédia de 2006/07
  liga "PTI Guardians" ao artigo do MP United. O "MP United 2" da MSL 2 (fora) é o time B.
- KFAS (Korean Football Association on Saipan) = Korean FA (2007, 1ª rodada; 2009; 2013/14) = FC Arirang / Arirang FC
  (2007 e 2008): "Korean FA were renamed FC Arirang after round 1" (2007) e "FC Arirang apparently were renamed Korean
  FA" (2009) = Korean Senior / Korea Senior (2010: "named Korean FA in the previous season", Wikipédia) = Korean
  Football Association (2011). O Korean FA Juniors (2009) = Korean Junior / Korea Junior (2010) é outro time (o dos
  jovens da associação), à parte. O Korean One de 2006/07 ("Korea One") fica à parte: nenhuma fonte o liga ao KFAS.
- Latte = Tan Holdings (2010 a 2023 Spring) = Tan Holdings FC: "The club was known as Tan Holdings FC because of a
  sponsorship by the Tan Holdings Corporation from its founding to August 2023 when it rebranded to its current name"
  (Wikipedia, Latte FC); "[*] Tan Holdings FC were renamed Latte FC" (RSSSF 2023 Fall); o ogol dá os títulos de 2016,
  2017 e 2020/21 ao "Latte Football Club" (98405). Nome de exibição sem o patrocinador: "Latte". O "[N]" da tabela de
  2026 marca a volta à MSL 1 (o Latte jogou a MSL 2 de 2025).
- Matansa = Matansa FC = Matansa Football Club (2009 em diante) = Eleven Tiger / Eleven Tiger FC (2021 Fall a 2023
  Fall): "In 2021, Matansa's first team began competing under the name Eleven Tiger FC ... In Spring 2024, the club
  began competing in the top-flight as Matansa FC" (Wikipedia, Matansa FC; o artigo "Eleven Tiger FC" redireciona para
  ele); "Eleven Tiger apparently was a (temporary) name for the first team of Matansa" (RSSSF 2021). Um clube só
  (decisão (4) do Guilherme de 23/12/2026); a RSSSF conta os títulos em separado ("Eleven Tiger 3", "Matansa 1"). O
  Matansa da divisão B de 2022 e 2023 e o "Matansa 2" da MSL 2 são o time B (fora do pacote).
- Kanoa = Kanoa FC = Kanoa Resort (divisão B de 2012 Fall): "Kanoa FC was founded in 2012 ... has participated in the
  Marianas Soccer League 1 since the 2013 fall season" (Wikipedia). O "Kanoa 2" da MSL 2 é o time B (fora).
- Teen Ayuyu = CNMI U-16 National Team (2017 Spring, "aka Teen Ayuyus") = U-18 National Team A / U18 NT A (2021 Spring e
  Fall) = NMI U18 (2021 Fall, o campeão "CNMI U-18" da lista): a seleção de base das Marianas, um clube só, como a RSSSF
  conta ("Teen Ayuyu (CNMI U-18) 2"; decisão (3) do Guilherme). "Team Ayuyu is made up of players in the CNMI's U-16 and
  U-18 training pool" (RSSSF 2017 Fall).
- All Blue (2019 Fall e 2020 Spring; "All Blue are the national U-19 team") fica à parte (decisão (3)); a Wikipédia liga
  os dois ao artigo da seleção sub-18 e dá a ele o título de 2021 Fall (na observação da edição).
- As outras seleções de base, com o nome da época (decisão (3)): Northern Mariana Islands U-18 B (o "U-18 National Team
  B" de 2021 Spring), Northern Mariana Islands U-17 ("NMI U17", "U-17 National Team", 2022), Northern Mariana Islands
  U-15 ("NMI U15 NT", "NMI U15 MNT", 2023 Fall), com o nome do país em inglês, como "Tahiti U-17" e "Kyrgyzstan U-17"
  no banco. O Marianas Development Team ("Men's Development Team", 2024 e 2026; "Men's Development Team 1", 2025) é o
  time de desenvolvimento da federação (o nome da Wikipédia: "Marianas Development Team"); o "Men's Development Team 2"
  de 2025 é o segundo time dele, à parte ("Marianas Development Team 2"). O 1 de 2025 = o de 2024 e 2026: a confirmar.
- The Old B Bank (2018 Fall a 2021 Spring) é outro clube que o Okadaya (2017 Fall e 2018 Spring): "The Old B Bank is a
  new team formed mostly out of former Okadaya players" (RSSSF 2018): time novo, não troca de nome (D-29 a).
- L&S/Kyung-Seung (de Sadog Tasi, campeão de 2006/07; "L&S/Kyung Seung", "L&S/Jyung Seung") e Onwell Manufacturing (de
  Susupe; "Onwell", "aka Thai Squad"), Real Mariana, Korean One, Alliance, Bangladeshi SC ("Bamgladeshi SC" é erro de
  digitação), Multinational FC, Ol' Aces, Remington, Young Guns, Baek Du San, SKY FC, Sun Palace, Okadaya, Winners &
  Pacific Eco., Victory FC, The One, Hana: um nome só nas fontes.
- Homônimos (o testar_carga recusa nome repetido): "Alliance" (Tanzânia) -> "Alliance (Saipan)"; "Hana FC" (Ilhas
  Salomão) -> "Hana (Saipan)"; "Victory" (Haiti) -> "Victory (Saipan)". Os outros nomes não existem no banco nem nos
  pacotes (consulta de 23/12/2026).
- Os clubes da divisão B/2 que aparecem só nos jogos entre as divisões (2013/14: Shirley's, Thundercats, Sun Palace,
  Women's National Team) ficam fora do pacote (importar.py); têm regra aqui só para o texto da observação.
Todos são de Saipan (região "Saipan", o município da ilha); a cidade é a da RSSSF quando ela diz (Garapan, Sadog Tasi,
Susupe).

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região, país).
```

## 8. O que não deu para coletar

- **Edições sem jogos:** 2 (2013 Spring, 2016 Spring).
- **Edições sem jogos** (2): 2013 Spring, 2016 Spring.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

## 10. Arquivos e comandos

Código em `coleta/nmi-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol a liga das Ilhas Marianas do Norte para data/coleta/nmi-1/ogol/ (só a pesquisa de escopo, por ora): |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga das Ilhas Marianas do Norte para data/coleta/nmi-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/nmi-1/wikipedia/: |
| `campeoes.py` | Campeão de cada edição da liga das Ilhas Marianas do Norte. |
| `clubes_nmi.py` | Clubes da liga das Ilhas Marianas do Norte: o nome de exibição de cada grafia das fontes (RSSSF, Wikipédia, ogol). |
| `explicacoes.py` | Correções e casos especiais da liga das Ilhas Marianas do Norte, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga das Ilhas Marianas do Norte, já com o nome de exibição dos clubes (clubes_nmi.py). |
| `importar.py` | Monta o pacote da liga das Ilhas Marianas do Norte (nmi-1) em data/coleta/nmi-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga das Ilhas Marianas do Norte (data/coleta/nmi-1/rsssf/, pasta tablesn/ da RSSSF). |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/nmi-1.md) a partir do pacote e de data/coleta/nmi-1/conferencia_detalhe.json. |
| `wiki.py` | Tabelas e matrizes de resultados dos artigos de temporada da Wikipédia em inglês (data/coleta/nmi-1/wikipedia/ |

- Fontes baixadas: `data/coleta/nmi-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-nmi-1/`.
- Pacote: `data/coleta/nmi-1/pacote/`; relatório: `docs/coleta/nmi-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/nmi-1/baixar_ogol.py
python coleta/nmi-1/baixar_rsssf.py
python coleta/nmi-1/baixar_wikipedia.py
python coleta/nmi-1/importar.py
python coleta/nmi-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py nmi-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

