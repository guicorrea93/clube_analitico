# Campeonato Taiwanês (1ª divisão de Taipé Chinesa) — coleta de dados

Gerado por `python coleta/tpe-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/tpe-1/pacote/`.

**Edições:** 41. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1983 a 2025/26, as 41 edições da lista
de campeões da RSSSF, `taiwanchamp.html`, "Number of Wins (41)", a mesma do artigo da Enterprise Football League e do da
TFPL na Wikipédia): National Football League (1983 a 2005), Fubon Enterprise Football League (2006 a 2008), Intercity
Football League (2009), City A-League (2010 a 2013), National Urban League (2014 e 2015/16) e Taiwan Football Premier
League (2017 em diante). Campeão, vice, 3º e 4º: a lista da RSSSF. Títulos: Taipower 20, Tatung 6, Tainan City 6, Flying Camel 5, Taipei City Bank 3, National Taiwan University of Sport 1.

Decisões do Guilherme (23/12/2026): 1994 com o Taipower campeão, como a lista (a tabela da RSSSF, com o Ta Tung em 1º e
depois desclassificado, fica só em `tabelas_publicadas`); a 1ª temporada da TFPL se chama "2017" (a "2016/17" da RSSSF;
o classificatório de 2016 fica fora); o 1967/68 (Wah Kiu Yat Po) e a Intercity de 2007 e 2008 (paralela à Enterprise)
ficam fora; os times que eram a seleção sub-23 (China Steel em 2006, Fubon Financial em 2007 e 2008) ficam como clubes
com o nome da época, com a nota.

O que há em cada período: só os quatro primeiros em 1984, 1998, 1999, 2001/02, 2002/03 e 2004; os quatro primeiros e a
lista dos outros participantes, sem números, em 1983, 1986 a 1993, 1995 e 1996; só a tabela em 1985, 1994, 1997 e
2000/01; todos os jogos de 2005 a 2025/26, com 2010 (primeira fase e fase final com os números da primeira), 2014 (duas
fases e a tabela somada), 2015/16 (torneio de outono e de primavera e a tabela somada) e 2017 (fase regular, final e 3º
lugar de ida e volta) em fases.

