# Campeonato de Sint Maarten (`sxm-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/sxm-1/pacote/`, do código `coleta/sxm-1/` e do relatório `docs/coleta/sxm-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 15, de 1975/76 a 2025/26; 7 sem jogos.
- **Jogos:** 345 (323 com placar); **gols:** 1591; **gols com autor:** 1 (0%); **cartões:** 0.
- **Clubes:** 24; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 14 edições; **tabelas publicadas guardadas para conferência:** 97 linhas.
- **No banco:** ainda não; **último commit do pacote:** 81bd364e3.
- **Observação da competição:** Liga do lado holandês de São Martinho (S.M.S.A., depois SXMFF) de 1975/76 a 2025/26, uma edição por título da lista de campeões da RSSSF (14 títulos; 2002 e 2005 com "(?)"), mais a SMSF League de 2001, disputada, com o campeão desconhecido. Muitos anos sem campeão conhecido (1977 a 2000, 2003-04, 2008-10) ou sem liga (2011 a 2014, 2017/18 e 2019/20) ficam de fora. Até 2015 quase só o campeão; de 2016/17 em diante os jogos das páginas da RSSSF (2018/19 e 2022/23 com parte dos jogos, 2025/26 só com as tabelas). Copas e os torneios da ilha inteira (Division Excellence, SXM Elite) ficam de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Sint Maarten (sxm-1, lado holandês de São Martinho), uma por título, como na lista de campeões
da RSSSF (tabless/stmaartenchamp.html). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): os 14 títulos da lista, de
1975/76 a 2025/26 (2002 e 2005 com "(?)"), e a SMSF League de 2001 (disputada, com o campeão desconhecido), 15 edições:

- 1975/76: a primeira liga oficial (a S.M.S.A. foi fundada em 1985); a página tem 3 jogos e as tabelas só com os pontos;
- 2001 a 2006/07: páginas só com os participantes, um jogo sem placar ou a final sem placar; 2005 sem página;
- 2015 (sem página) a 2025/26: a liga da SMSA/SXMFF ("SMSA Senior League", "SXMFF League", "Sint Maarten Premier League");
- ficam de fora os anos "not known" sem página e os "not played" (2011 a 2014, 2017/18 e 2019/20), as copas (Firgos-beker
  1976, SXMFF Cup 2018, League Cup 2021 a 2023, Super Cup 2021 a 2024), o torneio de empresas de 2014, o torneio misto
  Saint Martin/Sint Maarten de 2001 e os torneios da ilha inteira (Division Excellence 2011/12 e 2012/13, SXM Elite 2022/23).
