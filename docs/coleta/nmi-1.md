# Campeonato Norte-Marianense (1ª divisão das Ilhas Marianas do Norte) — coleta de dados

Gerado por `python coleta/nmi-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/nmi-1/pacote/`.

**Edições:** 33. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões da RSSSF inteira
(`nmarianaschamp.html`, de Hans Schöggl, atualizada em 3/12/2026), de 2006/07 a 2026, um torneio por edição, como o
Apertura e o Clausura do Belize: até 2011 um por ano; de 2012 a 2025 dois, Spring e Fall (2013/14 é o Fall longo de
2013; não houve 2014 Spring); 2026 um só. São os 31 títulos e 2018 Fall (tufão Yutu) e 2020 Spring (covid-19),
abandonados, sem campeão, com a tabela do abandono. Títulos: Latte 6, Inter Godfather's 5, MP United 5, Matansa 4, Kanoa 4, Wild Bill's 3, Teen Ayuyu 2, L&S/Kyung-Seung 1, All Blue 1.

Decisões do Guilherme (23/12/2026): (1) os nomes "2012 Spring", "2012 Fall"; os de torneio único com o ano ("2009",
"2026"); os que cruzam o ano "2006/07" e "2013/14"; (2) 2021 Fall: o campeão é o "CNMI U-18" da RSSSF (o Teen Ayuyu, que
ganhou a final nos pênaltis), com o All Blue da Wikipédia na observação; (3) as seleções de base como clubes, com o nome
da época: o Teen Ayuyu = CNMI U-18 (um clube, como a RSSSF conta); o All Blue à parte; (4) o Eleven Tiger = Matansa FC,
um clube só (o nome de 2021 a 2023); o Matansa da divisão B de 2022 e 2023 é o time B (fora); (5) o código do país é NMI
(o da AFC; as Marianas não são membro da FIFA), na AFC. Os playoffs são fases da edição. Ficam fora 2005 (cancelado),
2015 Fall e 2020 Fall (não disputados), a divisão B (Division B, Division 2, MSL 2), as copas (Marcos Alonso Cup,
President's Cup, Saipan Cup, Han Nam Market Cup, Yearend Tournament, Plate Championship, a Cup/Fall League de 2011), o
"Inter-Group Play" de 2012, os jogos com a divisão 2 de 2013/14, o Marianas Club Championship (contra o campeão de Guam)
e o futebol feminino.

**O que há:** a liga é pequena (4 a 8 clubes, quase todos com o nome do patrocinador) e as fontes são irregulares. Jogos
com data em quase todas as edições, mas muitas só com parte deles (formato "jogos incompletos"): resultados só com o
vencedor ("bt", "lt", "drw"), W.O. e jogos sem resultado. 2013 Spring e 2016 Spring sem jogos (só a tabela). Tabela final
completa em 21 edições; nas outras, a última que houver ou só o topo. Autores dos gols em 2012 Fall (quase todos os jogos)
e em algumas finais. De 2021 em diante vale a "skunk rule": a vitória conta por no máximo 5 gols (o placar que conta fica
no jogo e o de campo na observação).

**Fontes:** RSSSF (`data/coleta/nmi-1/rsssf/`, pasta `tablesn/`: a lista de campeões e as 22 páginas de temporada,
`nmarianas05` a `nmarianas2013` e `nmi2014` a `nmi2026`; o trecho de cada edição em `ler_rsssf.TRECHO`); Wikipédia em
inglês (o artigo "Marianas Soccer League 1", os artigos de temporada de 2006/07 a 2010, 2012, 2019, 2024 e 2025, com
tabela e às vezes matriz de resultados, e os artigos dos clubes em `data/coleta/nmi-1/wikipedia/clubes/`); ogol
(competição "liga-das-ilhas-marianas-setentrionais", id 2957: 17 edições anuais, todas só com o campeão, sem jogos; o
campeão em `data/coleta/nmi-1/ogol/campeoes.json`, as páginas em `data/cache/ogol-nmi-1/`).

**Clubes:** 35, todos de Saipan (país NMI). Identidade pela regra D-29 a (motivos no `coleta/nmi-1/clubes_nmi.py`):
Inter Godfather's = Fiesta Inter Saipan; Wild Bill's = Independents = Independent FC = Wild Bill's Independents FC;
MP United = Marianas Pacific United = MP United-PTI = Pacific Telecom = PTI Guardians; KFAS = Korean FA = FC Arirang =
Korean Senior; Latte = Tan Holdings (o nome sem o patrocinador, desde agosto de 2023); Matansa = Eleven Tiger; Kanoa =
Kanoa Resort; Paire = Paire/Inter Godfather's = Paire/Hawaiian Rock (o time conjunto de 2016 e 2017 ficou com a história
do Paire); Teen Ayuyu = CNMI U-16 National Team = U-18 National Team A = NMI U18. Clubes à parte: o Korean FA Juniors
(Korean Junior), o Korean One, o Young Guns (o sub-18 do Independents), o The Old B Bank (time novo, com ex-jogadores do
Okadaya), o All Blue (sub-19), o Northern Mariana Islands U-18 B, U-17 e U-15, o Marianas Development Team ("Men's
Development Team") e o Marianas Development Team 2. Homônimos com a cidade: Alliance (Saipan), Hana (Saipan), Victory
(Saipan).

**Regras:** placar oficial (o da "skunk rule" de 2021 em diante); jogo dado com o placar dado (`awd`); W.O. sem o
placar dado como `wo_m`/`wo_v`; vitória sem placar conhecido como `vit_m`/`vit_v` e empate sem placar como `emp` (a regra
da Oceania de 23/12/2026); "-" e "n/p" (não jogado ou sem resultado) fora dos jogos, na observação. Datas da RSSSF (a
data incerta fica com a nota: o dia com "?" com "data incerta (a página: 09/09?)", D-246; o ano é o da edição, e nas que cruzam o ano, julho a dezembro no ano de início). O mando é
o da lista da RSSSF (a liga joga num campo só por vez). Classificação: a tabela final da RSSSF (ou a do abandono, ou a
última que houver), com o campeão e o vice (o finalista) em cima, depois a fase alcançada no playoff (D-02, D-263: o 3º
e o 4º pela disputa do 3º lugar; os perdedores da semifinal, das quartas e da rodada preliminar, cada um na ordem da
tabela) e os outros na ordem da tabela, como no aus-1; os
números são os da fase regular; 2008 Fall e 2023 Spring pelo playoff, sem os números; 2011 só com o campeão. Pontos por
vitória: 3. Artilheiro: o publicado (RSSSF ou Wikipédia).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com os jogos completos; nas
outras, a diferença são os jogos que a página não tem); a tabela e a matriz da Wikipédia contra a RSSSF; o campeão do
ogol contra a lista (o ogol erra 2010, 2011 e 2019).