**Fora do pacote:** o 1967/68; a Intercity Football League de 2007 e 2008; os classificatórios (2009, 2014, 2015/16,
2016/17); a repescagem ("Promotion/Relegation Playoff", "Qualification Playoff"); a 2ª divisão ("Division B", "Taiwan B
League"); as copas (FA Cup, Chung Cheng Cup); 2026/27, em andamento.

**Fontes:** RSSSF (`data/coleta/tpe-1/rsssf/`, pasta `tablest/`: as 28 páginas que a lista de campeões liga; o trecho da
liga de cada página em `ler_rsssf.TRECHO`); ogol (competição "liga-taipe", id 745, jogos de 2009, de 2011 a 2014 e de 2017
em diante; a edição pelas datas dos jogos, porque o rótulo do seletor erra nas antigas; `data/coleta/tpe-1/ogol/` e
`data/cache/ogol-tpe-1/`); Wikipédia em inglês (artigos das temporadas: tabelas, matrizes de resultados e, de 2005 a 2007,
as caixas de jogo com os autores dos gols, os cartões e o estádio; os artigos dos clubes, em
`data/coleta/tpe-1/wikipedia/clubes/`).

**Clubes:** 37, todos de Taipé Chinesa. Nome sem o patrocinador (Tatung, Taipower, Tainan City, Hang Yuan, AC Taipei,
Taichung Rock), nenhum repetido em outro país. Identidade pela regra D-29 a (motivos no `coleta/tpe-1/clubes_tpe.py`):
Tatung = Ta Tung = Taiwan Shihu / Leopard Cat (2022 a 2024/25); Taipower = Taiwan Power Company; Flying Camel = Fei To;
National Sports Training Center = Lu Kuang (Army) = Fubon Financial (2006) = Chateau Kenting (2007) = NSTC; National
Taiwan University of Sport = Taiwan PEC (o college provincial de educação física de Taichung) = Molten Tso I = Chia Cheng
Hsin = Kaohsiung Yaoti (o campeão de 2009) = Hasus TSU = TSU = Taichung City (2013) = Taiwan University; Tainan City =
Taipei PEC = Hun Sing = Tainan County (2009) = Taipei PEC asics / Hung H = Taiwan Steel (a cidade de cada época na
observação: Taipei, o condado de Tainan em 2008 e 2009, Tainan de 2012 em diante); Ming Chuan University = Bros (2008) =
Taipei County Hanchuang (2009); Hang Yuan = Air Source Development / Utilities = Fujen University; Taipei Red Lions = FC
Taicheng; Taipei Elite = Taipei Flight Skywalkers = Taipei Tianlong (outro clube: assumiu a licença dos Red Lions em
2021); separados: Jing-feng (1989 a 1993), Taipei County (2010), Taichung City (2015/16), China Steel e Fubon Financial
(a seleção sub-23). Decisões do Guilherme de 24/12/2026 (Tainan City, Jing-feng, Hanchuang).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2008, 2018, 2020); o jogo abandonado fica de fora e o
jogo de novo entra (2025/26), ou entra o resultado do jogo terminado em outro dia (2020). Jogos: a RSSSF (as rodadas, com
a data e, em 2006 a 2008, o estádio). O mando é a ordem da lista da RSSSF: nas temporadas antigas os jogos eram em sede
fixa por rodada e a lista põe às vezes o mesmo clube na frente nos dois jogos do par (2005: três jogos com o mando da
caixa da Wikipédia). Correções com prova em `coleta/tpe-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o
campeão em cima; nas temporadas em fases, a regra de cada uma (`parte2.py`). Pontos por vitória tirados da tabela (2 em
1985 e 1994, 3 de 1997 em diante). Rebaixado: o marcado na tabela ou na lista de participantes, conferido contra a
temporada seguinte; quem perdeu a repescagem entra por prova (`explicacoes.REBAIXAMENTO`: 2017 Ming Chuan, 2018 Royal
Blues, 2021 Taipei Elite; 1993 Maritime College e 1994 Ming Chuan com a nota da divergência com a Wikipédia). Autores
dos gols: os das caixas de jogo da Wikipédia de 2005 a 2007, nos jogos em que os gols dos dois lados estão todos lá (os
nomes que o artigo dá só em caracteres chineses, em 2005, romanizados em Wade-Giles, com os caracteres na observação do
jogo: `explicacoes.ROMANIZA`), e, de 2020 em diante,
os das súmulas do transfermarkt, com os cartões (`fontes.sumulas_tm`; casadas pelo par e pelo placar; as súmulas de 2017
a 2019 vêm sem os lances); artilheiro só quando ao menos 95% dos gols têm autor e uma segunda fonte confere (D-75;
`explicacoes.ARTILHEIRO_CONFERE`: de 2020 a 2024 a tabela "Golden Boot" do artigo da liga na Wikipédia; em 2022, em
que ela dá 20, a tabela do artigo da temporada dá os 19 da soma, D-324). De 2017 em diante, o calendário do transfermarkt confere os placares e o mando
(`fontes.transfermarkt`).

**Regras comuns da Ásia (recado da revisão de 30/12/2026):** o jogo abandonado e completado depois (2020, Tainan City x
Ming Chuan University) é um jogo só, com a data do início e "suspenso em 14/06/2020 e completado em 29/07/2020" (D-259).
Sem intervalo de datas (D-228) nem dia com "?" (D-246) na liga. A ordem das temporadas em fases (a tabela somada da
página em 2014 e 2015/16; a fase final e a primeira fase em 2010; final, 3º lugar e fase regular em 2017) já segue a
fase alcançada: não mudou.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (em todas as temporadas com jogos, sem diferença); a
tabela da RSSSF contra a da Wikipédia; o top-4 da lista contra a tabela; os placares da RSSSF contra os do ogol, os da
matriz de resultados da Wikipédia e os das caixas de jogo.

**Edições sem jogos:** 21 (1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000/01, 2001/02, 2002/03, 2004).

**Resumo:** 1229 jogos, 1511 gols com autor, 1344 cartões.

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1983 | 7 | 0 | 0 | 0 | nenhuma | Flying Camel | Taipei City Bank |
| 1984 | — | 0 | 0 | 0 | nenhuma | Flying Camel | National Sports Training Center |
| 1985 | 8 | 0 | 0 | 0 | nenhuma | Flying Camel | Taipei City Bank |
| 1986 | 8 | 0 | 0 | 0 | nenhuma | Taipei City Bank | Flying Camel |
| 1987 | 8 | 0 | 0 | 0 | nenhuma | Taipower | Flying Camel |
| 1988 | 8 | 0 | 0 | 0 | nenhuma | Flying Camel | Taipower |
| 1989 | 8 | 0 | 0 | 0 | nenhuma | Taipei City Bank | Flying Camel |
| 1990 | 8 | 0 | 0 | 0 | nenhuma | Taipower | Taipei City Bank |
| 1991 | 8 | 0 | 0 | 0 | nenhuma | Taipei City Bank | National Sports Training Center |
| 1992 | 7 | 0 | 0 | 0 | nenhuma | Taipower | Tatung |
| 1993 | 7 | 0 | 0 | 0 | nenhuma | Flying Camel | Taipower |
| 1994 | 8 | 0 | 0 | 0 | nenhuma | Taipower | Taipei City Bank |
| 1995 | 8 | 0 | 0 | 0 | nenhuma | Taipower | Tatung |
| 1996 | 8 | 0 | 0 | 0 | nenhuma | Taipower | Tatung |
| 1997 | 8 | 0 | 0 | 0 | nenhuma | Taipower | Tatung |
| 1998 | — | 0 | 0 | 0 | nenhuma | Taipower | Taipei City Bank |
| 1999 | — | 0 | 0 | 0 | nenhuma | Taipower | Tatung |
| 2000/01 | 7 | 0 | 0 | 0 | nenhuma | Taipower | Tatung |
| 2001/02 | — | 0 | 0 | 0 | nenhuma | Taipower | Tatung |
| 2002/03 | — | 0 | 0 | 0 | nenhuma | Taipower | Tatung |
| 2004 | — | 0 | 0 | 0 | nenhuma | Taipower | Tatung |
| 2005 | 8 | 56 | 225 | 66 | RSSSF | Tatung | Taipower |
| 2006 | 4 | 18 | 53 | 36 | RSSSF | Tatung | Taipower |
| 2007 | 4 | 12 | 41 | 41 | RSSSF | Taipower | National Sports Training Center |
| 2008 | 8 | 56 | 157 | 0 | RSSSF | Taipower | Tatung |
| 2009 | 6 | 45 | 166 | 0 | RSSSF | National Taiwan University of Sport | Taipower |
| 2010 | 9 | 51 | 204 | 0 | RSSSF | Taipower | Tainan City |
| 2011 | 7 | 42 | 210 | 0 | RSSSF | Taipower | Tatung |
| 2012 | 7 | 42 | 165 | 0 | RSSSF | Taipower | Tatung |
| 2013 | 8 | 56 | 250 | 0 | RSSSF | Tatung | Taipower |
| 2014 | 8 | 56 | 261 | 0 | RSSSF | Taipower | National Sports Training Center |
| 2015/16 | 8 | 56 | 271 | 0 | RSSSF | Taipower | Tatung |
| 2017 | 8 | 116 | 466 | 0 | RSSSF | Tatung | Taipower |
| 2018 | 8 | 84 | 341 | 0 | RSSSF | Tatung | Taipower |
| 2019 | 8 | 84 | 330 | 0 | RSSSF | Tatung | Taipower |
| 2020 | 8 | 84 | 270 | 267 | RSSSF | Tainan City | Taipower |
| 2021 | 8 | 56 | 152 | 152 | RSSSF | Tainan City | Taipower |
| 2022 | 7 | 63 | 200 | 200 | RSSSF | Tainan City | Taichung Futuro |
| 2023 | 8 | 84 | 245 | 245 | RSSSF | Tainan City | Tatung |
| 2024 | 8 | 84 | 269 | 266 | RSSSF | Tainan City | Taichung Futuro |
| 2025/26 | 8 | 84 | 238 | 238 | RSSSF | Tainan City | Hang Yuan |

## Conferência e observações, edição a edição

### 1983

- Formato: pontos corridos, 7 clubes (só os quatro primeiros e a lista dos outros, sem números).
- Jogos: nenhuma.
- a RSSSF tem os quatro primeiros ("Top Final Table") e os outros três participantes, sem a ordem nem os números (fonte: South China Morning Post); nenhum rebaixado.

### 1984

- Formato: pontos corridos (só os quatro primeiros, sem a tabela).
- Jogos: nenhuma.
- só os quatro primeiros, pela lista de campeões da RSSSF (nenhuma fonte tem a tabela).

### 1985

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- Wikipédia (tabela): 8 iguais, 0 diferentes.

### 1986

- Formato: pontos corridos, 8 clubes (só os quatro primeiros e a lista dos outros, sem números).
- Jogos: nenhuma.

### 1987

- Formato: pontos corridos, 8 clubes (só os quatro primeiros e a lista dos outros, sem números).
- Jogos: nenhuma.

### 1988

- Formato: pontos corridos, 8 clubes (só os quatro primeiros e a lista dos outros, sem números).
- Jogos: nenhuma.

### 1989

- Formato: pontos corridos, 8 clubes (só os quatro primeiros e a lista dos outros, sem números).
- Jogos: nenhuma.

### 1990

- Formato: pontos corridos, 8 clubes (só os quatro primeiros e a lista dos outros, sem números).
- Jogos: nenhuma.

### 1991

- Formato: pontos corridos, 8 clubes (só os quatro primeiros e a lista dos outros, sem números).
- Jogos: nenhuma.

### 1992

- Formato: pontos corridos, 7 clubes (só os quatro primeiros e a lista dos outros, sem números).
- Jogos: nenhuma.

### 1993

- Formato: pontos corridos, 7 clubes (só os quatro primeiros e a lista dos outros, sem números).
- Jogos: nenhuma.

### 1994

- Formato: pontos corridos, 8 clubes (só a tabela, que fica em tabelas_publicadas; o 1º foi desclassificado).
- Jogos: nenhuma.
- a tabela da RSSSF (fonte: Sergei Makarov) tem o Ta Tung em 1º (12 jogos, 19 pontos), mas "it would seem Ta Tung were later disqualified as the top-4 of the season eventually was: 1. Tai Power, 2. Taipei City Bank, 3. Flying Camel, 4. Lu Kuang"; a lista de campeões dá o Taipower campeão (decisão do Guilherme de 23/12/2026: vale a lista). A tabela fica em tabelas_publicadas; a classificação tem os quatro da lista e depois os outros na ordem da tabela, sem os números (o Ta Tung por último, como desclassificado). O Ming Chuan e o Thunder Bird jogaram só 7 jogos ("Relegated").
- Wikipédia (tabela): 8 iguais, 0 diferentes.

### 1995

- Formato: pontos corridos, 8 clubes (só os quatro primeiros e a lista dos outros, sem números).
- Jogos: nenhuma.

### 1996

- Formato: pontos corridos, 8 clubes (só os quatro primeiros e a lista dos outros, sem números).
- Jogos: nenhuma.

### 1997

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF avisa "2 goals more conceded than scored" (154 gols pró e 156 contra na tabela): fica como está.
- Wikipédia (tabela): 8 iguais, 0 diferentes.

### 1998

- Formato: pontos corridos (só os quatro primeiros, sem a tabela).
- Jogos: nenhuma.

### 1999

- Formato: pontos corridos (só os quatro primeiros, sem a tabela).
- Jogos: nenhuma.

### 2000/01

- Formato: pontos corridos, 7 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF avisa "total goal difference +2" (191 gols pró e 189 contra na tabela): fica como está.
- Wikipédia (tabela): 7 iguais, 0 diferentes.

### 2001/02

- Formato: pontos corridos (só os quatro primeiros, sem a tabela).
- Jogos: nenhuma.

### 2002/03

- Formato: pontos corridos (só os quatro primeiros, sem a tabela).
- Jogos: nenhuma.

### 2004

- Formato: pontos corridos (só os quatro primeiros, sem a tabela).
- Jogos: nenhuma.

### 2005

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- depois da temporada a liga foi reorganizada (RSSSF: "reduced to 4 clubs (Tatung and Taipower, and two new clubs, China Steel and Fubon Financial").
- 3 jogo(s) com o mando da caixa de jogo da Wikipédia (a RSSSF põe o mesmo clube na frente nos dois jogos do par).
- caixas de jogo da Wikipédia: 56 jogos casados; autores dos gols completos em 16; os nomes dos jogadores como o artigo os escreve (muitos em caracteres chineses).
- em 11 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- Wikipédia (tabela): 8 iguais, 0 diferentes.
- Wikipédia (caixas): 56 iguais, 0 diferentes.

### 2006

- Formato: pontos corridos, 4 clubes.
- Jogos: RSSSF.
- Fubon Enterprise Football League, com 4 clubes em três turnos; Tatung e Taipower empataram em 18 pontos: título do Tatung no confronto direto (RSSSF: "[3 2 0 1 6-2 6]" e "[3 1 0 2 2-6 3]"); o China Steel era a seleção sub-23 (olímpica) de Taipé Chinesa e o Fubon Financial, o time do National Sports Training Center (o antigo Lukuang), pelos artigos da Wikipédia.
- a tabela da Wikipédia dá 11 gols contra ao Taipower (a RSSSF, 10); as caixas de jogo da própria Wikipédia somam 10, como os jogos da RSSSF.
- caixas de jogo da Wikipédia: 18 jogos casados; autores dos gols completos em 11; os nomes dos jogadores como o artigo os escreve (muitos em caracteres chineses).
- Wikipédia (tabela): 3 iguais, 1 diferentes.
- Wikipédia (caixas): 18 iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Taipower: 9 6-0-3 17-10 x 9 6-0-3 17-11.

### 2007

- Formato: pontos corridos, 4 clubes.
- Jogos: RSSSF.
- 4 clubes em dois turnos (o 1º em Fongshan em janeiro, o 2º em Taipei em abril, com a pausa para a seleção olímpica); o Chateau Kenting era o time do National Sports Training Center e o Fubon Financial, a seleção sub-23 (Wikipédia).
- sem artilheiro (D-75, duas fontes que se conferem): a soma dos gols com autor (41 de 41, das caixas de jogo da Wikipédia) dá Chiang Shih-lu (Taipower) com 4, como o "top_scorer" do mesmo artigo, mas é uma fonte só (a RSSSF não tem autores, o transfermarkt e o ogol não têm a temporada; procurado em 30/12/2026).
- 4 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF).
- caixas de jogo da Wikipédia: 12 jogos casados; autores dos gols completos em 12; os nomes dos jogadores como o artigo os escreve (muitos em caracteres chineses).
- em 2 dos 6 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- Wikipédia (tabela): 4 iguais, 0 diferentes.
- Wikipédia (matriz): 12 iguais, 0 diferentes.
- Wikipédia (caixas): 12 iguais, 0 diferentes.

### 2008

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o Fubon Financial era a seleção sub-23 de Taipé Chinesa (RSSSF: "[Taiwan U-23]"); Taipower e Tatung empataram em 35 pontos: título do Taipower pelo saldo (28 x 23).
- a tabela da Wikipédia dá 31 gols pró ao Molten Tso I (a RSSSF, 32) e 15 jogos ao NSTC (são 14); a matriz de resultados da Wikipédia (53 dos 56 jogos) bate com a RSSSF.
- 26 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF).
- em 28 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- Wikipédia (tabela): 6 iguais, 2 diferentes.
- Wikipédia (matriz): 53 iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, National Taiwan University of Sport: 14 10-0-4 32-8 x 14 10-0-4 31-8; tabela RSSSF x Wikipédia, National Sports Training Center: 14 3-2-9 7-21 x 15 3-2-10 7-21.

### 2009

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- Intercity Football League, 1ª divisão pela primeira vez (Division A, 6 clubes em três turnos); o classificatório de janeiro, a repescagem e a Division B ficam fora; Kaohsiung Yaoti e Kaohsiung County Taipower empataram em 34 pontos: título do Yaoti (venceu dois dos três jogos entre eles).
- o ogol tem 9 placares diferentes da RSSSF (e datas de outras rodadas); fica a RSSSF, que fecha a tabela final dela e a da Wikipédia.
- 4 jogo(s) com o mando trocado no ogol (fica o da RSSSF).
- 1 data(s) do ogol a mais de um dia da da RSSSF (fica a da RSSSF).
- em 8 dos 15 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- 9 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia).
- ogol: o ogol põe o nome atual do código 89126 (Tainan City) no Tainan County de 2009, que a RSSSF diz ser o Hun Sing (o time do Taipei Physical Education College) com o nome do condado ("Hun Sing were renamed Tainan County") e que em 2010 virou o Taipei PEC asics; os 15 jogos casam com os do Tainan County da RSSSF; é o mesmo clube do Tainan City de hoje (decisão do Guilherme de 24/12/2026).
- Wikipédia (tabela): 6 iguais, 0 diferentes.
- ogol: 36 iguais, 9 diferentes.
- Diferenças: 2009-10-10 National Taiwan University of Sport 1-0 Taipower (ogol 0-1, 2009-10-09); 2009-10-31 Ming Chuan University 2-3 National Taiwan University of Sport (ogol 0-0, 2009-10-20); 2009-10-31 Kaohsiung City 2-7 Taipower (ogol 0-5, 2009-10-20); 2009-09-12 Ming Chuan University 8-1 Kaohsiung City (ogol 1-2, 2009-06-19); 2009-07-01 Tainan City 0-0 Tatung (ogol 2-1, 2009-10-20); 2009-09-19 National Taiwan University of Sport 4-1 Tatung (ogol com o mando trocado, Tatung 4-1 National Taiwan University of Sport, 2009-09-18); 2009-09-26 Tatung 2-3 Taipower (ogol com o mando trocado, Taipower 2-3 Tatung, 2009-09-25); 2009-10-10 Kaohsiung City 0-2 Tatung (ogol com o mando trocado, Tatung 0-2 Kaohsiung City, 2009-10-09); 2009-10-03 Kaohsiung City 0-4 Tainan City (ogol com o mando trocado, Tainan City 8-1 Kaohsiung City, 2009-07-10).

### 2010

- Formato: primeira fase em turno único (9 clubes) e fase final dos 6 primeiros em turno único, com os números da primeira.
- Jogos: RSSSF.
- City A-League: primeira fase com 9 clubes (a "Intermediate Round" 1 e 2, de 1º e 8/5, no lugar da 4ª rodada) e a fase final dos 6 primeiros, com os números da primeira; o Ming Chuan, o I-Shou University e o NSTC voltaram à liga (RSSSF).
- classificação: a fase final (1º ao 6º, com os jogos das duas fases) e depois a primeira fase.
- Wikipédia (tabelas): 15 iguais, 0 diferentes.

### 2011

- Formato: pontos corridos, 7 clubes.
- Jogos: RSSSF.
- Taipower e Tatung empataram em 30 pontos: título do Taipower pelo saldo (36 x 29); rodadas fora de ordem na RSSSF.
- a tabela da Wikipédia dá 27 gols pró ao NSTC e 72 contra ao Hualien County (a RSSSF, 28 e 73): o Hualien 1-10 NSTC de 27/08 da RSSSF, que o ogol confirma (os 42 jogos do ogol batem com a RSSSF).
- em 8 dos 21 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- Wikipédia (tabela): 5 iguais, 2 diferentes.
- ogol: 42 iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, National Sports Training Center: 12 3-1-8 28-28 x 12 3-1-8 27-28; tabela RSSSF x Wikipédia, Hualien County: 12 0-1-11 5-73 x 12 0-1-11 5-72.

### 2012

- Formato: pontos corridos, 7 clubes.
- Jogos: RSSSF.
- Taipower e Tatung empataram em 27 pontos: título do Taipower no confronto direto (RSSSF: "[2 1 0 1 2-1 3]" e "[2 1 0 1 1-2 3]"; os dois ganharam um jogo, e o Taipower fez 2-1 no saldo).
- 1 data(s) do ogol a mais de um dia da da RSSSF (fica a da RSSSF).
- em 21 dos 21 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- 1 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia).
- Wikipédia (tabela): 7 iguais, 0 diferentes.
- ogol: 41 iguais, 1 diferentes.
- Diferenças: 2012-10-13 Ming Chuan University 0-3 Taipower (ogol 0-6, 2012-07-12).

### 2013

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o ogol de 2013 dá o mesmo nome e o mesmo código (Taichung City, 92662) ao Taichung City e ao Taipei City Dragons: os 14 jogos dos Dragons ficam sem a conferência do ogol (os outros 42 batem com a RSSSF).
- o ogol não tem 14 dos 56 jogos.
- 1 data(s) do ogol a mais de um dia da da RSSSF (fica a da RSSSF).
- em 28 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- Wikipédia (tabela): 8 iguais, 0 diferentes.
- ogol: 42 iguais, 0 diferentes.
- Wikipédia (matriz): 25 iguais, 0 diferentes.

### 2014

- Formato: primeira e segunda fases em turno único (8 clubes); o vencedor das duas é o campeão (sem a final); a classificação pela tabela somada.
- Jogos: RSSSF.
- National Urban League: o classificatório de maio (Air Source Utilities, Chiayi County, Royal Blues) fica fora; o Taipower ganhou as duas fases e foi campeão sem a final ("As Taipower won both stages, they automatically are champions").
- 8 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF).
- classificação: a tabela somada da RSSSF (as duas fases).
- Wikipédia (tabelas): 16 iguais, 0 diferentes.
- ogol: 56 iguais, 0 diferentes.
- Wikipédia (matriz): 56 iguais, 0 diferentes.

### 2015/16

- Formato: torneio de outono (2015) e de primavera (2016) em turno único (8 clubes); a classificação pela tabela somada.
- Jogos: RSSSF.
- National Urban League, de setembro de 2015 a abril de 2016: o classificatório (maio e agosto de 2015) fica fora; o Air Source Utilities (o Hang Yuan) e o Taichung City terminaram nos dois últimos lugares e foram ao classificatório de 2016.
- 19 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF).
- classificação: a tabela somada da RSSSF (as duas fases).
- Wikipédia (tabelas): 8 iguais, 0 diferentes.
- Wikipédia (matriz): 56 iguais, 0 diferentes.

### 2017

- Formato: fase regular em quatro turnos (8 clubes, 28 rodadas), final e disputa do 3º lugar em ida e volta.
- Jogos: RSSSF.
- a 1ª Taiwan Football Premier League, a "2016/17" da RSSSF (os jogos de janeiro a novembro de 2017; decisão do Guilherme de 23/12/2026: fica "2017", como a Wikipédia e a liga); o classificatório de julho e agosto de 2016 e a "Qualification Playoff" de janeiro de 2018 ficam fora; o Taichung City não se inscreveu; a final: Tatung campeão pelo gol fora (1-1 em Kaohsiung, 0-0 em Taipei); o Fujen University (o Hang Yuan) em 3º.
- a tabela da fase regular da Wikipédia dá 43 gols pró à Taiwan Sports University (a RSSSF, 46): os jogos da RSSSF somam 46 e os 114 do ogol batem com eles.
- em 25 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- o ogol não tem 2 dos 116 jogos.
- o calendário do transfermarkt confere 109 jogo(s) com o mesmo placar, todos com o mesmo mando.
- 3 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois a fase regular; os números são os da fase regular (sem o mata-mata).
- Wikipédia (tabelas): 7 iguais, 1 diferentes.
- ogol: 114 iguais, 0 diferentes.
- transfermarkt: 109 iguais, 3 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Fase regular, National Taiwan University of Sport: 13-6-9 46-36 x 13-6-9 43-36; 2017-09-13 Taipower 3-1 National Taiwan University of Sport (transfermarkt 2-1, 2017-09-13); 2017-07-22 Ming Chuan University 3-2 National Sports Training Center (transfermarkt 4-0, 2017-07-22); 2017-10-18 Hang Yuan 4-0 Tainan City (transfermarkt 0-1, 2017-10-18).

### 2018

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o NSTC não se apresentou na 14ª rodada (Royal Blues 5-0, "NSTC dns") e deixou a liga depois da temporada.
- o ogol não tem 1 dos 83 jogos.
- o calendário do transfermarkt confere 82 jogo(s) com o mesmo placar, todos com o mesmo mando.
- em 5 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- 3 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia).
- correção na página da RSSSF: o colchete da data da 21ª rodada fecha com chave ("[Sep 30}").
- Wikipédia (tabela): 8 iguais, 0 diferentes.
- ogol: 80 iguais, 2 diferentes.
- transfermarkt: 82 iguais, 1 diferentes.
- Diferenças: 2018-09-12 Taipower 3-0 Royal Blues (ogol 2-0, 2018-09-12); 2018-09-30 Tatung 1-1 Taipower (ogol 2-2, 2018-09-30); 2018-06-17 Tatung 2-0 Hang Yuan (transfermarkt 3-2, 2018-06-17).

### 2019

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- 10 data(s) do ogol a mais de um dia da da RSSSF (fica a da RSSSF).
- o calendário do transfermarkt confere 83 jogo(s) com o mesmo placar, todos com o mesmo mando.
- em 7 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- 1 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia).
- ogol: o ogol de 2019 chama de "Taichung City" (o código 92662, o do Taichung City de 2013 e 2014) o 8º clube, que a RSSSF chama de Taipei Red Lion (FC Taicheng renomeado): os 21 jogos casam com os do Taipei Red Lion (1-0 Ming Chuan em 14/04, 1-2 Taipower em 28/04...).
- Wikipédia (tabela): 8 iguais, 0 diferentes.
- ogol: 84 iguais, 0 diferentes.
- transfermarkt: 83 iguais, 1 diferentes.
- Diferenças: 2019-08-25 Tainan City 4-1 Tatung (transfermarkt 4-0, 2019-08-25).

### 2020

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o Taiwan Steel x Ming Chuan da 8ª rodada foi abandonado com 1-1 no fim do 1º tempo (14/06) e terminou em 29/07 com 3-2 (RSSSF); o ogol dá 4-2; fica a RSSSF, que fecha a tabela.
- 11 jogo(s) com o mando trocado no ogol (fica o da RSSSF).
- 6 data(s) do ogol a mais de um dia da da RSSSF (fica a da RSSSF).
- o calendário do transfermarkt confere 83 jogo(s) com o mesmo placar, 4 com o mando trocado (fica o da RSSSF).
- 11 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF).
- em 7 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- 3 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia).
- correção na página da RSSSF: a nota do jogo dado (Tatung 3-0 Hang Yuen, 5ª rodada) continua na coluna da direita das duas linhas de baixo ("2-2; Hang Yuen used too many foreign", "players]"): junta a nota na linha do jogo (o placar de campo, 2-2, fica no jogo).
- correção na página da RSSSF: a nota do jogo abandonado (Taiwan Steel x Ming Chuan, 8ª rodada, 14/06) continua na coluna da direita da linha de baixo ("due to rain; ..."): junta a nota na linha do jogo; o jogo terminou em 29/07 (3-2).
- autores dos gols e cartões das súmulas do transfermarkt em 83 de 83 jogos (267 gols, 216 cartões).
- Wikipédia (tabela): 8 iguais, 0 diferentes.
- ogol: 81 iguais, 2 diferentes.
- transfermarkt: 83 iguais, 0 diferentes.
- Wikipédia (matriz): 81 iguais, 1 diferentes.
- Diferenças: 2020-07-29 Tainan City 3-2 Ming Chuan University (ogol 4-2, 2020-04-12); 2020-09-20 Tainan City 5-2 Taipei Red Lions (ogol 3-2, 2020-04-26); 2020-09-27 Hang Yuan 0-1 Taichung Futuro (matriz da Wikipédia com o mando trocado, Taichung Futuro 0-0 Hang Yuan).
- Artilheiro: Ange Kouamé (Tatung), 20.

### 2021

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- 4 jogo(s) com o mando trocado no ogol (fica o da RSSSF).
- o ogol não tem 1 dos 56 jogos.
- o calendário do transfermarkt confere 56 jogo(s) com o mesmo placar, todos com o mesmo mando.
- em 8 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- 1 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia).
- autores dos gols e cartões das súmulas do transfermarkt em 56 de 56 jogos (152 gols, 142 cartões).
- Wikipédia (tabela): 8 iguais, 0 diferentes.
- ogol: 54 iguais, 1 diferentes.
- transfermarkt: 56 iguais, 0 diferentes.
- Diferenças: 2021-11-28 National Taiwan University of Sport 0-3 CPC Corporation (ogol 0-5, 2021-11-28).
- Artilheiro: Marc Fenelus (Tainan City), 11.

### 2022

- Formato: pontos corridos, 7 clubes.
- Jogos: RSSSF.
- o CPC desistiu antes do começo (RSSSF: "withdrew"): 7 clubes, cada um com 3 rodadas de folga.
- o calendário do transfermarkt confere 63 jogo(s) com o mesmo placar, todos com o mesmo mando.
- 1 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF).
- em 3 dos 21 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- 2 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia).
- autores dos gols e cartões das súmulas do transfermarkt em 63 de 63 jogos (200 gols, 183 cartões).
- Wikipédia (tabela): 7 iguais, 0 diferentes.
- ogol: 63 iguais, 0 diferentes.
- transfermarkt: 63 iguais, 0 diferentes.
- Wikipédia (matriz): 60 iguais, 2 diferentes.
- Diferenças: 2022-08-21 Tainan City 2-2 AC Taipei (matriz da Wikipédia 0-0); 2022-08-21 Taichung Futuro 0-0 Taipower (matriz da Wikipédia 2-2).
- Artilheiro: Marc Fenelus (Tainan City), 19.

### 2023

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o ogol troca o mando de 15 jogos (quase todos das rodadas 15 a 21) sem trocar o placar, o que troca o vencedor ("Tainan City 0-3 Taipower" no lugar de Taipower 0-3 Tainan City, em 26/11), e copia no Taichung Futuro x Taipei Tianlong da 10ª rodada o placar do jogo da 17ª; fica a RSSSF, que fecha a tabela; não há artigo da temporada na Wikipédia, mas o calendário do transfermarkt desempata: dá os 84 jogos com o placar e o mando da RSSSF (pendência de 30/12/2026).
- 24 jogo(s) com o mando trocado no ogol (fica o da RSSSF).
- o ogol não tem 1 dos 84 jogos.
- o calendário do transfermarkt confere 84 jogo(s) com o mesmo placar, 2 com o mando trocado (fica o da RSSSF).
- em 13 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- 15 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela.
- autores dos gols e cartões das súmulas do transfermarkt em 84 de 84 jogos (245 gols, 183 cartões).
- ogol: 68 iguais, 15 diferentes.
- transfermarkt: 84 iguais, 0 diferentes.
- Diferenças: 2023-05-28 Taichung Futuro 6-2 Taipei Elite (ogol com o mando trocado, Taipei Elite 2-1 Taichung Futuro, 2023-05-28); 2023-05-31 Ming Chuan University 2-1 Taipei Elite (ogol com o mando trocado, Taipei Elite 0-1 Ming Chuan University, 2023-05-31); 2023-10-28 Taipower 3-1 Taipei Elite (ogol com o mando trocado, Taipei Elite 3-1 Taipower, 2023-10-28); 2023-10-29 Taichung Futuro 0-3 Tatung (ogol com o mando trocado, Tatung 0-3 Taichung Futuro, 2023-10-29); 2023-10-29 Tainan City 5-0 Hang Yuan (ogol com o mando trocado, Hang Yuan 5-0 Tainan City, 2023-10-29); 2023-11-01 Taichung Futuro 2-5 Taipower (ogol com o mando trocado, Taipower 2-5 Taichung Futuro, 2023-11-01); 2023-11-01 Taipei Elite 0-3 Hang Yuan (ogol com o mando trocado, Hang Yuan 0-3 Taipei Elite, 2023-11-01); 2023-11-05 Tainan City 2-1 Tatung (ogol com o mando trocado, Tatung 2-1 Tainan City, 2023-11-05); 2023-11-05 Ming Chuan University 0-3 Taipower (ogol com o mando trocado, Taipower 0-3 Ming Chuan University, 2023-11-05); 2023-11-26 Taichung Futuro 2-0 Hang Yuan (ogol com o mando trocado, Hang Yuan 2-0 Taichung Futuro, 2023-11-26); 2023-11-26 Taipower 0-3 Tainan City (ogol com o mando trocado, Tainan City 0-3 Taipower, 2023-11-26); 2023-12-02 Tatung 3-1 Hang Yuan (ogol com o mando trocado, Hang Yuan 3-1 Tatung, 2023-12-02); 2023-12-03 Tainan City 4-1 Taipei Elite (ogol com o mando trocado, Taipei Elite 4-1 Tainan City, 2023-12-03); 2023-12-06 Taipower 1-0 Tatung (ogol com o mando trocado, Tatung 1-0 Taipower, 2023-12-06); 2023-12-10 Taipower 3-1 Hang Yuan (ogol com o mando trocado, Hang Yuan 3-1 Taipower, 2023-12-10).
- Artilheiro: Wei-Chieh Huang (AC Taipei), 13.

### 2024

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o calendário do transfermarkt confere 84 jogo(s) com o mesmo placar, todos com o mesmo mando.
- em 2 dos 28 pares a RSSSF põe o mesmo clube na frente em mais da metade dos jogos (o mando é a ordem da lista dela; nas temporadas de sede fixa por rodada não há mando de verdade).
- 5 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia).
- autores dos gols e cartões das súmulas do transfermarkt em 83 de 84 jogos (266 gols, 264 cartões); 1 jogo(s) sem súmula que feche com o placar.
- Wikipédia (tabela): 8 iguais, 0 diferentes.
- ogol: 82 iguais, 2 diferentes.
- transfermarkt: 84 iguais, 0 diferentes.
- Wikipédia (matriz): 81 iguais, 3 diferentes.
- Diferenças: 2024-04-14 Hang Yuan 0-0 Taipei Vikings (ogol 0-1, 2024-04-14); 2024-05-05 Tatung 2-0 AC Taipei (ogol 0-0, 2024-05-05); 2024-10-16 Tainan City 4-0 AC Taipei (matriz da Wikipédia 1-0); 2024-10-16 Taipei Vikings 2-3 Ming Chuan University (matriz da Wikipédia 0-2); 2024-10-24 Tatung 0-0 Taichung Futuro (matriz da Wikipédia 1-2).
- Artilheiro: Mauricio Cortés (Tainan City), 13.

### 2025/26

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- 2 jogo(s) com o mando trocado no ogol (fica o da RSSSF).
- o ogol não tem 2 dos 84 jogos.
- o calendário do transfermarkt confere 84 jogo(s) com o mesmo placar, 1 com o mando trocado (fica o da RSSSF).
- 1 jogo(s) com o mando trocado na matriz da Wikipédia (fica o da RSSSF).
- 3 placar(es) diferente(s) em outra fonte (ogol ou Wikipédia): fica o da RSSSF, cujos jogos fecham a tabela final dela (igual à da Wikipédia).
- autores dos gols e cartões das súmulas do transfermarkt em 84 de 84 jogos (238 gols, 289 cartões).
- Wikipédia (tabela): 8 iguais, 0 diferentes.
- ogol: 80 iguais, 2 diferentes.
- transfermarkt: 84 iguais, 0 diferentes.
- Wikipédia (matriz): 67 iguais, 1 diferentes.
- Diferenças: 2026-03-15 Taichung Futuro 0-1 Tainan City (ogol 1-2, 2026-04-12); 2025-09-28 Hang Yuan 2-1 Tatung (ogol 1-2, 2025-11-02); 2026-05-17 Hang Yuan 0-0 Tainan City (matriz da Wikipédia 1-1).
- Artilheiro: Tae-won Kang (Hang Yuan), 12.
