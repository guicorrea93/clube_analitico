# Campeonato de Sint Maarten (liga do lado holandês de São Martinho, 1ª divisão) — coleta de dados

Gerado por `python coleta/sxm-1/importar.py`. Pacote em `data/coleta/sxm-1/pacote/`.

**Edições:** 15, uma por título, como a lista de campeões da RSSSF (`stmaartenchamp.html`, 14 títulos de 1975/76 a 2025/26; 2002 e 2005 com "(?)"), e a SMSF League de 2001, disputada, com o campeão desconhecido. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A). Ficam de fora os anos "not known" sem página (1977 a 2000, 2003-04, 2008-10), os "not played" (2011 a 2014, 2017/18 e 2019/20), as copas (Firgos-beker 1976, SXMFF Cup 2018, League Cup 2021 a 2023, Super Cup 2021 a 2024), o torneio de empresas de 2014, o torneio misto Saint Martin/Sint Maarten de 2001 e os torneios da ilha inteira (Division Excellence 2011/12 e 2012/13, SXM Elite Championship 2022/23).

**Edições sem jogos (7) e com parte dos jogos (3):** 2001 (só os participantes, sem campeão), 2002, 2005, 2005/06, 2006/07 e 2015 só com o campeão (2005/06 também com o vice da final da página); 2025/26 só com as tabelas; 1975/76 (3 jogos e as tabelas só com os pontos), 2018/19 (parte da fase regular e o playoff) e 2022/23 (rodadas 1 a 9) com parte dos jogos. As 5 edições com todos os jogos (2016/17, 2020/21, 2021/22, 2023/24 e 2024/25) fecham com as tabelas da página.

**Fonte:** RSSSF (`data/coleta/sxm-1/rsssf/`). A ESPN não cobre a liga; o ogol só para os escudos.

**Clubes:** nomes e identidades no começo de `coleta/sxm-1/clubes_sxm.py` (C&D = C&D Connection, e D&P Connection é outro clube; Hot Spurs (Sint Maarten) = Hottspurs = Hott Spurs = "Veendam/Hot Spurs A" de 2018/19; Veendam = "Veendam/Hot Spurs B"; United Super Stars = United Superstars; 758 Boyz = 758 Boys; o Flamingo de 1975/76 é de Saint-Martin, o lado francês da ilha, com o país SMN).

**Pontos:** 2 por vitória em 1975/76, 3 de 2016/17 em diante (pelas tabelas da página).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1975/76 | 6 | 3 (3) | 12 | 0 | 0 / 0 | PSV (Sint Maarten) | RSSSF (stmaarten76, tabela parcial) |
| 2001 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 2002 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Victory Boys (Sint Maarten) | lista de campeões da RSSSF (stmaartenchamp.html) |
| 2005 | 0 | 0 (0) | 0 | 0 | 0 / 0 | C&D Connection | lista de campeões da RSSSF (stmaartenchamp.html) |
| 2005/06 | 0 | 0 (0) | 0 | 0 | 0 / 0 | C&D Connection | lista de campeões da RSSSF (stmaartenchamp.html) |
| 2006/07 | 0 | 0 (0) | 0 | 0 | 0 / 0 | D&P Connection | lista de campeões da RSSSF (stmaartenchamp.html) |
| 2015 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Flames United | lista de campeões da RSSSF (stmaartenchamp.html) |
| 2016/17 | 9 | 72 (72) | 297 | 0 | 1 / 0 | Reggae Lions | RSSSF (stmaarten2017) |
| 2018/19 | 11 | 51 (51) | 176 | 1 | 0 / 0 | C&D Connection | RSSSF (stmaarten2019) |
| 2020/21 | 10 | 90 (90) | 518 | 0 | 1 / 0 | Flames United | RSSSF (stmaarten2021) |
| 2021/22 | 7 | 42 (42) | 192 | 0 | 1 / 0 | SCSA Eagles | RSSSF (stmaarten2022) |
| 2022/23 | 4 | 18 (18) | 42 | 0 | 0 / 0 | SCSA Eagles | RSSSF (stmaarten2023) |
| 2023/24 | 4 | 24 (24) | 140 | 0 | 1 / 0 | SCSA Eagles | RSSSF (stmaarten2024) |
| 2024/25 | 6 | 45 (45) | 214 | 0 | 1 / 0 | SCSA Eagles | RSSSF (stmaarten2025) |
| 2025/26 | 7 | 0 (0) | 0 | 0 | 0 / 0 | SCSA Eagles | RSSSF (stmaarten2026) |