```

**Edições:** 15, uma por título, como a lista de campeões da RSSSF (`stmaartenchamp.html`, 14 títulos de 1975/76 a 2025/26; 2002 e 2005 com "(?)"), e a SMSF League de 2001, disputada, com o campeão desconhecido. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A). Ficam de fora os anos "not known" sem página (1977 a 2000, 2003-04, 2008-10), os "not played" (2011 a 2014, 2017/18 e 2019/20), as copas (Firgos-beker 1976, SXMFF Cup 2018, League Cup 2021 a 2023, Super Cup 2021 a 2024), o torneio de empresas de 2014, o torneio misto Saint Martin/Sint Maarten de 2001 e os torneios da ilha inteira (Division Excellence 2011/12 e 2012/13, SXM Elite Championship 2022/23).

**Clubes:** nomes e identidades no começo de `coleta/sxm-1/clubes_sxm.py` (C&D = C&D Connection, e D&P Connection é outro clube; Hot Spurs (Sint Maarten) = Hottspurs = Hott Spurs = "Veendam/Hot Spurs A" de 2018/19; Veendam = "Veendam/Hot Spurs B"; United Super Stars = United Superstars; 758 Boyz = 758 Boys; o Flamingo de 1975/76 é de Saint-Martin, o lado francês da ilha, com o país SMN).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 5.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (10): 1975/76, 2001, 2002, 2005, 2005/06, 2006/07, 2015, 2018/19, 2022/23, 2025/26.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 3): 1975/76, 2018/19, 2022/23.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 1 | 3 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 5 | 0 | — | — | — | — | — | — | — | — |
| 2010s | 3 | 123 | 89% | 0% | 38% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 219 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1975/76: 6 clubes
- 2001 a 2015: 0 clubes
- 2016/17: 9 clubes
- 2018/19: 11 clubes
- 2020/21: 10 clubes
- 2021/22: 7 clubes
- 2022/23 a 2023/24: 4 clubes
- 2024/25: 6 clubes
- 2025/26: 7 clubes

**Pontos por vitória:**

- 1975/76: 2
- 2001 a 2025/26: 3

**Nome oficial:**

- 1975/76 a 2025/26: Campeonato de Sint Maarten <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1975/76: jogos incompletos; pontos corridos
- 2001 a 2005: só o campeão
- 2005/06: só o campeão e o vice
- 2006/07 a 2015: só o campeão
- 2016/17: pontos corridos
- 2018/19: jogos incompletos; pontos corridos + mata-mata
- 2020/21 a 2021/22: pontos corridos
- 2022/23: jogos incompletos; pontos corridos
- 2023/24 a 2024/25: pontos corridos
- 2025/26: sem jogos (só a tabela final)

**Fases e grupos de cada edição com mais de uma fase:**

- 2018/19: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 9 edições
- lista de campeões da RSSSF: 5 edições

**Observações das edições:**

- 1975/76: jogos incompletos: a página tem só os 3 jogos de uma rodada (24 e 25 de janeiro de 1976) e as tabelas só com os pontos
- 2001: só os participantes (a página da temporada, stmaarten01, traz os 7 clubes da SMSF League: Victory Boys, United Warlords, Liberation Stars, Haitian United, Lucian United, Rebels e Organized Youth); a tabela da página é de um torneio misto Saint Martin/Sint Maarten e fica de fora; campeão desconhecido (lista da RSSSF: "not known"); a SMSF League foi disputada (a página traz os 7 participantes)
- 2002: só o campeão (lista da RSSSF, com "(?)"; a página da temporada, stmaarten02, que nenhuma página liga, traz o campeão e um jogo sem placar da "Unity Champions League 2002")
- 2005: só o campeão (lista da RSSSF, com "(?)"): a RSSSF não tem página desta temporada
- 2005/06: só o campeão e o vice (a página da temporada, stmaarten06, traz só a final, C&D x NAGICO, empatada sem placar e decidida nos pênaltis, 3-1)
- 2006/07: só o campeão (a página da temporada, stmaarten07, traz só os 8 participantes: D&P Connection, Haitian United, Jah Rebels, Liberation Stars, Lucian United, Organized Youth, United Warlords e Victory Boys)
- 2015: só o campeão (lista da RSSSF): a RSSSF não tem página desta temporada (a stmaarten2014 é um torneio de empresas)
- 2018/19: jogos incompletos: a página tem só parte dos jogos da fase regular ("Available results and fixtures", muitos só com o vencedor) e o playoff
- 2022/23: jogos incompletos: a página tem só as rodadas 1 a 9 (parte só com o vencedor) e uma tabela de 11 de fevereiro; as rodadas 10 a 12 vêm sem resultado
- 2025/26: só as tabelas: a página da RSSSF não tem os jogos

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- SCSA Eagles: 5
- C&D Connection: 3
- Flames United: 2
- PSV (Sint Maarten): 1
- Victory Boys (Sint Maarten): 1
- D&P Connection: 1
- Reggae Lions: 1
- Sem campeão: 2001

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1975/76 | PSV (Sint Maarten) | S.A.S. |
| 2001 | — | — |
| 2002 | Victory Boys (Sint Maarten) | — |
| 2005 | C&D Connection | — |
| 2005/06 | C&D Connection | NAGICO |
| 2006/07 | D&P Connection | — |
| 2015 | Flames United | — |
| 2016/17 | Reggae Lions | Flames United |
| 2018/19 | C&D Connection | Soualiga |
| 2020/21 | Flames United | SCSA Eagles |
| 2021/22 | SCSA Eagles | C&D Connection |
| 2022/23 | SCSA Eagles | 758 Boyz |
| 2023/24 | SCSA Eagles | Belvedere (Sint Maarten) |
| 2024/25 | SCSA Eagles | United Super Stars |
| 2025/26 | SCSA Eagles | 758 Boyz |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2018/19: Young Strikers +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sxm-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 8)

- **stmaarten76 · 19:** «[Jan 24,25, 1976]» → «[date unknown]»: rodada em dois dias (24 e 25 de janeiro de 1976): o dia de cada jogo não é conhecido
- **stmaarten76 · 22:** «Flamingo        4-3 Ennia» → «Flamingo        4-3 Ennia  [this match earned a special note as it was the first time since weeks that a match was led by a referee AND two linesmen; the three apparently had several disagreements]»: a nota inteira na linha do jogo (era lida como os autores dos gols)
- **stmaarten76 · 23:** «[this match earned a special note as it was the first time» → «»: a nota vai para a linha do jogo
- **stmaarten76 · 24:** «since weeks that a match was led by a referee AND two» → «»: a nota vai para a linha do jogo
- **stmaarten76 · 25:** «linesmen; the three apparently had several disagreements]» → «»: a nota vai para a linha do jogo
- **stmaarten2019 · 48:** «[Nov 4; apparently postponed and played sometime in Dec]» → «[date unknown]»: o jogo de 4/11 foi adiado e jogado "sometime in Dec": data desconhecida
- **stmaarten2019 · 160:** «[Apr 6,7]» → «[date unknown]»: rodada em dois dias (6 e 7 de abril): o dia de cada jogo não é conhecido
- **stmaarten2019 · 189:** «[May 4,5]» → «[date unknown]»: rodada em dois dias (4 e 5 de maio): o dia de cada jogo não é conhecido

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **2018/19 · stmaarten2019:49:** [anulado] o Funmakers desistiu e os resultados dele foram anulados ("[by 3 goals; later annulled]")
- **2021/22 · stmaarten2022:37:** [descartado] não disputado ("Reggae Lions could not field a team"); o Reggae Lions foi excluído da liga e não está na tabela

### Divergências entre fontes já explicadas (`EXPLICACOES`, 26)

- **1975/76:** a primeira liga oficial de Sint Maarten (fonte da página: o Amigoe di Curaçao); a página tem só os 3 jogos de uma rodada (24 e 25 de janeiro de 1976; o A.R.C. folgou), uma tabela de 14 de fevereiro e a "Reported Final Table" de 24 de fevereiro, as duas só com os jogos e os pontos: a classificação é a de 24 de fevereiro
- **1975/76:** a NB da página: a soma dos pontos da tabela final tem 2 a menos do que os jogos dariam (talvez um jogo não disputado ou dado como derrota para os dois)
- **1975/76:** o Flamingo era um clube de Saint-Martin, o lado francês da ilha (país SMN); o A.R.C. (Antillian Racing Club) e o Shell tinham jogado a liga de Saint-Martin em 1970; a Firgos-beker de 1976, na mesma página, é a copa e fica de fora
- **2001:** campeão desconhecido (lista da RSSSF: "not known"): a edição fica sem campeão, sem vice e sem classificação; a SMSF League foi disputada por 7 clubes (a página: Victory Boys, United Warlords, Liberation Stars, Haitian United, Lucian United, Rebels e Organized Youth)
- **2001:** a tabela da página (Sporting Club, ASC St-Louis, United Warlords e Victory Boys) é do "Club Tournament Saint Martin/Sint Maarten", um torneio misto com clubes do lado francês, e fica de fora
- **2002:** a lista dá o Victory Boys com "(?)" (título não confirmado); a página da "Unity Champions League 2002" (stmaarten02, achada por sondagem: nenhuma página liga para ela) diz "Champions: Victory Boys" e traz um jogo sem placar (C&D FC Connection x Flames United SC, com a data "Feb 29", que não existe em 2002), que fica de fora
- **2002:** o Victory Boys de Sint Maarten não é o de Curaçao (cuw-1)
- **2005:** a lista dá o C&D com "(?)" e dá de novo o C&D em 2005/06: pode ser o mesmo título contado duas vezes (a RSSSF não tem página de 2005); as duas edições ficam, como na lista, até uma 3ª fonte decidir
- **2005/06:** a página tem só a final (25 de fevereiro): C&D x NAGICO (National General Insurance Corporation), empate sem placar ("drw") e 3-1 nos pênaltis; a edição fica só com o campeão e o vice (o NAGICO), sem o jogo da final; a nota da página: o FC Para Boys ficou em 3º (e foi o campeão da copa)
- **2006/07:** a página tem só os 8 participantes e o campeão (D&P Connection FC, de Philipsburg; não é o C&D Connection)
- **2006/07:** o Jah Rebels de 2006/07 pode ser o campeão de Saint-Martin de 1997/98 (smn-1): a página não diz
- **2015:** o campeão da lista (Flames United SC) não tem página na RSSSF; no ogol a edição é a "2014/15"
- **2016/17:** os 72 jogos (9 clubes em dois turnos) fecham com a tabela final da página; a NB da página: a SMSA dá outros gols para o Reggae Lions (45-16), o Flames United (43-17), o C&D Connection (33-25), o Funmakers (51-29) e o Young Strikers (32-25): fica a tabela da RSSSF, que fecha com os jogos
- **2016/17:** a tabela final aparece duas vezes na página (no começo e no fim) e conta uma vez; a "Halfway Table" é parcial
- **2018/19:** a página tem só parte dos jogos da fase regular ("Available results and fixtures"): muitos só com o vencedor ("bt"/"lt", vitória sem placar conhecido), os empates sem placar ("drw") entram como empate sem placar conhecido, "ppd" e os jogos sem resultado também; a classificação da fase regular ("Final Standings") vem sem os gols
- **2018/19:** o Funmakers desistiu depois de 5 jogos e os resultados dele foram anulados (fora da tabela); o jogo que sobrou entre os dois times da parceria Veendam/Hot Spurs (A, "aka Hot Spurs", e B, "aka Veendam") foi anulado ("declared void due to irrelevance"), por isso os dois têm 17 jogos
- **2018/19:** o título saiu do playoff dos 4 primeiros (semifinais só com o vencedor, a disputa do 3º lugar e a final C&D Connection 1-0 Soualiga, 29 de junho): a classificação vai pela fase alcançada (o campeão, o vice da final, o vencedor da disputa do 3º lugar) e, abaixo, pela tabela da fase regular, em que o Soualiga e o C&D terminaram empatados em 40 pontos
- **2018/19:** a tabela dá 29 pontos ao Young Strikers (8 vitórias, 4 empates e 6 derrotas dão 28): fica como a página, com o ajuste de 1 ponto, sem explicação na página
- **2018/19:** as tabelas de 11 de fevereiro, 4 de março e a sem data (com a nota "missing goals one match between Mar 4 and 15") são do meio do campeonato e não têm com o que ser conferidas
- **2020/21:** os 90 jogos fecham com a tabela final; o Reggae Lions desistiu no 2º turno e os jogos que faltavam foram dados por 0-3 aos adversários ("awarded"); quatro jogos de campo tiveram o placar trocado pelo placar dado (Soualiga 9-0 Hottspurs e Reggae Lions 3-0 Hottspurs, dados ao Hottspurs por 0-3; Reggae Lions 5-3 Belvedere, dado ao Belvedere; SXM Crew 7-2 Reggae Lions, que ficou 3-0): a tabela conta o placar dado e o de campo fica na observação do jogo
- **2020/21:** a League Cup e a Super Cup de 2021, na mesma página, ficam de fora
- **2021/22:** o Reggae Lions foi excluído da liga depois de não ter time para o 1º jogo (C&D Connection n/p Reggae Lions): o jogo, não disputado, fica de fora, e os 42 jogos dos 7 clubes fecham com a tabela final
- **2021/22:** a rodada 8 foi adiada e jogada no meio da semana depois das rodadas 9 a 11 (a página a põe depois da 9)
- **2022/23:** só 4 clubes (o C&D Connection e o Flames United desistiram antes do começo); a página tem as rodadas 1 a 9 (as 3 e 5 a 8 só com o vencedor, "bt"/"lt"; o empate sem placar 758 Boyz x SCSA Eagles da rodada 6 fica de fora) e, das rodadas 10 a 12, só um resultado (Hott Spurs 1-7 SCSA Eagles); a classificação é a tabela de 11 de fevereiro (9 rodadas) e o campeão é o da página ("Champions: SCSA Eagles")
- **2022/23:** a "Reported Table" da rodada 6 tem a nota "total goal difference -1" (erro da fonte da página)
- **2025/26:** a página não tem os jogos: só a tabela de 14 de abril (7 clubes) e a "Top Final Table" com os 2 primeiros (18 jogos, sem os gols); a classificação é a "Top Final Table" e, abaixo, os outros clubes na ordem da tabela de 14 de abril

### Identidade dos clubes

Regras em `coleta/sxm-1/clubes_sxm.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Sint Maarten (lado holandês de São Martinho): cada grafia -> nome de exibição único
no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tabless/stmaartenchamp.html, em data/coleta/sxm-1/rsssf/) e as tabelas das páginas de temporada, que trazem o nome
completo ("Flames United SC", "FC Soualiga") e as notas ("[Politie Sport Vereniging]", "[aka Hot Spurs]"):
- PSV (Sint Maarten) = P.S.V. (Politie Sport Vereniging, campeão de 1975/76; não é o PSV de Eindhoven, ned-1);
- S.A.S. = "S.A.S. (Simpsonbay)"; Antillian Racing Club = A.R.C. (o nome da smn-1; jogou a liga de Saint-Martin de 1970 a pelo menos 1973,
  "hosting their matches in Cul de Sac", stmaartenchamp: a cidade é Cul de Sac, como na smn-1; SXM1-002);
  Shell (de Cul de Sac, como na smn-1) e Ennia (nomes de empresa: não juntar com clubes de mesmo nome das ilhas ABC) levam o
  país no nome;