**Edições sem jogos:** 2 (2013 Spring, 2016 Spring).

**Resumo:** 718 jogos, 104 gols com autor (2012 Fall: 51, 2014 Fall: 2, 2017 Fall: 3, 2018 Spring: 4, 2019 Spring: 5, 2021 Fall: 31, 2023 Spring: 3, 2024 Fall: 5); sem cartões (nenhuma fonte os tem).

| Temporada | Clubes | Jogos | Esperados | Gols | c/ autor | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 2006/07 | 8 | 22 | 22 | 88 | 0 | L&S/Kyung-Seung | Inter Godfather's |
| 2007 | 5 | 14 | 14 | 69 | 0 | Inter Godfather's | KFAS |
| 2008 Spring | 6 | 26 | 27 | 145 | 0 | Inter Godfather's | KFAS |
| 2008 Fall | 4 | 4 | ? | 8 | 0 | Inter Godfather's | MP United |
| 2009 | 7 | 42 | 42 | 232 | 0 | Inter Godfather's | MP United |
| 2010 | 8 | 36 | 56 | 151 | 0 | MP United | KFAS |
| 2011 | 6 | 26 | ? | 102 | 0 | Inter Godfather's | — |
| 2012 Spring | 5 | 20 | 20 | 73 | 0 | Wild Bill's | Inter Godfather's |
| 2012 Fall | 5 | 20 | 20 | 59 | 51 | Latte | Wild Bill's |
| 2013 Spring | 2 | 0 | ? | 0 | 0 | Wild Bill's | MP United |
| 2013/14 | 8 | 55 | 84 | 224 | 0 | Wild Bill's | Latte |
| 2014 Fall | 6 | 17 | 17 | 60 | 2 | MP United | Inter Godfather's |
| 2015 Spring | 6 | 30 | 30 | 134 | 0 | Latte | Wild Bill's |
| 2016 Spring | 5 | 0 | ? | 0 | 0 | Latte | — |
| 2016 Fall | 6 | 15 | ? | 54 | 0 | MP United | Latte |
| 2017 Spring | 6 | 30 | 30 | 112 | 0 | MP United | Teen Ayuyu |
| 2017 Fall | 7 | 25 | 25 | 105 | 3 | Latte | Teen Ayuyu |
| 2018 Spring | 7 | 36 | 36 | 155 | 4 | MP United | Paire |
| 2018 Fall | 7 | 6 | 6 | 37 | 0 | — | — |
| 2019 Spring | 7 | 28 | 28 | 211 | 5 | Teen Ayuyu | The Old B Bank |
| 2019 Fall | 5 | 20 | 20 | 117 | 0 | All Blue | Paire |
| 2020 Spring | 6 | 9 | 9 | 67 | 0 | — | — |
| 2021 Spring | 8 | 56 | 56 | 223 | 0 | Latte | Teen Ayuyu |
| 2021 Fall | 6 | 20 | 20 | 81 | 31 | Teen Ayuyu | Latte |
| 2022 Spring | 5 | 8 | 14 | 58 | 0 | Matansa | Latte |
| 2022 Fall | 5 | 13 | 13 | 59 | 0 | Latte | Northern Mariana Islands U-17 |
| 2023 Spring | 6 | 24 | ? | 85 | 3 | Matansa | MP United |
| 2023 Fall | 6 | 8 | 30 | 43 | 0 | Matansa | Kanoa |
| 2024 Spring | 5 | 19 | 24 | 89 | 0 | Kanoa | Matansa |
| 2024 Fall | 4 | 16 | 16 | 80 | 5 | Matansa | Kanoa |
| 2025 Spring | 5 | 25 | 25 | 124 | 0 | Kanoa | MP United |
| 2025 Fall | 4 | 18 | 18 | 106 | 0 | Kanoa | MP United |
| 2026 | 5 | 30 | 30 | 165 | 0 | Kanoa | MP United |

## Conferência e observações, edição a edição

### 2006/07