## Conferência e correções, edição a edição

### 1975/76

- a primeira liga oficial de Sint Maarten (fonte da página: o Amigoe di Curaçao); a página tem só os 3 jogos de uma rodada (24 e 25 de janeiro de 1976; o A.R.C. folgou), uma tabela de 14 de fevereiro e a "Reported Final Table" de 24 de fevereiro, as duas só com os jogos e os pontos: a classificação é a de 24 de fevereiro
- a NB da página: a soma dos pontos da tabela final tem 2 a menos do que os jogos dariam (talvez um jogo não disputado ou dado como derrota para os dois)
- o Flamingo era um clube de Saint-Martin, o lado francês da ilha (país SMN); o A.R.C. (Antillian Racing Club) e o Shell tinham jogado a liga de Saint-Martin em 1970; a Firgos-beker de 1976, na mesma página, é a copa e fica de fora

### 2001

- campeão desconhecido (lista da RSSSF: "not known"): a edição fica sem campeão, sem vice e sem classificação; a SMSF League foi disputada por 7 clubes (a página: Victory Boys, United Warlords, Liberation Stars, Haitian United, Lucian United, Rebels e Organized Youth)
- a tabela da página (Sporting Club, ASC St-Louis, United Warlords e Victory Boys) é do "Club Tournament Saint Martin/Sint Maarten", um torneio misto com clubes do lado francês, e fica de fora
- só os participantes (a página da temporada, stmaarten01, traz os 7 clubes da SMSF League: Victory Boys, United Warlords, Liberation Stars, Haitian United, Lucian United, Rebels e Organized Youth); a tabela da página é de um torneio misto Saint Martin/Sint Maarten e fica de fora

### 2002

- a lista dá o Victory Boys com "(?)" (título não confirmado); a página da "Unity Champions League 2002" (stmaarten02, achada por sondagem: nenhuma página liga para ela) diz "Champions: Victory Boys" e traz um jogo sem placar (C&D FC Connection x Flames United SC, com a data "Feb 29", que não existe em 2002), que fica de fora
- o Victory Boys de Sint Maarten não é o de Curaçao (cuw-1)
- só o campeão (lista da RSSSF, com "(?)"; a página da temporada, stmaarten02, que nenhuma página liga, traz o campeão e um jogo sem placar da "Unity Champions League 2002")

### 2005

- a lista dá o C&D com "(?)" e dá de novo o C&D em 2005/06: pode ser o mesmo título contado duas vezes (a RSSSF não tem página de 2005); as duas edições ficam, como na lista, até uma 3ª fonte decidir
- só o campeão (lista da RSSSF, com "(?)"): a RSSSF não tem página desta temporada

### 2005/06

- a página tem só a final (25 de fevereiro): C&D x NAGICO (National General Insurance Corporation), empate sem placar ("drw") e 3-1 nos pênaltis; a edição fica só com o campeão e o vice (o NAGICO), sem o jogo da final; a nota da página: o FC Para Boys ficou em 3º (e foi o campeão da copa)
- só o campeão e o vice (a página da temporada, stmaarten06, traz só a final, C&D x NAGICO, empatada sem placar e decidida nos pênaltis, 3-1)

### 2006/07

- a página tem só os 8 participantes e o campeão (D&P Connection FC, de Philipsburg; não é o C&D Connection)
- o Jah Rebels de 2006/07 pode ser o campeão de Saint-Martin de 1997/98 (smn-1): a página não diz
- só o campeão (a página da temporada, stmaarten07, traz só os 8 participantes: D&P Connection, Haitian United, Jah Rebels, Liberation Stars, Lucian United, Organized Youth, United Warlords e Victory Boys)

