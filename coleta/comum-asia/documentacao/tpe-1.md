# Campeonato Taiwanês (`tpe-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/tpe-1/pacote/`, do código `coleta/tpe-1/` e do relatório `docs/coleta/tpe-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 41, de 1983 a 2025/26; 21 sem jogos.
- **Jogos:** 1229 (1229 com placar); **gols:** 4514; **gols com autor:** 1511 (33%); **cartões:** 1344.
- **Clubes:** 37; **artilheiros:** 5 edições com artilheiro (5 linhas, com empates).
- **Classificação final:** 41 edições; **tabelas publicadas guardadas para conferência:** 217 linhas.
- **No banco:** sim; **último commit do pacote:** c0e60da8.
- **Observação da competição:** 1ª divisão de Taipé Chinesa (Taiwan) desde 1983: National Football League (1983-2005), Fubon Enterprise Football League (2006-2008), Intercity Football League / City A-League / National Urban League (2009-2015/16) e Taiwan Football Premier League (2017 em diante); de 1983 a 2004 só os quatro primeiros, a lista dos participantes ou a tabela final

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 41. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1983 a 2025/26, as 41 edições da lista de campeões da RSSSF, `taiwanchamp.html`, "Number of Wins (41)", a mesma do artigo da Enterprise Football League e do da TFPL na Wikipédia): National Football League (1983 a 2005), Fubon Enterprise Football League (2006 a 2008), Intercity Football League (2009), City A-League (2010 a 2013), National Urban League (2014 e 2015/16) e Taiwan Football Premier League (2017 em diante). Campeão, vice, 3º e 4º: a lista da RSSSF. Títulos: Taipower 20, Tatung 6, Tainan City 6, Flying Camel 5, Taipei City Bank 3, National Taiwan University of Sport 1.

**Fontes:** RSSSF (`data/coleta/tpe-1/rsssf/`, pasta `tablest/`: as 28 páginas que a lista de campeões liga; o trecho da liga de cada página em `ler_rsssf.TRECHO`); ogol (competição "liga-taipe", id 745, jogos de 2009, de 2011 a 2014 e de 2017 em diante; a edição pelas datas dos jogos, porque o rótulo do seletor erra nas antigas; `data/coleta/tpe-1/ogol/` e `data/cache/ogol-tpe-1/`); Wikipédia em inglês (artigos das temporadas: tabelas, matrizes de resultados e, de 2005 a 2007, as caixas de jogo com os autores dos gols, os cartões e o estádio; os artigos dos clubes, em `data/coleta/tpe-1/wikipedia/clubes/`).