- Formato: pontos corridos, 8 clubes, turno único.
- Jogos: RSSSF.
- o Northern Mariana Islands Invitational Championship de dezembro de 2006 a janeiro de 2007, em turno único com 8 clubes; o Onwell Manufacturing ("Thai Squad") entrou nas férias de fim de ano, depois da 2ª rodada; os jogos que faltavam não foram jogados ("remaining matches not played"): o Real Mariana e o Independents (o Wild Bill's) ficaram com 5 jogos e o Onwell com 4; o PTI Guardians x Korean One da 2ª rodada foi abandonado com 0-2 no 2º tempo, e o resultado ficou; a Marcos Alonso Cup de fevereiro de 2007 fica de fora (copa).
- Wikipédia: 8 linhas iguais às da RSSSF.
- matriz da Wikipédia: 22 placares iguais aos da RSSSF.

### 2007

- Formato: pontos corridos, 5 clubes, turno único e playoff (semifinal, disputa do 3º lugar e final).
- Jogos: RSSSF.
- a liga de julho a setembro de 2007, em turno único com 5 clubes (um de folga por rodada), e o playoff dos 4 primeiros (semifinal, 3º lugar e final; a RSSSF: "season to end September with an intra-island derby between the top two teams"); o Korean FA virou FC Arirang e o Independents virou Wild Bill's depois da 1ª rodada; a semifinal FC Arirang x Wild Bill's só tem o vencedor ("bt"); a President's Cup de agosto fica de fora (copa).
- Wikipédia: 5 linhas iguais às da RSSSF.
- matriz da Wikipédia: 10 placares iguais aos da RSSSF.
- ogol (campeão): igual (Inter Godfather's Saipan, edição "2007").

### 2008 Spring

- Formato: jogos incompletos; pontos corridos, 6 clubes, turno e returno (a tabela final tem 9 jogos de cada: a 10ª rodada não aparece na RSSSF).
- Jogos: RSSSF.
- a Winter (Spring) League de janeiro a abril de 2008, em turno único de 9 rodadas com 6 clubes; a 5ª e a 9ª rodadas só têm o vencedor ("bt", "drw"), e o Independents x Ol' Aces da 9ª não tem resultado; a classificação: os 3 primeiros pela "Top of Table" final (9 jogos, sem os gols); do 4º ao 6º, a ordem da última tabela completa (8ª rodada, 7 jogos), sem os números (com 10 pontos, o Independents só pode ter acabado em 4º; o Multinational, que perdeu a 5ª e a 9ª rodadas, ficou com 7; o Ol' Aces tinha 0 e no máximo 3); o campeão é o Fiesta Inter Saipan ("Champions: Fiesta Inter Saipan"), que a lista chama de Inter Godfather's; a President's Cup e a Saipan Cup de 2008 ficam de fora (copas).
- sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Wild Bill's x Ol' Aces.
- a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 4 par(es) (Onwell Manufacturing x Ol' Aces; Inter Godfather's x Wild Bill's; Wild Bill's x KFAS; KFAS x Multinational FC): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista.
- a "Top of Table" final (9 jogos) fecha com os jogos, contando os da 5ª e da 9ª rodadas só com o vencedor; a tabela da 8ª rodada da RSSSF é igual à "Latest known full table" da Wikipédia, e a matriz da Wikipédia (um jogo por par) é igual aos jogos dela.
- Wikipédia (tabela da 8ª rodada): 6 linhas iguais às da RSSSF.
- Wikipédia: 3 linhas iguais às da RSSSF.
- matriz da Wikipédia: 18 placares iguais aos da RSSSF.
- ogol (campeão): igual (Inter Godfather's Saipan, edição "2008").

### 2008 Fall

- Formato: jogos incompletos; fase de grupo com 4 clubes (só a ordem final) e playoff (semifinal, disputa do 3º lugar e final).
- Jogos: RSSSF.
- a Fall League de 2008, com 4 clubes: a fase de grupo só tem a ordem final ("Final Ranking"; os jogos e os números não são conhecidos, nem se foi turno único: "it is also not known whether teams played each other once or twice", Wikipédia) e o playoff: semifinais, 3º lugar e final (Inter Godfather's 1-1 MP United-PTI, 5-4 nos pênaltis; data incerta); a classificação é a do playoff; a ordem da fase de grupo está em tabelas_publicadas.
- ogol (campeão): igual (Inter Godfather's Saipan, edição "2008").

### 2009

- Formato: pontos corridos, 7 clubes, turno e returno.
- Jogos: RSSSF.
- a Men's League de junho a setembro de 2009, em turno e returno com 7 clubes (um de folga por rodada); o FC Arirang voltou a se chamar Korean FA; o Remington estreou; a Han Nam Market Cup, a President's Cup e o Yearend Tournament de 2009 ficam de fora (copas).
- Wikipédia: 7 linhas iguais às da RSSSF.
- matriz da Wikipédia: 42 placares iguais aos da RSSSF.
- ogol (campeão): igual (Inter Godfather's Saipan, edição "2009").
- Artilheiro: Joe Miller (MP United), 23.

### 2010

- Formato: jogos incompletos; pontos corridos, 8 clubes, turno e returno.
- Jogos: RSSSF.
- a NMIFA Men's Invitational Football League de março a julho de 2010, em turno e returno com 8 clubes (14 jogos cada): a RSSSF tem só parte dos jogos (a 5ª e a 8ª rodadas em parte só com o vencedor, "bt" [inferred]; a 12ª só com os vencedores, sem os adversários: "Inter Godfather's bt [?]", "[?] bt Young Guns"; da 13ª à final, a 13ª e o MP United 5-0 Young Guns de 25/07); a classificação são só os 3 primeiros da "Top Final Table" (o MP United, 13-1-0, 64-8; o Korean Senior e o Inter Godfather's sem os gols), e a última tabela completa é a da 11ª rodada (em tabelas_publicadas); o Young Guns era o time sub-18 do Independents ("the only U-18 team in this adult league").
- a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 4 par(es) (MP United x Young Guns; MP United x KFAS; Inter Godfather's x Latte; MP United x Inter Godfather's): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista.
- a "Top Final Table" (14 jogos) conta os jogos que a página não tem: há 36 dos 56 (5 só com o vencedor); a matriz "Known results" da Wikipédia (um jogo por par) é igual nos 28 jogos que ela tem; o ogol (edição "2010", só com o campeão) dá o Inter Godfather's: erro do ogol (a RSSSF, a Wikipédia e o Saipan Tribune de 27/07/2010, "MP United rules men's league", dão o MP United).
- artilheiro fora (D-75, uma fonte só): a lista da Wikipédia ("Marianas Soccer League 1") dá 15 gols ao Joe Miller (MP United), citando o Saipan Tribune de 27/07/2010 (fora do ar; o Web Archive recusou em 30/12/2026); a nota do Marianas Variety ("MP United Football Club crowned champions", mvariety.com/?p=119882, lida só no trecho da busca: o site recusou) dá a Chuteira de Ouro ao Miller com 21.
- Wikipédia: 3 linhas iguais às da RSSSF.
- matriz da Wikipédia: 28 placares iguais aos da RSSSF.
- Diferenças: tabela, MP United: RSSSF {'jogos': 14, 'v': 13, 'e': 1, 'd': 0, 'pontos': 40, 'gp': 64, 'gc': 8}, jogos {'jogos': 10, 'v': 9, 'e': 1, 'd': 0, 'pontos': 28, 'gp': 39, 'gc': 6}; tabela, KFAS: RSSSF {'jogos': 14, 'v': 10, 'e': 2, 'd': 2, 'pontos': 32}, jogos {'jogos': 9, 'v': 7, 'e': 0, 'd': 2, 'pontos': 21}; tabela, Inter Godfather's: RSSSF {'jogos': 14, 'v': 8, 'e': 1, 'd': 5, 'pontos': 25}, jogos {'jogos': 10, 'v': 6, 'e': 1, 'd': 3, 'pontos': 19}; o ogol (edição "2010", só com o campeão) dá Inter Godfather's Saipan.

### 2011

- Formato: jogos incompletos; pontos corridos, 6 clubes, turno e returno.
- Jogos: RSSSF.
- a Division A de março a maio de 2011, em turno e returno com 6 clubes: a RSSSF tem 30 jogos (alguns só com o vencedor ou o empate, "bt"/"lt"/"drw", e 4 sem resultado), a tabela da 5ª rodada e o campeão ("Champions: Inter Godfather's"): a classificação é só o campeão; o Inter Godfather's 4-2 Paire da 1ª rodada foi dado depois ao Paire ("apparently later awarded as a win to Paire"; a tabela da 5ª rodada conta a vitória do Paire); a Cup de outubro a dezembro ("also known as Fall League", com os clubes das divisões A e B em 2 grupos e playoff, ganha também pelo Inter Godfather's, 4-1 no Wild Bill's na final de 18/12) fica de fora: a lista de campeões da RSSSF tem um título só em 2011, o da Division A (a que ela marca "Champions"); o torneio de dezembro é uma copa: a RSSSF o chama de "Cup" e o Saipan Tribune dá à mesma final o título "Inter Godfather's rules FA Cup" (saipantribune.com/?p=157509; o site está fora do ar em 30/12/2026, visto só o título na busca); o Marianas Variety de 19/12/2011, citado pela Wikipédia, a chama de "men's league title"; o campeão é o mesmo nos dois torneios).
- sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): KFAS x Wild Bill's (2011-04-24); Paire x Inter Godfather's (2011-04-26); Inter Godfather's x Wild Bill's; Inter Godfather's x MP United.
- a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 5 par(es) (Baek Du San x Wild Bill's; Inter Godfather's x Baek Du San; MP United x KFAS; Paire x Baek Du San; Paire x KFAS): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista.
- o ogol (edição "2011", só com o campeão) dá o MP United: erro do ogol (a RSSSF e o Marianas Variety de 19/12/2011, "Inter Godfather's bags men's league title", dão o Inter Godfather's).
- Diferenças: o ogol (edição "2011", só com o campeão) dá MP United.

### 2012 Spring

- Formato: pontos corridos, 5 clubes, turno e returno.
- Jogos: RSSSF.
- a Spring League (A Division, a 1ª das duas divisões; o nome M-League é de agosto de 2012) de março a maio de 2012, em turno e returno com 5 clubes, todos os jogos no Oleai Sports Complex; o SKY FC caiu e o Tan Holdings subiu; os jogos entre as divisões de depois ("Inter-Group Play", "only some results are known and the goal of the tournament is not clear") ficam de fora.
- a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 8 par(es) (Paire x SKY FC; Inter Godfather's x KFAS; KFAS x SKY FC; Wild Bill's x Inter Godfather's; Wild Bill's x SKY FC; Paire x KFAS; Wild Bill's x Paire; Inter Godfather's x SKY FC): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista.
- Wikipédia: 5 linhas iguais às da RSSSF.
- matriz da Wikipédia: 17 placares iguais aos da RSSSF.
- ogol (campeão): igual (Wild Bills Independents Futbol Club, edição "2012").

### 2012 Fall

- Formato: pontos corridos, 5 clubes, turno e returno.
- Jogos: RSSSF.
- a Fall League (A Division) de setembro a dezembro de 2012, em turno e returno com 5 clubes, no Oleai Sports Complex; as rodadas 3 e 4 foram jogadas no fim; no KFAS x Wild Bill's da 8ª rodada, o KFAS saiu de campo com 1-1 e o jogo foi dado ao Wild Bill's por 0-3 (os autores do 1-1 em gols_texto); a tabela não tem os gols de 2 jogos ("without goals rd i; Wild Bill's scored 12 goals in both matches together"); o Paire caiu e o MP United subiu.
- correção na página da RSSSF: 7ª rodada, Tan Holdings 3-0 Wild Bill's: falta a vírgula entre o 2º gol do Wai Wo Lee (87) e o autor seguinte (Li Guang Lin, ~65).

### 2013 Spring

- Formato: sem jogos (só os 2 primeiros da tabela final, com 10 jogos cada).
- Jogos: nenhuma.
- a Spring League (M-League Division 1) de 10/03 a 20/05/2013: a RSSSF só tem os 2 primeiros ("Top Final Table": Wild Bill's, 10 jogos, 8-0-2, 24 pontos; MP United, 10 jogos, 19 pontos), sem os jogos nem os outros clubes; o Kanoa subiu da divisão 2 (artigo da temporada vazio na Wikipédia).
- ogol (campeão): igual (Wild Bills Independents Futbol Club, edição "2013").

### 2013/14

- Formato: jogos incompletos; pontos corridos, 8 clubes, três turnos.
- Jogos: RSSSF.
- a Fall League 2013/14 (M-League Division 1) de setembro de 2013 a junho de 2014, em três turnos com 8 clubes (21 jogos cada); a RSSSF tem parte dos jogos, por data (alguns com a data incerta, "[Oct ?]"), e a classificação final com os gols de só 3 clubes; o "Independent" de 18/05/2014 é o Wild Bill's (o Wild Bill's Independents).
- sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Wild Bill's x Paire (2014-02-05); MP United x Wild Bill's.
- 4 jogos com clubes da divisão 2 ("Inter-Division Matches"), fora do pacote: Matansa 3-0 Thundercats; Kanoa 5-0 Women's National Team; Paire 8-0 Sun Palace; Latte 6-0 Shirley's.
- a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 17 par(es) (Kanoa x MP United; Latte x Inter Godfather's; Wild Bill's x Paire; KFAS x Matansa; Wild Bill's x KFAS; Paire x Kanoa; Inter Godfather's x Matansa; Inter Godfather's x Kanoa; Wild Bill's x Latte; MP United x Matansa; KFAS x Paire; Inter Godfather's x Paire; Wild Bill's x Matansa; Latte x Kanoa; Wild Bill's x MP United; KFAS x MP United; Latte x MP United): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista.
- a classificação final ("Final Standings", 21 jogos de cada clube, os três turnos da divisão 1) conta os jogos que a página não tem: há 55 dos 84; os jogos com a divisão 2 não entram nela (a conta fecha em 21 por clube sem eles).
- ogol (campeão): igual (Wild Bills Independents Futbol Club, edição "2013").
- Diferenças: tabela, Wild Bill's: RSSSF {'jogos': 21, 'v': 17, 'e': 4, 'd': 0, 'pontos': 55}, jogos {'jogos': 16, 'v': 12, 'e': 4, 'd': 0, 'pontos': 40}; tabela, Latte: RSSSF {'jogos': 21, 'v': 14, 'e': 2, 'd': 5, 'pontos': 44}, jogos {'jogos': 13, 'v': 8, 'e': 2, 'd': 3, 'pontos': 26}; tabela, Inter Godfather's: RSSSF {'jogos': 21, 'v': 13, 'e': 2, 'd': 6, 'pontos': 41}, jogos {'jogos': 14, 'v': 7, 'e': 1, 'd': 6, 'pontos': 22}; tabela, KFAS: RSSSF {'jogos': 21, 'v': 11, 'e': 5, 'd': 5, 'pontos': 38}, jogos {'jogos': 15, 'v': 8, 'e': 4, 'd': 3, 'pontos': 28}; tabela, Paire: RSSSF {'jogos': 21, 'v': 8, 'e': 3, 'd': 10, 'pontos': 27, 'gp': 31, 'gc': 36}, jogos {'jogos': 15, 'v': 4, 'e': 4, 'd': 7, 'pontos': 16, 'gp': 20, 'gc': 23}; tabela, MP United: RSSSF {'jogos': 21, 'v': 7, 'e': 1, 'd': 13, 'pontos': 22}, jogos {'jogos': 13, 'v': 6, 'e': 1, 'd': 6, 'pontos': 19}; tabela, Kanoa: RSSSF {'jogos': 21, 'v': 4, 'e': 1, 'd': 16, 'pontos': 13}, jogos {'jogos': 12, 'v': 1, 'e': 2, 'd': 9, 'pontos': 5}; tabela, Matansa: RSSSF {'jogos': 21, 'v': 0, 'e': 0, 'd': 21, 'pontos': 0}, jogos {'jogos': 12, 'v': 0, 'e': 0, 'd': 12, 'pontos': 0}.

### 2014 Fall

- Formato: pontos corridos, 6 clubes, turno único e playoff (quartas de final, semifinal e final).
- Jogos: RSSSF.
- a Fall League de 2014 (Division 1; não houve Spring em 2014): a fase regular em turno único com 6 clubes, de outubro a novembro (3 jogos não foram jogados, e 5 resultados são deduzidos pela RSSSF, sem a data: "dates unknown; results inferred"), e a M-League Cup, o playoff dos 6 (quartas, semifinal e final), que deu o título: o MP United, 3º da fase regular, ganhou a final do Inter Godfather's, 1º, nos pênaltis (1-1, 4-3), no Oleai Sports Complex.
- sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Wild Bill's x MP United; Inter Godfather's x KFAS; Latte x Paire.
- ogol (campeão): igual (MP United, edição "2014/15").

### 2015 Spring

- Formato: pontos corridos, 6 clubes, turno e returno.
- Jogos: RSSSF.
- a Spring League de 2015 (Division 1), de fevereiro a maio, em turno e returno com 6 clubes; o Fall de 2015 não foi disputado (tufão Soudelor: "only youth leagues were organised").
- a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 12 par(es) (Paire x Inter Godfather's; Wild Bill's x Latte; Paire x Wild Bill's; Latte x KFAS; MP United x Inter Godfather's; Wild Bill's x MP United; Inter Godfather's x KFAS; Latte x Paire; MP United x Paire; KFAS x Wild Bill's; Wild Bill's x Inter Godfather's; Latte x MP United): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista.

### 2016 Spring

- Formato: sem jogos (só a tabela de 21/04, com 5 clubes e 6 ou 7 jogos cada).
- Jogos: nenhuma.
- a Spring League de 2016 (Division 1), com 5 clubes: a RSSSF só tem a tabela de 21/04 (6 ou 7 jogos, sem os gols, com o Tan Holdings campeão, [C]); sem os jogos, e sem o vice conhecido; o Paire/Inter Godfather's é o time conjunto do Paire com o Inter Godfather's (o Paire no pacote).
- ogol (campeão): igual (Latte Football Club, edição "2016").

### 2016 Fall

- Formato: jogos incompletos; pontos corridos, 6 clubes, turno único.
- Jogos: RSSSF.
- a Fall League de 2016 (Division A) de outubro a novembro, em turno único com 6 clubes; a RSSSF tem 14 jogos (3 sem resultado) e a classificação final só com os pontos (o MP United com 7 jogos, 6-0-1, 18 pontos; o Tan Holdings, 2º, sem os números); o Matansa e o KFAS caíram.
- sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): KFAS x Matansa (2016-11-13); Sun Palace x Latte (2016-11-13); MP United x Matansa (2016-11-20).
- a classificação final conta resultados que a página não tem: o MP United com 7 jogos e uma derrota (a página tem 6 vitórias e o MP United x Matansa sem resultado, que não pode ser a derrota: o Matansa ficou com os 4 pontos dos jogos listados), o Paire com 7 pontos (4 nos jogos listados) e o KFAS com 3 (0 nos jogos listados; o KFAS x Matansa da 6ª rodada está sem resultado).
- Diferenças: tabela, MP United: RSSSF {'jogos': 7, 'v': 6, 'e': 0, 'd': 1, 'pontos': 18}, jogos {'jogos': 6, 'v': 6, 'e': 0, 'd': 0, 'pontos': 18}; tabela, Paire: RSSSF {'pontos': 7}, jogos {'pontos': 4}; tabela, KFAS: RSSSF {'pontos': 3}, jogos {'pontos': 0}.

### 2017 Spring

- Formato: pontos corridos, 6 clubes, turno e returno.
- Jogos: RSSSF.
- a Spring League de 2017 (Division A) de abril a junho, em turno e returno com 6 clubes, no Hopwood Middle School; o Teen Ayuyu jogou como "CNMI U-16 National Team" ("in some reports, the CNMI U-18 National Team is mentioned instead"); as rodadas 2 e 3 só têm o vencedor ("bt", "lt", "drw"), sem a data; o Sun Palace não foi aos últimos jogos (W.O., "awarded 3-0"; "goal records possibly do not include goals from forfeited matches"); o MP United foi campeão no saldo (22 pontos, como o Teen Ayuyu).
- a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 2 par(es) (MP United x Sun Palace; Latte x Kanoa): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista.

### 2017 Fall

- Formato: pontos corridos, 7 clubes, turno único e playoff (quartas de final, semifinal e final).
- Jogos: RSSSF.
- a Fall League de 2017 (Division A): a fase regular de outubro a novembro, em turno único com 7 clubes (o Tan Holdings x Sun Palace da 1ª rodada não foi jogado, "due to irrelevance"), e o playoff dos 6 primeiros (quartas, semifinal e final), no Hopwood Middle School; o Paire/Hawaiian Rock voltou a se chamar Paire; o Teen Ayuyu é a seleção sub-16 e sub-18.
- sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Latte x Sun Palace (2017-10-08).
- ogol (campeão): igual (Latte Football Club, edição "2017").

### 2018 Spring

- Formato: pontos corridos, 7 clubes, turno e returno e playoff (quartas de final, semifinal, disputa do 3º lugar e final).
- Jogos: RSSSF.
- a Spring League de 2018 (Division A): a fase regular de fevereiro a maio, com 7 clubes (10 rodadas, um de folga por rodada; 8 ou 9 jogos cada), e o playoff dos 6 primeiros (quartas, semifinal, 3º lugar e final), no Hopwood Middle School; o Winners & Pacific Eco. perdeu 3 jogos por W.O. ("awarded 3-0"); o Teen Ayuyu era a seleção sub-16.
- a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 6 par(es) (Latte x Teen Ayuyu; MP United x Kanoa; MP United x Paire; Latte x Okadaya; MP United x Okadaya; Paire x Winners & Pacific Eco.): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista.
- ogol (campeão): igual (MP United, edição "2018").

### 2018 Fall

- Formato: pontos corridos, 7 clubes (abandonada: a tabela do abandono).
- Jogos: RSSSF.
- abandonada, sem campeão: a liga parou depois de 2 rodadas pelos estragos do tufão Yutu (24 e 25/10/2018); a tabela é a do abandono; o The Old B Bank é um time novo, "formed mostly out of former Okadaya players" (clube à parte do Okadaya).

### 2019 Spring

- Formato: pontos corridos, 7 clubes, turno único e playoff (quartas de final, semifinal, disputa do 3º lugar e final).
- Jogos: RSSSF.
- a Spring League de 2019 (Division A): a fase regular de março a abril, em turno único com 7 clubes, a rodada de playoff (do 2º ao 7º: os 3 vencedores e o Teen Ayuyu, 1º, na "Final Four") e a Final Four (semifinal, 3º lugar e final); o Teen Ayuyu era a seleção sub-18.
- o ogol (edição "2019", só com o campeão) dá o "NMI Women National Team" (a seleção feminina, que jogou a divisão B): erro do ogol.
- Wikipédia: 7 linhas iguais às da RSSSF.
- Diferenças: o ogol (edição "2019", só com o campeão) dá NMI Women National Team.

### 2019 Fall

- Formato: pontos corridos, 5 clubes, turno e returno.
- Jogos: RSSSF.
- a Fall League de 2019 (Division A) de setembro a dezembro, em turno e returno com 5 clubes (8 jogos cada), sem playoff; o All Blue, a seleção sub-19, foi campeão; 2 jogos só com o vencedor ("lt").
- o ogol (edição "2019", só com o campeão) dá o "NMI Women National Team": erro do ogol.
- Wikipédia: 5 linhas iguais às da RSSSF.
- Diferenças: o ogol (edição "2019", só com o campeão) dá NMI Women National Team.

### 2020 Spring

- Formato: pontos corridos, 6 clubes, turno único (abandonada: a tabela do abandono).
- Jogos: RSSSF.
- abandonada, sem campeão: a liga parou em 16/03/2020, depois de 3 rodadas, pela pandemia de covid-19 ("suspended as of Mar 16 and later abandoned"); a tabela é a do abandono; o Fall de 2020 não foi disputado.
- artilheiro fora (D-75, uma fonte só): a lista da Wikipédia ("Marianas Soccer League 1") dá 8 gols ao "Andrw Omelau", sem o clube.

### 2021 Spring

- Formato: pontos corridos, 8 clubes, turno e returno.
- Jogos: RSSSF.
- a 1ª Marianas Soccer League, de fevereiro a junho de 2021, em turno e returno com 8 clubes; vale a "skunk rule" (a vitória conta por no máximo 5 gols: o placar de campo está na observação do jogo); o Teen Ayuyu jogou como "U-18 National Team A", e o "U-18 National Team B" é outro time.
- ogol (campeão): igual (Latte Football Club, edição "2020/21").

### 2021 Fall

- Formato: pontos corridos, 6 clubes, turno único e playoff (quartas de final, semifinal e final).
- Jogos: RSSSF e NMIFA (notas do Saipan Tribune e do Marianas Variety).
- a fase regular ("MSL Cup") de outubro a novembro de 2021, em turno único com 6 clubes, e o playoff (1ª rodada, semifinal e final); a RSSSF só tem os 2 primeiros da fase regular (Tan Holdings, 5 jogos, 5-0-0, 15 pontos; U-18 National Team A, 4-0-1, 12 pontos) e o playoff: os 15 jogos da fase regular e a campanha dos outros 4 (Kanoa 3-0-2, Paire 2-0-3, Eleven Tiger 1-0-4, The Old B Bank 0-0-5) são das notas do Saipan Tribune e do Marianas Variety republicadas no site da NMIFA (nmifa.com, de 21/10 a 30/11/2021; cache em data/coleta/nmi-1/nmifa/posts.json), e fecham com a tabela da RSSSF; 5 deles só com o vencedor (as notas dão a campanha, não o placar); o campeão é o "CNMI U-18" da RSSSF (o Teen Ayuyu, "NMI U18" nos jogos, que ganhou a final do Tan Holdings nos pênaltis, 2-2 e 4-3; decisão do Guilherme de 23/12/2026); a lista de campeões da Wikipédia ("Marianas Soccer League 1") dá o título ao All Blue; o Eleven Tiger é o Matansa.

### 2022 Spring

- Formato: jogos incompletos; fase regular, 5 clubes (tabela de 3/06) e playoff com 8 clubes (5 da divisão A e 3 da divisão B; só a final).
- Jogos: RSSSF.
- a fase regular de abril a maio de 2022, com 5 clubes (a RSSSF tem 8 jogos e a tabela de 3/06, sem os gols), e o playoff dos 5 da divisão A com os 3 primeiros da divisão B (Hana, Matansa B e The Old B Bank), do qual a RSSSF só tem a final (Tan Holdings 2-4 Eleven Tiger, 15/06): o Eleven Tiger (o Matansa) campeão; a classificação é a tabela de 3/06, com o campeão e o vice em cima.
- a tabela de 3/06 conta 14 jogos da fase regular; a página tem 8.
- Diferenças: tabela, Latte: RSSSF {'jogos': 6, 'v': 6, 'e': 0, 'd': 0, 'pontos': 18}, jogos {'jogos': 4, 'v': 4, 'e': 0, 'd': 0, 'pontos': 12}; tabela, Paire: RSSSF {'jogos': 5, 'v': 3, 'e': 0, 'd': 2, 'pontos': 9}, jogos {'jogos': 3, 'v': 1, 'e': 0, 'd': 2, 'pontos': 3}; tabela, Matansa: RSSSF {'jogos': 5, 'v': 2, 'e': 1, 'd': 2, 'pontos': 7}, jogos {'jogos': 3, 'v': 2, 'e': 0, 'd': 1, 'pontos': 6}; tabela, Northern Mariana Islands U-17: RSSSF {'jogos': 6, 'v': 2, 'e': 1, 'd': 3, 'pontos': 7}, jogos {'jogos': 3, 'v': 1, 'e': 0, 'd': 2, 'pontos': 3}; tabela, Kanoa: RSSSF {'jogos': 6, 'v': 0, 'e': 0, 'd': 6, 'pontos': 0}, jogos {'jogos': 3, 'v': 0, 'e': 0, 'd': 3, 'pontos': 0}.

### 2022 Fall

- Formato: pontos corridos, 5 clubes, turno único e jogos finais.
- Jogos: RSSSF.
- a fase regular de outubro a novembro de 2022, em turno único com 5 clubes (um de folga por rodada), e 3 jogos finais ("Final Matches", 25 e 27/11, sem o formato na RSSSF); o Tan Holdings foi campeão invicto.

### 2023 Spring

- Formato: jogos incompletos; pontos corridos, 6 clubes, turno e returno e playoff (semifinal, disputa do 3º lugar e final).
- Jogos: RSSSF.
- a MSL 1 de março a junho de 2023: a fase regular, em turno e returno com 6 clubes, só tem a tabela de 5/04 (depois da 4ª rodada) e parte dos jogos (as rodadas 6, 9 e 10 e 2 jogos da 3ª sem resultado); o playoff tem as semifinais só com o vencedor ("bt"), o 3º lugar e a final (no NMI Soccer Training Center); a classificação são os 4 do playoff, sem os números (o 5º lugar, Paire x Hana, não tem resultado); o Kanoa 9-0 Eleven Tiger valeu 5-0 e o Hana 0-11 Tan Holdings valeu 0-5 ("counted as", "skunk rule").
- sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Hana (Saipan) x Kanoa (2023-04-06); Latte x Kanoa (2023-04-23); MP United x Matansa (2023-04-23); Hana (Saipan) x Paire (2023-04-23); Hana (Saipan) x Matansa (2023-05-21); Kanoa x Paire (2023-05-21); Latte x MP United (2023-06-01); Paire x Latte (2023-05-28); Matansa x Kanoa (2023-05-28); MP United x Hana (Saipan) (2023-05-28); Paire x Hana (Saipan) (2023-06-04).
- ogol (campeão): igual (Eleven Tiger Football Club, edição "2023").

### 2023 Fall

- Formato: jogos incompletos; pontos corridos, 6 clubes, turno e returno.
- Jogos: RSSSF.
- a MSL 1 de outubro a novembro de 2023, com 6 clubes: a RSSSF tem 11 jogos, a tabela de 6/11 ("Reported Table", 8 jogos cada; "two more losses than wins; total goal difference -8") e o 1º da tabela final (Eleven Tiger, 10 jogos, 8-2-0, 26 pontos); o Tan Holdings virou Latte FC; o 2º é o Kanoa ("Runners-up: 2023 Fall", artigo do Kanoa FC na Wikipédia), sem os números; o Eleven Tiger representou as Marianas no Marianas Club Championship de 16/12/2023 (fora do pacote).
- sem resultado na RSSSF, fora dos jogos ("-" ou "n/p": não jogado ou sem o resultado): Paire x MP United (2023-11-07); Kanoa x Latte (2023-11-07); Paire x MP United (2023-11-09).
- a tabela final conta 10 jogos do Eleven Tiger (o Matansa); a página tem 4 dele.
- ogol (campeão): igual (Eleven Tiger Football Club, edição "2023").
- Diferenças: tabela, Matansa: RSSSF {'jogos': 10, 'v': 8, 'e': 2, 'd': 0, 'pontos': 26}, jogos {'jogos': 4, 'v': 3, 'e': 1, 'd': 0, 'pontos': 10}.

### 2024 Spring

- Formato: jogos incompletos; pontos corridos, 5 clubes, turno e returno e playoff (semifinal, disputa do 3º lugar e final).
- Jogos: RSSSF.
- a fase regular de março a maio de 2024, em turno e returno com 5 clubes (a tabela final da RSSSF sem os gols; a da Wikipédia tem os gols), e o playoff dos 4 primeiros (semifinal, 3º lugar e final, no NMI Soccer Training Center); o Eleven Tiger voltou a se chamar Matansa.
- a tabela final da RSSSF (sem os gols) conta os 20 jogos da fase regular; a página tem 15; a tabela da Wikipédia tem os mesmos números e os gols (Kanoa 29-9, MP United 21-12, Matansa 21-12, Paire 16-28, Development Team 6-32).
- artilheiro fora (D-75, as fontes não se conferem): Markus Toves (Kanoa), 13 gols na lista da Wikipédia ("Marianas Soccer League 1") e 14 na NMIFA ("Kanoa FC bags MSL 1 and 2 titles", 29/05/2024: "The Golden Boot Award winner for MSL 1 was Markus Toves who scored 14 goals"), a fonte que a Wikipédia cita.
- Wikipédia: 5 linhas iguais às da RSSSF.
- Diferenças: tabela, Kanoa: RSSSF {'jogos': 8, 'v': 6, 'e': 2, 'd': 0, 'pontos': 20}, jogos {'jogos': 7, 'v': 6, 'e': 1, 'd': 0, 'pontos': 19}; tabela, MP United: RSSSF {'jogos': 8, 'v': 4, 'e': 3, 'd': 1, 'pontos': 15}, jogos {'jogos': 6, 'v': 4, 'e': 1, 'd': 1, 'pontos': 13}; tabela, Matansa: RSSSF {'jogos': 8, 'v': 3, 'e': 3, 'd': 2, 'pontos': 12}, jogos {'jogos': 5, 'v': 1, 'e': 2, 'd': 2, 'pontos': 5}; tabela, Paire: RSSSF {'jogos': 8, 'v': 2, 'e': 0, 'd': 6, 'pontos': 6}, jogos {'jogos': 6, 'v': 2, 'e': 0, 'd': 4, 'pontos': 6}; tabela, Marianas Development Team: RSSSF {'jogos': 8, 'v': 1, 'e': 0, 'd': 7, 'pontos': 3}, jogos {'jogos': 6, 'v': 0, 'e': 0, 'd': 6, 'pontos': 0}.

### 2024 Fall

- Formato: pontos corridos, 4 clubes, turno e returno e playoff (semifinal, disputa do 3º lugar e final).
- Jogos: RSSSF.
- a fase regular de setembro a novembro de 2024, em turno e returno com 4 clubes, e o playoff dos 4 (semifinal, 3º lugar e final).
- correção na página da RSSSF: a data do Men's Development Team 0-5 Kanoa abre com chave ("{Oct 16]"); sem a correção, o jogo ficaria com a data de cima (13/10).
- Wikipédia: 4 linhas iguais às da RSSSF.
- Artilheiro: Tanapon Unsa (Matansa), 11.

### 2025 Spring

- Formato: pontos corridos, 5 clubes, turno e returno e playoff (rodada preliminar, semifinal, disputa do 3º lugar e final).
- Jogos: RSSSF.
- a fase regular de fevereiro a abril de 2025, em turno e returno com 5 clubes, e o playoff (rodada preliminar do 4º com o 5º, semifinal, 3º lugar e final); os muitos 5-0 vêm da "skunk rule" (a Wikipédia dá os placares de campo: Kanoa 42-3 na tabela, 8-0 na semifinal com o Development Team).
- a tabela da RSSSF fecha com os jogos dela; a da Wikipédia (e a matriz) tem os placares de campo, sem a "skunk rule" (Kanoa 42-3, MP United 34-21, Development Team 2 3-55; MP United 14-0 Development Team 2, Matansa 7-0 MP United, Development Team 2 2-10 MP United, Development Team 2 0-13 Kanoa), e o MP United x Development Team de 30/03 com 2-1 (a RSSSF dá 2-0; o Development Team fica com 6 gols pró na Wikipédia e 5 na RSSSF): fica a RSSSF.
- Wikipédia: 1 linhas iguais às da RSSSF.
- matriz da Wikipédia: 15 placares iguais aos da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Kanoa: {'jogos': 8, 'v': 8, 'e': 0, 'd': 0, 'gp': 34, 'gc': 3} x {'jogos': 8, 'v': 8, 'e': 0, 'd': 0, 'gp': 42, 'gc': 3}; tabela RSSSF x Wikipédia, MP United: {'jogos': 8, 'v': 4, 'e': 0, 'd': 4, 'gp': 22, 'gc': 20} x {'jogos': 8, 'v': 4, 'e': 0, 'd': 4, 'gp': 34, 'gc': 21}; tabela RSSSF x Wikipédia, Marianas Development Team: {'jogos': 8, 'v': 1, 'e': 1, 'd': 6, 'gp': 5, 'gc': 28} x {'jogos': 8, 'v': 1, 'e': 1, 'd': 6, 'gp': 6, 'gc': 28}; tabela RSSSF x Wikipédia, Marianas Development Team 2: {'jogos': 8, 'v': 0, 'e': 1, 'd': 7, 'gp': 3, 'gc': 35} x {'jogos': 8, 'v': 0, 'e': 1, 'd': 7, 'gp': 3, 'gc': 55}; 2025-03-05 MP United 5-0 Marianas Development Team 2 (matriz da Wikipédia: 14-0); 2025-03-23 Matansa 5-0 MP United (matriz da Wikipédia: 7-0); 2025-03-30 MP United 2-0 Marianas Development Team (matriz da Wikipédia: 2-1); 2025-04-09 Marianas Development Team 2 2-7 MP United (matriz da Wikipédia: 2-10); 2025-04-30 Marianas Development Team 2 0-5 Kanoa (matriz da Wikipédia: 0-13).
- Artilheiro: Paul Lizama (Kanoa), 12.

### 2025 Fall

- Formato: pontos corridos, 4 clubes, três turnos.
- Jogos: RSSSF.
- a Fall League de 2025, de setembro a novembro, em três turnos com 4 clubes (9 jogos cada), sem playoff; os 5-0, 6-1 e 7-2 vêm da "skunk rule".
- a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 6 par(es) (MP United x Marianas Development Team; Kanoa x Marianas Development Team 2; Marianas Development Team 2 x Marianas Development Team; Marianas Development Team x Kanoa; Marianas Development Team 2 x MP United; MP United x Kanoa): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista.

### 2026

- Formato: pontos corridos, 5 clubes, três turnos.
- Jogos: RSSSF.
- um torneio só em 2026, em três turnos com 5 clubes (12 jogos cada, um de folga por rodada): parado em abril, depois da 5ª rodada, pelos estragos do tufão Sinlaku, e terminado de setembro a dezembro; os 5-0 e 6-1 vêm da "skunk rule"; o Latte (o antigo Tan Holdings) voltou da MSL 2 ([N]).
- a lista da RSSSF põe o mesmo clube na frente em mais de um jogo de 10 par(es) (Kanoa x MP United; Latte x Marianas Development Team; Marianas Development Team x Matansa; MP United x Latte; Latte x Kanoa; Matansa x MP United; MP United x Marianas Development Team; Kanoa x Matansa; Matansa x Latte; Marianas Development Team x Kanoa): a liga joga num campo só por vez (o Oleai Sports Complex, o Hopwood Middle School, o NMI Soccer Training Center), e o mandante é só o da lista.