### 2015

- o campeão da lista (Flames United SC) não tem página na RSSSF; no ogol a edição é a "2014/15"
- só o campeão (lista da RSSSF): a RSSSF não tem página desta temporada (a stmaarten2014 é um torneio de empresas)

### 2016/17

- os 72 jogos (9 clubes em dois turnos) fecham com a tabela final da página; a NB da página: a SMSA dá outros gols para o Reggae Lions (45-16), o Flames United (43-17), o C&D Connection (33-25), o Funmakers (51-29) e o Young Strikers (32-25): fica a tabela da RSSSF, que fecha com os jogos
- a tabela final aparece duas vezes na página (no começo e no fim) e conta uma vez; a "Halfway Table" é parcial

### 2018/19

- a página tem só parte dos jogos da fase regular ("Available results and fixtures"): muitos só com o vencedor ("bt"/"lt", vitória sem placar conhecido), os empates sem placar ("drw") entram como empate sem placar conhecido, "ppd" e os jogos sem resultado também; a classificação da fase regular ("Final Standings") vem sem os gols
- o Funmakers desistiu depois de 5 jogos e os resultados dele foram anulados (fora da tabela); o jogo que sobrou entre os dois times da parceria Veendam/Hot Spurs (A, "aka Hot Spurs", e B, "aka Veendam") foi anulado ("declared void due to irrelevance"), por isso os dois têm 17 jogos
- o título saiu do playoff dos 4 primeiros (semifinais só com o vencedor, a disputa do 3º lugar e a final C&D Connection 1-0 Soualiga, 29 de junho): a classificação vai pela fase alcançada (o campeão, o vice da final, o vencedor da disputa do 3º lugar) e, abaixo, pela tabela da fase regular, em que o Soualiga e o C&D terminaram empatados em 40 pontos
- a tabela dá 29 pontos ao Young Strikers (8 vitórias, 4 empates e 6 derrotas dão 28): fica como a página, com o ajuste de 1 ponto, sem explicação na página
- as tabelas de 11 de fevereiro, 4 de março e a sem data (com a nota "missing goals one match between Mar 4 and 15") são do meio do campeonato e não têm com o que ser conferidas
- corrigido — Funmakers (Sint Maarten) x United Super Stars (None): o Funmakers desistiu e os resultados dele foram anulados ("[by 3 goals; later annulled]")
- vitória do mandante sem placar conhecido — C&D Connection Hot Spurs (Sint Maarten) (2018-11-03)
- anulado — Funmakers (Sint Maarten) United Super Stars (s/d)
- empate sem placar conhecido — Young Strikers Soualiga (s/d)
- anulado — C&D Connection 6-0 Funmakers (Sint Maarten) (2018-11-25): later annulled
- vitória do mandante sem placar conhecido — 758 Boyz Veendam (Sint Maarten) (s/d)
- vitória do visitante sem placar conhecido — Oualichi Young Strikers (2018-12-09)
- vitória do visitante sem placar conhecido — Oualichi Flames United (2018-12-15)
- vitória do mandante sem placar conhecido — C&D Connection Oualichi (2018-12-22)
- vitória do visitante sem placar conhecido — Veendam (Sint Maarten) C&D Connection (2019-02-02)
- vitória do visitante sem placar conhecido — C&D Connection Flames United (2019-03-10)
- vitória do mandante sem placar conhecido — United Super Stars Veendam (Sint Maarten) (s/d)
- vitória do mandante sem placar conhecido — Soualiga Flames United (2019-06-22)
- vitória do mandante sem placar conhecido — C&D Connection 758 Boyz (2019-06-22)

### 2020/21