- Flamingo (Saint-Martin): clube do lado francês que jogou a liga de 1975/76 (nota da página: "Flamingo were a club from
  Saint-Martin"); país SMN; não é o Flamingo de Bonaire (1956, na lista); fica à parte de um "Flamingo" da liga de
  Saint-Martin (smn-1, 2020/21) por falta de fonte que os ligue (45 anos de distância);
- C&D Connection = C&D = C&D FC Connection (campeão de 2005, 2005/06 e 2018/19); D&P Connection = D&P Connection FC é
  outro clube (campeão de 2006/07);
- Flames United = Flames United SC (Philipsburg); SCSA Eagles = scsa Eagles (social cultural sport association);
- Hot Spurs (Sint Maarten) = Hot Spurs = Hottspurs = Hott Spurs = FC Hott Spurs = "Veendam/Hot Spurs A" (2018/19, "aka Hot
  Spurs"; nos jogos "Veendam/Spurs A"); leva o país porque, sem espaço e caixa (D-35), é igual ao "Hotspurs" de Gana (gha-1,
  no banco), como o "Hotspurs (São Vicente)" da vin-1 (SXM1-001, revisão de 24/12); Veendam (Sint Maarten) = Veendam FC = "Veendam/Hot Spurs B" (2018/19, "aka Veendam"; "Veendam/Spurs
  B"): os dois times da parceria de 2018/19 ficam cada um com o seu clube, como a página diz;
- United Super Stars = United Super Stars FC = United Superstars (o "[N]" de 2024/25 é a volta à liga, o mesmo nome);
- 758 Boyz = 758 Boys; Oualichi = Oualichi SA; Soualiga = FC Soualiga; Young Strikers = Young Strikers FC; Reggae Lions =
  Reggae Lions FC; Funmakers (Sint Maarten) = Funmakers FC; Belvedere (Sint Maarten) = Belvedere FC; SXM Crew;
- NAGICO (National General Insurance Corporation): o vice de 2005/06 (a final da página);
- homônimo de clube do banco leva o país: PSV, Victory Boys (o de Curaçao, cuw-1), Veendam (ned-1 e cuw-1), Funmakers
  (sur-1), Belvedere (uru-1); Shell e Ennia também, por serem nomes de empresa.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (7) e com parte dos jogos (3):** 2001 (só os participantes, sem campeão), 2002, 2005, 2005/06, 2006/07 e 2015 só com o campeão (2005/06 também com o vice da final da página); 2025/26 só com as tabelas; 1975/76 (3 jogos e as tabelas só com os pontos), 2018/19 (parte da fase regular e o playoff) e 2022/23 (rodadas 1 a 9) com parte dos jogos. As 5 edições com todos os jogos (2016/17, 2020/21, 2021/22, 2023/24 e 2024/25) fecham com as tabelas da página.
- **Edições sem jogos** (7): 2001, 2002, 2005, 2005/06, 2006/07, 2015, 2025/26.
- **Décadas com menos da metade dos gols com autor:** 1970s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 2001 sem campeão ("not known"; a página tem só os 7 participantes); 2002, 2005, 2005/06, 2006/07 e 2015 só com o campeão (2005/06 também com o vice NAGICO, da final sem placar); 2025/26 só com as tabelas; 1975/76 (3 jogos e tabelas só com os pontos), 2018/19 (parte da fase regular, muitos jogos só com o vencedor) e 2022/23 (rodadas 1 a 9) com parte dos jogos. Fonte que resolveria: a SXMFF (Sint Maarten Football Federation, página no Facebook), The Daily Herald e, para 1975/76, o Amigoe di Curaçao no Delpher.
- Título a confirmar: 2005 (C&D, com "(?)") e 2005/06 (C&D) podem ser o mesmo título contado duas vezes; 2002 (Victory Boys) também tem "(?)". Decidir com o Guilherme ou com uma 3ª fonte; as duas edições ficam como na lista.
- Identidades: o Flamingo de 1975/76 é de Saint-Martin (país SMN) e ficou como "Flamingo (Saint-Martin)", separado de um Flamingo da smn-1; o Hot Spurs se chama "Hot Spurs (Sint Maarten)" (D-35, pelo Hotspurs de Gana); Hot Spurs = "Veendam/Hot Spurs A" e Veendam = "Veendam/Hot Spurs B" em 2018/19, como a página diz ("aka"); A.R.C. e Shell com a cidade Cul de Sac, como na smn-1; o Jah Rebels de 2006/07 (participante) pode ser o campeão de Saint-Martin de 1997/98. 2018/19: o "drw" Young Strikers x Soualiga entra como empate sem placar conhecido.
- Fora: as copas (Firgos-beker, SXMFF Cup, League Cup, Super Cup), o torneio de empresas de 2014, o torneio misto de 2001 e os torneios da ilha inteira (Division Excellence 2011/12 e 2012/13, SXM Elite 2022/23). A ESPN não cobre a liga; o ogol (/competicao/campeonato-de-sao-martinho-paises-baixos/2998, 10 edições de 2001/02 a 2022/23) só para os escudos; o endereço da edição de 2022 (181761) às vezes cai na lista de competições, e o baixar_ogol.py parte da 2020/21 (163993); nomes do ogol em 14 clubes (o "Veendam FC" posto à mão em 24/12). O ogol tem 1 jogo da 2005 (na 2005/06, 82947.json), sem ordem de importar.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/sxm-1.md`):

- SXM1-001 (media) E homônimos (D-35) — 2016/17 a 2022/23: Sem espaço e caixa (D-35) é igual ao "Hotspurs" de Gana (gha-1, no banco); por isso o da vin-1 virou "Hotspurs (São Vicente)" | SUGESTÃO: "Hot Spurs (Sint Maarten)"; fonte: revisao/SXM1/homonimos.txt; mexer em: coleta/sx
- SXM1-003 (baixa) E escudos (nome do ogol) — 2016/17: ogol 2016/17 (edição 125620): "Veendam FC" tem 16 jogos com as mesmas datas, adversários e placares do Veendam (Sint Maarten) | SUGESTÃO: acrescentar "ogol:Veendam FC:2016" aos nomes_fonte (escudo); fonte: data/cache/ogo

## 10. Arquivos e comandos

Código em `coleta/sxm-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Sint Maarten (lado holandês de São Martinho) para |
| `clubes_sxm.py` | Identidade dos clubes da 1ª divisão de Sint Maarten (lado holandês de São Martinho): cada grafia -> nome de exibição único |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Sint Maarten (sxm-1, lado holandês de São Martinho), uma por título, como na lista de campeões |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Sint Maarten, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Sint Maarten e grava o pacote em data/coleta/sxm-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Aruba nas páginas da RSSSF (data/coleta/sxm-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Sint Maarten não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/sxm-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-sxm-1/`.
- Pacote: `data/coleta/sxm-1/pacote/`; relatório: `docs/coleta/sxm-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sxm-1/baixar_rsssf.py
python coleta/sxm-1/importar.py
python coleta/sxm-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py sxm-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