**Clubes:** 37, todos de Taipé Chinesa. Nome sem o patrocinador (Tatung, Taipower, Tainan City, Hang Yuan, AC Taipei, Taichung Rock), nenhum repetido em outro país. Identidade pela regra D-29 a (motivos no `coleta/tpe-1/clubes_tpe.py`): Tatung = Ta Tung = Taiwan Shihu / Leopard Cat (2022 a 2024/25); Taipower = Taiwan Power Company; Flying Camel = Fei To; National Sports Training Center = Lu Kuang (Army) = Fubon Financial (2006) = Chateau Kenting (2007) = NSTC; National Taiwan University of Sport = Taiwan PEC (o college provincial de educação física de Taichung) = Molten Tso I = Chia Cheng Hsin = Kaohsiung Yaoti (o campeão de 2009) = Hasus TSU = TSU = Taichung City (2013) = Taiwan University; Tainan City = Taipei PEC = Hun Sing = Tainan County (2009) = Taipei PEC asics / Hung H = Taiwan Steel (a cidade de cada época na observação: Taipei, o condado de Tainan em 2008 e 2009, Tainan de 2012 em diante); Ming Chuan University = Bros (2008) = Taipei County Hanchuang (2009); Hang Yuan = Air Source Development / Utilities = Fujen University; Taipei Red Lions = FC Taicheng; Taipei Elite = Taipei Flight Skywalkers = Taipei Tianlong (outro clube: assumiu a licença dos Red Lions em 2021); separados: Jing-feng (1989 a 1993), Taipei County (2010), Taichung City (2015/16), China Steel e Fubon Financial (a seleção sub-23). Decisões do Guilherme de 24/12/2026 (Tainan City, Jing-feng, Hanchuang).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2008, 2018, 2020); o jogo abandonado fica de fora e o jogo de novo entra (2025/26), ou entra o resultado do jogo terminado em outro dia (2020). Jogos: a RSSSF (as rodadas, com a data e, em 2006 a 2008, o estádio). O mando é a ordem da lista da RSSSF: nas temporadas antigas os jogos eram em sede fixa por rodada e a lista põe às vezes o mesmo clube na frente nos dois jogos do par (2005: três jogos com o mando da caixa da Wikipédia). Correções com prova em `coleta/tpe-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, a regra de cada uma (`parte2.py`). Pontos por vitória tirados da tabela (2 em 1985 e 1994, 3 de 1997 em diante). Rebaixado: o marcado na tabela ou na lista de participantes, conferido contra a temporada seguinte; quem perdeu a repescagem entra por prova (`explicacoes.REBAIXAMENTO`: 2017 Ming Chuan, 2018 Royal Blues, 2021 Taipei Elite; 1993 Maritime College e 1994 Ming Chuan com a nota da divergência com a Wikipédia). Autores dos gols: os das caixas de jogo da Wikipédia de 2005 a 2007, nos jogos em que os gols dos dois lados estão todos lá (os nomes que o artigo dá só em caracteres chineses, em 2005, romanizados em Wade-Giles, com os caracteres na observação do jogo: `explicacoes.ROMANIZA`), e, de 2020 em diante, os das súmulas do transfermarkt, com os cartões (`fontes.sumulas_tm`; casadas pelo par e pelo placar; as súmulas de 2017 a 2019 vêm sem os lances); artilheiro só quando ao menos 95% dos gols têm autor e uma segunda fonte confere (D-75; `explicacoes.ARTILHEIRO_CONFERE`: de 2020 a 2024 a tabela "Golden Boot" do artigo da liga na Wikipédia, menos 2022, em que ela dá 20 e a soma, 19). De 2017 em diante, o calendário do transfermarkt confere os placares e o mando (`fontes.transfermarkt`).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 20.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (21): 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000/01, 2001/02, 2002/03, 2004.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 9 | 187 | 100% | 0% | 100% | 29% | 20% | 0% | 22% | 0.4 |
| 2010s | 9 | 587 | 100% | 14% | 94% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 455 | 100% | 92% | 100% | 0% | 0% | 0% | 100% | 2.8 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1983: 7 clubes
- 1984:  clubes
- 1985 a 1991: 8 clubes
- 1992 a 1993: 7 clubes
- 1994 a 1997: 8 clubes
- 1998 a 1999:  clubes
- 2000/01: 7 clubes
- 2001/02 a 2004:  clubes
- 2005: 8 clubes
- 2006 a 2007: 4 clubes
- 2008: 8 clubes
- 2009: 6 clubes
- 2010: 9 clubes
- 2011 a 2012: 7 clubes
- 2013 a 2021: 8 clubes
- 2022: 7 clubes
- 2023 a 2025/26: 8 clubes

**Pontos por vitória:**

- 1983 a 1984: 
- 1985: 2
- 1986 a 1993: 
- 1994: 2
- 1995 a 1996: 
- 1997: 3
- 1998 a 1999: 
- 2000/01: 3
- 2001/02 a 2004: 
- 2005 a 2025/26: 3

**Nome oficial:**

- 1983 a 2005: National Football League <ano>
- 2006 a 2008: Fubon Enterprise Football League <ano>
- 2009: Intercity Football League <ano>
- 2010 a 2013: City A-League <ano>
- 2014 a 2015/16: National Urban League <ano>
- 2017 a 2025/26: Taiwan Football Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1983: pontos corridos, 7 clubes (só os quatro primeiros e a lista dos outros, sem números)
- 1984: pontos corridos (só os quatro primeiros, sem a tabela)
- 1985: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1986 a 1991: pontos corridos, 8 clubes (só os quatro primeiros e a lista dos outros, sem números)
- 1992 a 1993: pontos corridos, 7 clubes (só os quatro primeiros e a lista dos outros, sem números)
- 1994: pontos corridos, 8 clubes (só a tabela, que fica em tabelas_publicadas; o 1º foi desclassificado)
- 1995 a 1996: pontos corridos, 8 clubes (só os quatro primeiros e a lista dos outros, sem números)
- 1997: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1998 a 1999: pontos corridos (só os quatro primeiros, sem a tabela)
- 2000/01: pontos corridos, 7 clubes (sem jogos: só a tabela final)
- 2001/02 a 2004: pontos corridos (só os quatro primeiros, sem a tabela)
- 2005: pontos corridos, 8 clubes
- 2006 a 2007: pontos corridos, 4 clubes
- 2008: pontos corridos, 8 clubes
- 2009: pontos corridos, 6 clubes
- 2010: primeira fase em turno único (9 clubes) e fase final dos 6 primeiros em turno único, com os números da primeira
- 2011 a 2012: pontos corridos, 7 clubes
- 2013: pontos corridos, 8 clubes
- 2014: primeira e segunda fases em turno único (8 clubes); o vencedor das duas é o campeão (sem a final); a classificação pela tabela somada
- 2015/16: torneio de outono (2015) e de primavera (2016) em turno único (8 clubes); a classificação pela tabela somada
- 2017: fase regular em quatro turnos (8 clubes, 28 rodadas), final e disputa do 3º lugar em ida e volta
- 2018 a 2021: pontos corridos, 8 clubes
- 2022: pontos corridos, 7 clubes
- 2023 a 2025/26: pontos corridos, 8 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 2010: Primeira fase (liga); Fase final (liga)
- 2014: Primeira fase (liga); Segunda fase (liga)
- 2015/16: Torneio de outono (2015) (liga); Torneio de primavera (2016) (liga)
- 2017: Fase regular (liga); Disputa do 3º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 41 edições

**Observações das edições:**

- 1983: a RSSSF tem os quatro primeiros ("Top Final Table") e os outros três participantes, sem a ordem nem os números (fonte: South China Morning Post); nenhum rebaixado
- 1984: só os quatro primeiros, pela lista de campeões da RSSSF (nenhuma fonte tem a tabela)
- 1994: a tabela da RSSSF (fonte: Sergei Makarov) tem o Ta Tung em 1º (12 jogos, 19 pontos), mas "it would seem Ta Tung were later disqualified as the top-4 of the season eventually was: 1. Tai Power, 2. Taipei City Bank, 3. Flying Camel, 4. Lu Kuang"; a lista de campeões dá o Taipower campeão (decisão do Guilherme de 23/12/2026: vale a lista). A tabela fica em tabelas_publicadas; a classificação tem os quatro da lista e depois os outros na ordem da tabela, sem os números (o Ta Tung por último, como desclassificado). O Ming Chuan e o Thunder Bird jogaram só 7 jogos ("Relegated")
- 1997: a RSSSF avisa "2 goals more conceded than scored" (154 gols pró e 156 contra na tabela): fica como está
- 2000/01: a RSSSF avisa "total goal difference +2" (191 gols pró e 189 contra na tabela): fica como está
- 2005: depois da temporada a liga foi reorganizada (RSSSF: "reduced to 4 clubs (Tatung and Taipower, and two new clubs, China Steel and Fubon Financial"); 3 jogo(s) com o mando da caixa de jogo da Wikipédia (a RSSSF põe o mesmo clube na frente nos dois jogos do par); caixas de jogo da Wikipédia: 56 jogos casados; autores dos gols completos em 16; os nomes dos jogadores como o artigo os escreve (muitos em caracteres chineses); em 11 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade)
- 2006: Fubon Enterprise Football League, com 4 clubes em três turnos; Tatung e Taipower empataram em 18 pontos: título do Tatung no confronto direto (RSSSF: "[3 2 0 1 6-2 6]" e "[3 1 0 2 2-6 3]"); o China Steel era a seleção sub-23 (olímpica) de Taipé Chinesa e o Fubon Financial, o time do National Sports Training Center (o antigo Lukuang), pelos artigos da Wikipédia; a tabela da Wikipédia dá 11 gols contra ao Taipower (a RSSSF, 10); as caixas de jogo da própria Wikipédia somam 10, como os jogos da RSSSF; caixas de jogo da Wikipédia: 18 jogos casados; autores dos gols completos em 11; os nomes dos jogadores como o artigo os escreve (muitos em caracteres chineses)
- 2007: 4 clubes em dois turnos (o 1º em Fongshan em janeiro, o 2º em Taipei em abril, com a pausa para a seleção olímpica); o Chateau Kenting era o time do National Sports Training Center e o Fubon Financial, a seleção sub-23 (Wikipédia); sem artilheiro (D-75, duas fontes que se conferem): a soma dos gols com autor (41 de 41, das caixas de jogo da Wikipédia) dá Chiang Shih-lu (Taipower) com 4, como o "top_scorer" do mesmo artigo, mas é uma fonte só (a RSSSF não tem autores, o transfermarkt e o ogol não têm a temporada; procurado em 30/12/2026); 4 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF); caixas de jogo da Wikipédia: 12 jogos casados; autores dos gols completos em 12; os nomes dos jogadores como o artigo os escreve (muitos em caracteres chineses); em 2 dos 6 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade)
- 2008: o Fubon Financial era a seleção sub-23 de Taipé Chinesa (RSSSF: "[Taiwan U-23]"); Taipower e Tatung empataram em 35 pontos: título do Taipower pelo saldo (28 x 23); a tabela da Wikipédia dá 31 gols pró ao Molten Tso I (a RSSSF, 32) e 15 jogos ao NSTC (são 14); a matriz de resultados da Wikipédia (53 dos 56 jogos) bate com a RSSSF; 26 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF); em 28 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade)
- 2009: Intercity Football League, 1ª divisão pela primeira vez (Division A, 6 clubes em três turnos); o classificatório de janeiro, a repescagem e a Division B ficam fora; Kaohsiung Yaoti e Kaohsiung County Taipower empataram em 34 pontos: título do Yaoti (venceu dois dos três jogos entre eles); o ogol tem 9 placares diferentes da RSSSF (e datas de outras rodadas); fica a RSSSF, que fecha a tabela final dela e a da Wikipédia; 4 jogo(s) com o mando trocado no ogol (fica o da RSSSF); 1 data(s) do ogol a mais de um dia da da RSSSF (fica a da RSSSF); em 8 dos 15 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade); 9 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia); ogol: o ogol põe o nome atual do código 89126 (Tainan City) no Tainan County de 2009, que a RSSSF diz ser o Hun Sing (o time do Taipei Physical Education College) com o nome do condado ("Hun Sing were renamed Tainan County") e que em 2010 virou o Taipei PEC asics; os 15 jogos casam com os do Tainan County da RSSSF; é o mesmo clube do Tainan City de hoje (decisão do Guilherme de 24/12/2026)
- 2010: City A-League: primeira fase com 9 clubes (a "Intermediate Round" 1 e 2, de 1º e 8/5, no lugar da 4ª rodada) e a fase final dos 6 primeiros, com os números da primeira; o Ming Chuan, o I-Shou University e o NSTC voltaram à liga (RSSSF); classificação: a fase final (1º ao 6º, com os jogos das duas fases) e depois a primeira fase
- 2011: Taipower e Tatung empataram em 30 pontos: título do Taipower pelo saldo (36 x 29); rodadas fora de ordem na RSSSF; a tabela da Wikipédia dá 27 gols pró ao NSTC e 72 contra ao Hualien County (a RSSSF, 28 e 73): o Hualien 1-10 NSTC de 27/08 da RSSSF, que o ogol confirma (os 42 jogos do ogol batem com a RSSSF); em 8 dos 21 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade)
- 2012: Taipower e Tatung empataram em 27 pontos: título do Taipower no confronto direto (RSSSF: "[2 1 0 1 2-1 3]" e "[2 1 0 1 1-2 3]"; os dois ganharam um jogo, e o Taipower fez 2-1 no saldo); 1 data(s) do ogol a mais de um dia da da RSSSF (fica a da RSSSF); em 21 dos 21 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade); 1 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia)
- 2013: o ogol de 2013 dá o mesmo nome e o mesmo código (Taichung City, 92662) ao Taichung City e ao Taipei City Dragons: os 14 jogos dos Dragons ficam sem a conferência do ogol (os outros 42 batem com a RSSSF); o ogol não tem 14 dos 56 jogos; 1 data(s) do ogol a mais de um dia da da RSSSF (fica a da RSSSF); em 28 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade)
- 2014: National Urban League: o classificatório de maio (Air Source Utilities, Chiayi County, Royal Blues) fica fora; o Taipower ganhou as duas fases e foi campeão sem a final ("As Taipower won both stages, they automatically are champions"); 8 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF); classificação: a tabela somada da RSSSF (as duas fases)
- 2015/16: National Urban League, de setembro de 2015 a abril de 2016: o classificatório (maio e agosto de 2015) fica fora; o Air Source Utilities (o Hang Yuan) e o Taichung City terminaram nos dois últimos lugares e foram ao classificatório de 2016; 19 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF); classificação: a tabela somada da RSSSF (as duas fases)
- 2017: a 1ª Taiwan Football Premier League, a "2016/17" da RSSSF (os jogos de janeiro a novembro de 2017; decisão do Guilherme de 23/12/2026: fica "2017", como a Wikipédia e a liga); o classificatório de julho e agosto de 2016 e a "Qualification Playoff" de janeiro de 2018 ficam fora; o Taichung City não se inscreveu; a final: Tatung campeão pelo gol fora (1-1 em Kaohsiung, 0-0 em Taipei); o Fujen University (o Hang Yuan) em 3º; a tabela da fase regular da Wikipédia dá 43 gols pró à Taiwan Sports University (a RSSSF, 46): os jogos da RSSSF somam 46 e os 114 do ogol batem com eles; em 25 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade); o ogol não tem 2 dos 116 jogos; o calendário do transfermarkt confere 109 jogo(s) com o mesmo placar, todos com o mesmo mando; 3 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela; classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a fase regular; os números são os da fase regular (sem o mata-mata)
- 2018: o NSTC não se apresentou na 14ª rodada (Royal Blues 5-0, "NSTC dns") e deixou a liga depois da temporada; o ogol não tem 1 dos 83 jogos; o calendário do transfermarkt confere 82 jogo(s) com o mesmo placar, todos com o mesmo mando; em 5 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade); 3 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia); correção na página da RSSSF: o colchete da data da 21ª rodada fecha com chave ("[Sep 30}")
- 2019: 10 data(s) do ogol a mais de um dia da da RSSSF (fica a da RSSSF); o calendário do transfermarkt confere 83 jogo(s) com o mesmo placar, todos com o mesmo mando; em 7 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade); 1 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia); ogol: o ogol de 2019 chama de "Taichung City" (o código 92662, o do Taichung City de 2013 e 2014) o 8º clube, que a RSSSF chama de Taipei Red Lion (FC Taicheng renomeado): os 21 jogos casam com os do Taipei Red Lion (1-0 Ming Chuan em 14/04, 1-2 Taipower em 28/04...)
- 2020: o Taiwan Steel x Ming Chuan da 8ª rodada foi abandonado com 1-1 no fim do 1º tempo (14/06) e terminou em 29/07 com 3-2 (RSSSF); o ogol dá 4-2; fica a RSSSF, que fecha a tabela; 11 jogo(s) com o mando trocado no ogol (fica o da RSSSF); 6 data(s) do ogol a mais de um dia da da RSSSF (fica a da RSSSF); o calendário do transfermarkt confere 83 jogo(s) com o mesmo placar, 4 com o mando trocado (fica o da RSSSF); 11 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF); em 7 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade); 3 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia); correção na página da RSSSF: a nota do jogo dado (Tatung 3-0 Hang Yuen, 5ª rodada) continua na coluna da direita das duas linhas de baixo ("2-2; Hang Yuen used too many foreign", "players]"): junta a nota na linha do jogo (o placar de campo, 2-2, fica no jogo); correção na página da RSSSF: a nota do jogo abandonado (Taiwan Steel x Ming Chuan, 8ª rodada, 14/06) continua na coluna da direita da linha de baixo ("due to rain; ..."): junta a nota na linha do jogo; o jogo terminou em 29/07 (3-2); autores dos gols e cartões das súmulas do transfermarkt em 83 de 83 jogos (267 gols, 216 cartões)
- 2021: 4 jogo(s) com o mando trocado no ogol (fica o da RSSSF); o ogol não tem 1 dos 56 jogos; o calendário do transfermarkt confere 56 jogo(s) com o mesmo placar, todos com o mesmo mando; em 8 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade); 1 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia); autores dos gols e cartões das súmulas do transfermarkt em 56 de 56 jogos (152 gols, 142 cartões)
- 2022: o CPC desistiu antes do começo (RSSSF: "withdrew"): 7 clubes, cada um com 3 rodadas de folga; o calendário do transfermarkt confere 63 jogo(s) com o mesmo placar, todos com o mesmo mando; 1 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF); em 3 dos 21 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade); 2 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia); autores dos gols e cartões das súmulas do transfermarkt em 63 de 63 jogos (200 gols, 183 cartões)
- 2023: o ogol troca o mando de 15 jogos (quase todos das rodadas 15 a 21) sem trocar o placar, o que troca o vencedor ("Tainan City 0-3 Taipower" no lugar de Taipower 0-3 Tainan City, em 26/11), e copia no Taichung Futuro x Taipei Tianlong da 10ª rodada o placar do jogo da 17ª; fica a RSSSF, que fecha a tabela; não há artigo da temporada na Wikipédia, mas o calendário do transfermarkt desempata: dá os 84 jogos com o placar e o mando da RSSSF (pendência de 30/12/2026); 24 jogo(s) com o mando trocado no ogol (fica o da RSSSF); o ogol não tem 1 dos 84 jogos; o calendário do transfermarkt confere 84 jogo(s) com o mesmo placar, 2 com o mando trocado (fica o da RSSSF); em 13 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade); 15 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela; autores dos gols e cartões das súmulas do transfermarkt em 84 de 84 jogos (245 gols, 183 cartões)
- 2024: o calendário do transfermarkt confere 84 jogo(s) com o mesmo placar, todos com o mesmo mando; em 2 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade); 5 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia); autores dos gols e cartões das súmulas do transfermarkt em 83 de 84 jogos (266 gols, 264 cartões); 1 jogo(s) sem súmula que feche com o placar
- 2025/26: 2 jogo(s) com o mando trocado no ogol (fica o da RSSSF); o ogol não tem 2 dos 84 jogos; o calendário do transfermarkt confere 84 jogo(s) com o mesmo placar, 1 com o mando trocado (fica o da RSSSF); 1 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF); 3 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia); autores dos gols e cartões das súmulas do transfermarkt em 84 de 84 jogos (238 gols, 289 cartões)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Taipower: 20
- Tatung: 6
- Tainan City: 6
- Flying Camel: 5
- Taipei City Bank: 3
- National Taiwan University of Sport: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1983 | Flying Camel | Taipei City Bank |
| 1984 | Flying Camel | National Sports Training Center |
| 1985 | Flying Camel | Taipei City Bank |
| 1986 | Taipei City Bank | Flying Camel |
| 1987 | Taipower | Flying Camel |
| 1988 | Flying Camel | Taipower |
| 1989 | Taipei City Bank | Flying Camel |
| 1990 | Taipower | Taipei City Bank |
| 1991 | Taipei City Bank | National Sports Training Center |
| 1992 | Taipower | Tatung |
| 1993 | Flying Camel | Taipower |
| 1994 | Taipower | Taipei City Bank |
| 1995 | Taipower | Tatung |
| 1996 | Taipower | Tatung |
| 1997 | Taipower | Tatung |
| 1998 | Taipower | Taipei City Bank |
| 1999 | Taipower | Tatung |
| 2000/01 | Taipower | Tatung |
| 2001/02 | Taipower | Tatung |
| 2002/03 | Taipower | Tatung |
| 2004 | Taipower | Tatung |
| 2005 | Tatung | Taipower |
| 2006 | Tatung | Taipower |
| 2007 | Taipower | National Sports Training Center |
| 2008 | Taipower | Tatung |
| 2009 | National Taiwan University of Sport | Taipower |
| 2010 | Taipower | Tainan City |
| 2011 | Taipower | Tatung |
| 2012 | Taipower | Tatung |
| 2013 | Tatung | Taipower |
| 2014 | Taipower | National Sports Training Center |
| 2015/16 | Taipower | Tatung |
| 2017 | Tatung | Taipower |
| 2018 | Tatung | Taipower |
| 2019 | Tatung | Taipower |
| 2020 | Tainan City | Taipower |
| 2021 | Tainan City | Taipower |
| 2022 | Tainan City | Taichung Futuro |
| 2023 | Tainan City | Tatung |
| 2024 | Tainan City | Taichung Futuro |
| 2025/26 | Tainan City | Hang Yuan |

**Rebaixados marcados na classificação:** 26 em 18 edições (só onde a tabela publicada marca a queda); quem mais caiu: National Taiwan University of Sport (4), Thunderbird (4), Ming Chuan University (4), Ching Wen (2), Tainan City (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tpe-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **2020 · 1:** «Tatung                 awd Hang Yuen              [awarded 3-0 on May 27, originally
Taiwan Steel           4-0 Taiwan University       2-2; Hang Yuen used too many foreign
Taichung Futuro        0-0 Taipower                players]» → «Tatung                 awd Hang Yuen              [awarded 3-0 on May 27, originally 2-2; Hang Yuen used too many foreign players]
Taiwan Steel           4-0 Taiwan University
Taichung Futuro        0-0 Taipower»: a nota do jogo dado (Tatung 3-0 Hang Yuen, 5ª rodada) continua na coluna da direita das duas linhas de baixo ("2-2; Hang Yuen used too many foreign", "players]"): junta a nota na linha do jogo (o placar de campo, 2-2, fica no jogo)
- **2020 · 2:** «Taiwan Steel           abd Ming Chuan             [abandoned at 1-1 in injury time first half
Taipower               1-0 Tatung                  due to rain; at Ming Chuan University]» → «Taiwan Steel           abd Ming Chuan             [abandoned at 1-1 in injury time first half due to rain; at Ming Chuan University]
Taipower               1-0 Tatung»: a nota do jogo abandonado (Taiwan Steel x Ming Chuan, 8ª rodada, 14/06) continua na coluna da direita da linha de baixo ("due to rain; ..."): junta a nota na linha do jogo; o jogo terminou em 29/07 (3-2)
- **2018 · 1:** «Round 21 [Sep 30}» → «Round 21 [Sep 30]»: o colchete da data da 21ª rodada fecha com chave ("[Sep 30}")

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 11)

- **1997:** a RSSSF avisa "2 goals more conceded than scored" (154 gols pró e 156 contra na tabela): fica como está
- **2000/01:** a RSSSF avisa "total goal difference +2" (191 gols pró e 189 contra na tabela): fica como está
- **2006/wiki:** a tabela da Wikipédia dá 11 gols contra ao Taipower (a RSSSF, 10); as caixas de jogo da própria Wikipédia somam 10, como os jogos da RSSSF
- **2008/wiki:** a tabela da Wikipédia dá 31 gols pró ao Molten Tso I (a RSSSF, 32) e 15 jogos ao NSTC (são 14); a matriz de resultados da Wikipédia (53 dos 56 jogos) bate com a RSSSF
- **2009/ogol:** o ogol tem 9 placares diferentes da RSSSF (e datas de outras rodadas); fica a RSSSF, que fecha a tabela final dela e a da Wikipédia
- **2011/wiki:** a tabela da Wikipédia dá 27 gols pró ao NSTC e 72 contra ao Hualien County (a RSSSF, 28 e 73): o Hualien 1-10 NSTC de 27/08 da RSSSF, que o ogol confirma (os 42 jogos do ogol batem com a RSSSF)
- **2013/ogol:** o ogol de 2013 dá o mesmo nome e o mesmo código (Taichung City, 92662) ao Taichung City e ao Taipei City Dragons: os 14 jogos dos Dragons ficam sem a conferência do ogol (os outros 42 batem com a RSSSF)
- **2017/wiki:** a tabela da fase regular da Wikipédia dá 43 gols pró à Taiwan Sports University (a RSSSF, 46): os jogos da RSSSF somam 46 e os 114 do ogol batem com eles
- **2020/ogol:** o Taiwan Steel x Ming Chuan da 8ª rodada foi abandonado com 1-1 no fim do 1º tempo (14/06) e terminou em 29/07 com 3-2 (RSSSF); o ogol dá 4-2; fica a RSSSF, que fecha a tabela
- **2023/ogol:** o ogol troca o mando de 15 jogos (quase todos das rodadas 15 a 21) sem trocar o placar, o que troca o vencedor ("Tainan City 0-3 Taipower" no lugar de Taipower 0-3 Tainan City, em 26/11), e copia no Taichung Futuro x Taipei Tianlong da 10ª rodada o placar do jogo da 17ª; fica a RSSSF, que fecha a tabela; não há artigo da temporada na Wikipédia, mas o calendário do transfermarkt desempata: dá os 84 jogos com o placar e o mando da RSSSF (pendência de 30/12/2026)
- **2007/artilheiro:** sem artilheiro (D-75, duas fontes que se conferem): a soma dos gols com autor (41 de 41, das caixas de jogo da Wikipédia) dá Chiang Shih-lu (Taipower) com 4, como o "top_scorer" do mesmo artigo, mas é uma fonte só (a RSSSF não tem autores, o transfermarkt e o ogol não têm a temporada; procurado em 30/12/2026)

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 2)

- **2009 · Tainan City:** [clube = Tainan City] o ogol põe o nome atual do código 89126 (Tainan City) no Tainan County de 2009, que a RSSSF diz ser o Hun Sing (o time do Taipei Physical Education College) com o nome do condado ("Hun Sing were renamed Tainan County") e que em 2010 virou o Taipei PEC asics; os 15 jogos casam com os do Tainan County da RSSSF; é o mesmo clube do Tainan City de hoje (decisão do Guilherme de 24/12/2026)
- **2019 · Taichung City:** [clube = Taipei Red Lions] o ogol de 2019 chama de "Taichung City" (o código 92662, o do Taichung City de 2013 e 2014) o 8º clube, que a RSSSF chama de Taipei Red Lion (FC Taicheng renomeado): os 21 jogos casam com os do Taipei Red Lion (1-0 Ming Chuan em 14/04, 1-2 Taipower em 28/04...)

### Identidade dos clubes

Regras em `coleta/tpe-1/clubes_tpe.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga de Taipé Chinesa (Taiwan): cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de
campeões) aponta para um clube.