- os 90 jogos fecham com a tabela final; o Reggae Lions desistiu no 2º turno e os jogos que faltavam foram dados por 0-3 aos adversários ("awarded"); quatro jogos de campo tiveram o placar trocado pelo placar dado (Soualiga 9-0 Hottspurs e Reggae Lions 3-0 Hottspurs, dados ao Hottspurs por 0-3; Reggae Lions 5-3 Belvedere, dado ao Belvedere; SXM Crew 7-2 Reggae Lions, que ficou 3-0): a tabela conta o placar dado e o de campo fica na observação do jogo
- a League Cup e a Super Cup de 2021, na mesma página, ficam de fora
- decidido fora de campo — Soualiga Hot Spurs (Sint Maarten) (2020-10-24): awarded 0-3; originally 9-0
- decidido fora de campo — Reggae Lions Hot Spurs (Sint Maarten) (2021-01-16): awarded 0-3; originally 3-0
- decidido fora de campo — SXM Crew Reggae Lions (2021-01-23): awarded 3-0; originally 7-2
- decidido fora de campo — Reggae Lions Belvedere (Sint Maarten) (2021-01-31): awarded 0-3; originally 5-3
- decidido fora de campo — SCSA Eagles Reggae Lions (2021-02-06): awarded 3-0
- decidido fora de campo — Reggae Lions United Super Stars (2021-02-13): awarded 0-3
- decidido fora de campo — 758 Boyz Reggae Lions (2021-02-19): awarded 3-0
- decidido fora de campo — Reggae Lions Flames United (2021-02-26): awarded 0-3
- decidido fora de campo — Soualiga Reggae Lions (2021-03-05): awarded 3-0
- decidido fora de campo — Reggae Lions C&D Connection (2021-03-12): awarded 0-3

### 2021/22

- o Reggae Lions foi excluído da liga depois de não ter time para o 1º jogo (C&D Connection n/p Reggae Lions): o jogo, não disputado, fica de fora, e os 42 jogos dos 7 clubes fecham com a tabela final
- a rodada 8 foi adiada e jogada no meio da semana depois das rodadas 9 a 11 (a página a põe depois da 9)
- corrigido — C&D Connection x Reggae Lions (2021-11-07): não disputado ("Reggae Lions could not field a team"); o Reggae Lions foi excluído da liga e não está na tabela

### 2022/23

- só 4 clubes (o C&D Connection e o Flames United desistiram antes do começo); a página tem as rodadas 1 a 9 (as 3 e 5 a 8 só com o vencedor, "bt"/"lt"; o empate sem placar 758 Boyz x SCSA Eagles da rodada 6 fica de fora) e, das rodadas 10 a 12, só um resultado (Hott Spurs 1-7 SCSA Eagles); a classificação é a tabela de 11 de fevereiro (9 rodadas) e o campeão é o da página ("Champions: SCSA Eagles")
- a "Reported Table" da rodada 6 tem a nota "total goal difference -1" (erro da fonte da página)
- vitória do mandante sem placar conhecido — SCSA Eagles Hot Spurs (Sint Maarten) (2022-11-26)
- vitória do mandante sem placar conhecido — 758 Boyz Belvedere (Sint Maarten) (2022-11-26)
- vitória do mandante sem placar conhecido — 758 Boyz Hot Spurs (Sint Maarten) (2022-12-03)
- vitória do mandante sem placar conhecido — SCSA Eagles Belvedere (Sint Maarten) (2022-12-03)
- vitória do visitante sem placar conhecido — Belvedere (Sint Maarten) Hot Spurs (Sint Maarten) (2022-12-17)
- vitória do mandante sem placar conhecido — Hot Spurs (Sint Maarten) Belvedere (Sint Maarten) (s/d)
- vitória do mandante sem placar conhecido — SCSA Eagles 758 Boyz (2023-01-14)
- vitória do visitante sem placar conhecido — Belvedere (Sint Maarten) SCSA Eagles (2023-01-28)
- vitória do visitante sem placar conhecido — Hot Spurs (Sint Maarten) 758 Boyz (2023-01-28)

### 2023/24

- sem ocorrências

### 2024/25

- sem ocorrências

### 2025/26

- a página não tem os jogos: só a tabela de 14 de abril (7 clubes) e a "Top Final Table" com os 2 primeiros (18 jogos, sem os gols); a classificação é a "Top Final Table" e, abaixo, os outros clubes na ordem da tabela de 14 de abril
- só as tabelas: a página da RSSSF não tem os jogos