Nome de exibição: o nome do clube sem o patrocinador (Tatung, Taipower, Hang Yuan, AC Taipei, Tainan City, Taichung
Rock), na grafia da Wikipédia em inglês. Nenhum nome existe em outro país nem no banco (consulta de 23/12/2026; o
Jing-feng, de 24/12/2026). Os
nomes de patrocinador e de época ficam nos nomes_fonte do clubes.csv.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/tpe-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas da
RSSSF (as páginas de cada temporada e a lista de campeões, taiwanchamp.html) e pela passagem dos clubes de uma temporada
para a outra (quem fica, quem sobe):
- Tatung = Ta Tung = Taipei City Tatung = Taiwan Shihu / Leopard Cat (2022 a 2024/25; o artigo: "changed their name from
  Tatung FC to Leopard Cat ... In 2025, they changed their name back to Tatung FC"); de Taipei.
- Taipower = Taiwan Power Company = Tai Power = Kaohsiung County Taipower; de Fongshan (Kaohsiung).
- Flying Camel = Fei To (a RSSSF de 1994: "Fei To [aka Flying Camel]"; o artigo: 飛駝, da logística do Exército).
- Taipei City Bank = Taipei Bank = City Bank (2000/01; dissolvido em 1999/2000, o artigo).
- National Sports Training Center = Lu Kuang / Lukuang = Army (o time do Exército; 1983 a 1999 e 2005) = Fubon Financial
  em 2006 = Chateau Kenting em 2007 = NSTC (2008 a 2018). O artigo do NSTC: "Formerly known as the Lukuang football team
  or Taiwan Army football team"; "Naming Scheme: 2006: Fubon Financial Holding; 2007: Chateau Beach Resort Kenting;
  2008: National Sports Training Center"; o artigo da Enterprise Football League e o da temporada de 2006 dão o mesmo
  ("NSTC (as Fubon Financial)"); a RSSSF de 2008: "NSTC ... formerly known as Chateau Kenting, previously Taiwan Army,
  Lukuang". A RSSSF conta "Lu Kuang (Army)", "National Sports Training Center" e "Chateau Kenting" à parte no top-4.
- a seleção sub-23 (olímpica) de Taipé Chinesa jogou a Enterprise como China Steel (2006) e Fubon Financial (2007 e
  2008) (o artigo da seleção: "enters the Enterprise Football League with a different name every year: China Steel
  (2006), Fubon Financial (2007-2008)"; o da temporada de 2008: "Fubon Financial: Chinese Taipei National Under-23
  football team"). Decisão do Guilherme de 23/12/2026: ficam como clubes com o nome da época, com a nota (sem ligar à
  seleção): "China Steel" (2006) e "Fubon Financial" (2007 e 2008). O Fubon Financial de 2006 é o NSTC (acima).
- National Taiwan University of Sport (Taichung) = Taiwan Provincial College of Physical Education (1983) = Taiwan
  Athletic College (1985) = Taiwan PEC / Taiwan PE College / Taiwan College of P.E. (até 2005) = Molten Tso I (2008,
  "team of National Taiwan College of Physical Education", RSSSF) = Chia Cheng Hsin (Intercity de 2008, "new name for
  Molten Tso I") = Kaohsiung Yaoti (2009, "new name for Chia Cheng Hsin"; o campeão de 2009) = Hasus TSU (2010,
  "Kaohsiung Yaoti were renamed Hasus TSU") = TSU / Taiwan Sports University (2012 a 2018) = Taichung City (2013) =
  Taiwan University / Land Home NTUS (2019 a 2021). É o time da universidade (o mesmo nome mudou com a instituição:
  college provincial, NTCPE, NTUPES em 2008, NTUS em 2013). O Taichung City de 2013 é ela: o artigo do clube dá a
  campanha de 2013 como "Taichung City Dragon" (10-1-3, 44-14, os números da RSSSF), a TSU não aparece em 2013, e os seis
  primeiros de 2013 são os seis que ficam em 2014 (com a Taiwan Sports University no lugar do Taichung City). A RSSSF
  conta a "Taiwan College of Physical Education" à parte da "TSU [formerly Hasus, Kaohsiung Yaoti]" no top-4. Em 2024 o
  time passou a vaga da 2ª divisão ao Taichung Rock (outro clube).
- Tainan City = Taipei PEC (Taipei Physical Education College; 1983, "Taipei Athletic College" em 1985) = Hun Sing
  (2008, "team of Taipei Physical Education College") = Tainan County (2009, "Hun Sing were renamed Tainan County") =
  Taipei PEC asics (2010, "Tainan County were renamed Taipei PEC asics") = Taipei PEC Hung H (2011) = Tainan City (2012
  em diante) = Taiwan Steel (2019 em diante; "Tainan City TSG"; a RSSSF: "Taiwan Steel [aka TSG Tainan City; formerly
  Tainan City]"). Um clube só, com o nome de exibição Tainan City (decisão do Guilherme de 24/12/2026): a Wikipédia em
  chinês liga o "台南市" de 2012 ao 臺北市立體育學院 (o Taipei PEC) e o de 2013 ao 臺北市立大學 (a universidade que
  absorveu o PEC em 2013), com o mesmo técnico (Lo Chih-tsung, 羅智聰, o campeão de 2020 e 2021); o artigo zh do
  Taiwan Steel (臺南市台灣鋼鐵足球隊) dá o time de 2017 com base no do 臺北市立大學 e o patrocínio do 鴻鑫, o mesmo do
  "Hun Sing"/"南縣鴻鑫" de 2008 e do "北體鴻鑫" de 2011; o artigo en: "most of the players came from Tianmu Campus,
  University of Taipei", e o Taiwan Steel "acquired the club" em 2019 (a compra do clube, não da vaga); o ogol usa o
  mesmo código (89126) para o Tainan County de 2009 e o Tainan City de 2012 a 2026. Fica contra: o artigo en diz que o
  clube "was established" para a liga de 2017; a RSSSF conta o "Taipei PEC (Tainan County)" à parte no top-4. A cidade
  de cada época vai na observação da classificação (explicacoes.CIDADE_EPOCA, D-29 a 1): Taipei (1983 a 2007, e 2010 e
  2011, como Taipei PEC asics / Hung H, o "北體"), o condado de Tainan (2008 e 2009) e Tainan de 2012 em diante (o
  condado se juntou à cidade em dezembro de 2010).
- Jing-feng (1989, 1991 a 1993) é outro clube, separado do Ming Chuan University (decisão do Guilherme de 24/12/2026):
  a RSSSF tem dúvida ("apparently later called Ming Chuan", "renamed Ming Chuan?"), e a Wikipédia em chinês
  (銘傳大學足球隊) diz "男子隊成立於1992年": o time masculino do Ming Chuan não existia em 1989, quando o Jing-feng já
  jogava a 1ª divisão. Nenhuma fonte liga os dois; o nome chinês do Jing-feng não aparece. O Ming Chuan começa em 1994.
- Ming Chuan University = Bros (Enterprise de 2008: "team of Ming Chuan University", RSSSF; "Bros: Ming Chuan University
  football team", Wikipédia) = Taipei Bros / Taipei County Hanchuang (2009; "Taipei Bros were renamed Taipei County
  Hanchuang"; decisão do Guilherme de 24/12/2026): a Wikipédia em chinês liga o "悍創 Bros" de 2008 (sede em Guishan,
  Taoyuan, o campus do Ming Chuan) e o "北縣悍創" de 2009 ao 銘傳大學足球隊, e a Wikipédia en redireciona "Taipei County
  Hanchuang FC" para o artigo do Ming Chuan. Fica contra: a RSSSF de 2010 diz que o Ming Chuan foi "readmitted to the
  league after last entering in 2008", e o ogol dá códigos diferentes ao Taipei Bros de 2009 (32968) e ao Ming Chuan de
  2011 em diante (67953).
- Taipei County (2010): o time do condado, outro clube (a Wikipédia em chinês de 2010 dá o "台北縣" com outro técnico,
  蔡文漳; o do Ming Chuan é 高庸), que joga em 2010 ao lado do Ming Chuan.
- Hang Yuan = Air Source Development (2013) = Air Source Utilities (2014, 2015/16) = Fujen University (2016/17) = Hang
  Yuen FC (2018 em diante): o artigo, "The club was previously known as Air Source Development ... For the newly revamped
  2017 Taiwan Football Premier League, Air Source Development changed their name to Hang Yuan F.C. and enlisted the help
  of Fu Jen Catholic University" (航源 é Air Source); a RSSSF: "Hang Yuen FC [formerly Fujen University]". Confirmado em
  24/12/2026: a Wikipédia em chinês (航源足球隊) diz que desde 2017 o 航源 forma o "航源FC" junto com o time da
  universidade Fu Jen (o mesmo clube, com outro elenco), e o ogol usa o mesmo código (84158) para o Air Source de 2013 e
  2014 e o Hang Yuen de 2018 em diante. A nota da RSSSF de 2017 ("Air Source Utilities ceded (or returned) their place
  to Fujen Catholic University") fica contra, mas a própria RSSSF diz depois "Fujen University were renamed Hang Yuen FC".
- Taipei Red Lions = FC Taicheng (2018) = Taipei Red Lion (2019, 2020); Taipei Elite = Taipei Flight Skywalkers (2021) =
  Taipei Tianlong / Taipei Dragons (2023): outro clube ("formed in 2021 after the Zhanyi Group took over the license of
  Red Lions ... relaunch the club as a new entity"; a transferência da vaga, D-29 a). A RSSSF diz "Taipei Red Lion were
  renamed Taipei Flight Skywalkers".
- AC Taipei = Andy Chen Academy (a 2ª divisão, 2020 e 2021); Taichung Rock = Taichung Panshi (磐石, 2025/26); I-Shou
  University = E-United Group (2008, "based on team of I-Shou University"); Thunderbird = Lei Niao (雷鳥); Ilan Youth =
  I-Lain Youth (2000/01; a escola de Yilan); Taichung City (2015/16, que subiu pelo classificatório de 2015; não entrou em
  2016/17) é outro clube, separado da universidade.
```

## 8. O que não deu para coletar

- **Fora do pacote:** o 1967/68; a Intercity Football League de 2007 e 2008; os classificatórios (2009, 2014, 2015/16, 2016/17); a repescagem ("Promotion/Relegation Playoff", "Qualification Playoff"); a 2ª divisão ("Division B", "Taiwan B League"); as copas (FA Cup, Chung Cheng Cup); 2026/27, em andamento.
- **Edições sem jogos:** 21 (1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000/01, 2001/02, 2002/03, 2004).
- **Edições sem jogos** (21): 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000/01, 2001/02, 2002/03, 2004.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2010s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tpe-1.md`):

- TPE1-001 (baixa) D artilheiros — 2020; 2021; 2023; 2024: a soma dos gols com autor do pacote (súmulas do transfermarkt) e a tabela "Golden Boot" da Wikipédia en (Taiwan Football Premier League) dão o mesmo artilheiro com os mesmos gols (D-75): 2020 Ange Kouamé (Tatung) 20 (267
- TPE1-002 (baixa) B rebaixados — 1993; 1994: a RSSSF (taiwan8693, taiwan94) dá "Maritime College [relegated]" em 1993 e "7.Ming Chuan ... Relegated" em 1994; a tabela "Promotions and relegations" da Wikipédia en (Enterprise Football League) dá 1993 "Relegations: No
- TPE1-003 (baixa) D autores — 2005; 2006: a Wikipédia das caixas de jogo dá os nomes em chinês; o projeto escreve os nomes em letras latinas (a coleta Ásia já tem coleta/comum-asia/romanizar.py) | SUGESTÃO: romanizar os 13 nomes (Wade-Giles, como os outros de Ta

## 10. Arquivos e comandos

Código em `coleta/tpe-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol a liga de Taipé Chinesa ("liga-taipe", id 745; as edições com o nome "taiwan-league-AAAA-AA") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga de Taipé Chinesa (Taiwan) para data/coleta/tpe-1/rsssf/: a lista de campeões |
| `baixar_transfermarkt.py` | Baixa do transfermarkt (competição TFPL), para data/coleta/tpe-1/transfermarkt/ (pendências de fonte de 30/12/2026): |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/tpe-1/wikipedia/: |
| `campeoes.py` | Campeão, vice, 3º e 4º de cada temporada da liga de Taipé Chinesa pela lista da RSSSF |
| `clubes_tpe.py` | Identidade dos clubes da liga de Taipé Chinesa (Taiwan): cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de |
| `explicacoes.py` | Correções e casos especiais da liga de Taipé Chinesa, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga de Taipé Chinesa, já com o nome de exibição dos clubes (clubes_tpe.py). A |
| `importar.py` | Monta o pacote do Campeonato Taiwanês (tpe-1, a 1ª divisão de Taipé Chinesa) em data/coleta/tpe-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga de Taipé Chinesa (Taiwan) (data/coleta/tpe-1/rsssf/, pasta tablest/ da RSSSF). |
| `parte2.py` | Temporadas da liga de Taipé Chinesa em fases, pela página da RSSSF (escrito para esta liga, no molde do parte2.py do |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/tpe-1.md) a partir do pacote e de data/coleta/tpe-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final, matriz de resultados e caixas de jogo dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/tpe-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-tpe-1/`.
- Pacote: `data/coleta/tpe-1/pacote/`; relatório: `docs/coleta/tpe-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tpe-1/baixar_ogol.py
python coleta/tpe-1/baixar_rsssf.py
python coleta/tpe-1/baixar_transfermarkt.py
python coleta/tpe-1/baixar_wikipedia.py
python coleta/tpe-1/importar.py
python coleta/tpe-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py tpe-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

