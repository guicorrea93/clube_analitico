# Campeonato Omanense (`oma-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/oma-1/pacote/`, do código `coleta/oma-1/` e do relatório `docs/coleta/oma-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 51, de 1975/76 a 2025/26; 20 sem jogos.
- **Jogos:** 4087 (4087 com placar); **gols:** 10130; **gols com autor:** 680 (7%); **cartões:** 0.
- **Clubes:** 40; **artilheiros:** 1 edições com artilheiro (3 linhas, com empates).
- **Classificação final:** 36 edições; **tabelas publicadas guardadas para conferência:** 435 linhas.
- **No banco:** ainda não; **último commit do pacote:** 909ef5a9.
- **Observação da competição:** liga nacional desde 1975/76 pela lista de campeões da RSSSF (Omani League; Oman Mobile League, Oman Elite League e, desde 2013/14, Oman Professional League); de 1975/76 a 1993/94 quase só os campeões

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 51. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1975/76 a 2025/26, as edições da lista de campeões da RSSSF, `omanchamp.html`; 2026/27, em andamento, fica de fora). Campeão: a lista da RSSSF; vice: o 2º da tabela (a nota da lista em 1982/83, 1984/85 e 1989/90; o perdedor da decisão em 1975/76). Sem campeão: 2020/21 (abandonada pela covid e anulada), com a tabela do abandono. A Wikipédia e o ogol começam em 1976/77: a edição de 1975/76 (Fanja 4-0 Rowi) dá ao Fanja um título a mais que eles (10 na RSSSF, 9 na Wikipédia). Títulos: Dhofar 11, Fanja 10, Al-Nasr de Salalah 5, Al-Seeb 5, Al-Oruba de Sur 4, Al-Nahda de Buraimi 4, Al-Suwaiq 4, Muscat 3, Sur 2, Ahli Sidab 1, Oman Club 1.

**Fontes:** RSSSF (`data/coleta/oma-1/rsssf/`, pasta `tableso/`: 36 páginas de temporada, com a tabela; os jogos com a data de 1998/99 em diante, 4 rodadas em 1996/97; os autores em 1998/99, 1999/00, 2001/02 e em parte de 2003/04, 2004/05 e 2008/09); ogol (competição "liga-oma", id 3360; jogos de 2016/17 em diante, `data/coleta/oma-1/ogol/` e `data/cache/ogol-oma-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, de 2003/04 a 2016/17 e em 2024/25, a matriz de resultados; os artigos dos clubes, em `data/coleta/oma-1/wikipedia/`); Sportytrader e Sportradar (dois jogos de 2025/26, `explicacoes.JOGO_CORRIGE`).

**Clubes:** 40, todos de Omã. Nome na grafia da Wikipédia em inglês, sem "SC"/"Club", com a cidade quando o nome é também de um clube de outro país (Al-Nasr de Salalah, Al-Ittihad de Salalah, Al-Oruba de Sur, Al-Wahda de Sur, Al-Shabab de Barka, Al-Nahda de Buraimi, Al-Salam de Sohar, Al-Shorta de Muscat, Al-Bashaer de Omã). Identidade pela regra D-29 a (motivos no `coleta/oma-1/clubes_oma.py`): Salalah = Al-Hilal (renomeado em 2010; a nota da RSSSF de 2010/11, "Al-Itihad were renamed Salalah", está errada) e o Al-Ittihad de Salalah é outro clube; Muscat = Rowi/Ruwi (fusão com o Al-Bustan no meio de 2003/04; o Muscat fica com a história do Ruwi); Ahli Sidab = Al-Ahli (fusão com o Sidab em 2004; fica com o título de 1981/82); Nizwa = o "Nazwa" de 2002/03 (fusão com o Barkat Al-Moz); Al-Nahda de Buraimi (fusão de 2003 do Buraimi com o Mehdha) separado do Buraimi; confirmados em 24/12: Muscat = Rowi, Ahli Sidab = Al-Ahli, Nizwa = Nazwa.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem placar dado fica de fora ("abd" com a "[replay]" depois, 2014/15). Jogos: a RSSSF (as rodadas, com a data); o ogol em 2025/26 e para conferir; a matriz da Wikipédia em 2010/11 e 2011/12 (sem jogos na RSSSF nem no ogol), sem a data. O mando dos pares que a lista da RSSSF dá com o mesmo clube na frente: pela matriz da Wikipédia ou pelo ogol, quando eles têm o jogo. Os desempates (1994/95, 2011/12, 2012/13 do título; 1998/99 do 2º lugar) e a decisão de 1975/76 em fases próprias. Correções com prova em `coleta/oma-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; 1985/86 em fases (`parte2.py`, só as tabelas). Pontos por vitória tirados da tabela (2 até 1991/92, 3 desde 1994/95). Rebaixado: o marcado na tabela (e o excluído, Dhofar 2023/24). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 26.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2010/11.
- **Edições sem tabela para conferir** (24): 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 2001/02.
- **Edições com menos jogos que o esperado:** 1996/97 (24 de 132), 1998/99 (91 de 90), 2001/02 (58 de 90), 2011/12 (133 de 132), 2012/13 (183 de 182).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 5 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 206 | 94% | 0% | 99% | 0% | 0% | 0% | 55% | 0.0 |
| 2000s | 10 | 1278 | 100% | 0% | 100% | 0% | 0% | 0% | 12% | 0.0 |
| 2010s | 10 | 1722 | 85% | 0% | 85% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 880 | 100% | 21% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1975/76 a 1982/83:  clubes
- 1983/84: 11 clubes
- 1984/85:  clubes
- 1985/86: 10 clubes
- 1986/87:  clubes
- 1987/88: 12 clubes
- 1988/89 a 1990/91:  clubes
- 1991/92: 12 clubes
- 1992/93 a 1993/94:  clubes
- 1994/95: 2 clubes
- 1995/96: 14 clubes
- 1996/97: 12 clubes
- 1997/98 a 2001/02: 10 clubes
- 2002/03: 14 clubes
- 2003/04: 12 clubes
- 2004/05: 13 clubes
- 2005/06 a 2011/12: 12 clubes
- 2012/13 a 2022/23: 14 clubes
- 2023/24 a 2024/25: 12 clubes
- 2025/26: 14 clubes

**Pontos por vitória:**

- 1975/76 a 1984/85: 
- 1985/86: 2
- 1986/87: 
- 1987/88: 2
- 1988/89 a 1990/91: 
- 1991/92: 2
- 1992/93 a 1993/94: 
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1975/76 a 2008/09: Omani League <ano>
- 2009/10 a 2010/11: Oman Mobile League <ano>
- 2011/12 a 2012/13: Oman Elite League <ano>
- 2013/14 a 2025/26: Oman Professional League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1975/76: decisão do título em jogo único (só o jogo)
- 1976/77 a 1982/83: pontos corridos (sem a tabela: só o campeão)
- 1983/84: pontos corridos, 11 clubes (só a ordem final, sem os números)
- 1984/85: pontos corridos (sem a tabela: só o campeão)
- 1985/86: primeira fase (2 grupos), grupo do título (sem jogos: só as tabelas)
- 1986/87: pontos corridos (sem a tabela: só o campeão)
- 1987/88: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1988/89 a 1990/91: pontos corridos (sem a tabela: só o campeão)
- 1991/92: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1992/93 a 1993/94: pontos corridos (sem a tabela: só o campeão)
- 1994/95: pontos corridos (só os 2 primeiros, com os jogos e os pontos), com desempate do título
- 1995/96: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 1996/97: pontos corridos, 12 clubes (jogos incompletos)
- 1997/98: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1998/99: pontos corridos, 10 clubes, com desempate do 2º lugar
- 1999/00 a 2000/01: pontos corridos, 10 clubes
- 2001/02: pontos corridos, 10 clubes (só os 3 primeiros da tabela) (jogos incompletos)
- 2002/03: pontos corridos, 14 clubes
- 2003/04: pontos corridos, 12 clubes
- 2004/05: pontos corridos, 13 clubes
- 2005/06 a 2010/11: pontos corridos, 12 clubes
- 2011/12: pontos corridos, 12 clubes, com desempate do título
- 2012/13: pontos corridos, 14 clubes, com desempate do título
- 2013/14 a 2019/20: pontos corridos, 14 clubes
- 2020/21: pontos corridos, 14 clubes (abandonada)
- 2021/22 a 2022/23: pontos corridos, 14 clubes
- 2023/24 a 2024/25: pontos corridos, 12 clubes
- 2025/26: pontos corridos, 14 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1985/86: Primeira fase (grupos, 2 grupos); Grupo do título (liga)
- 1994/95: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1998/99: Liga (liga); Desempate do 2º lugar (mata_mata, jogo_unico)
- 2011/12: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 2012/13: Liga (liga); Desempate do título (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 36 edições

**Observações das edições:**

- 1975/76: a lista da RSSSF dá este título ao Fanja ("Fanja defeated Rowi 4-0 to claim the title"); a Wikipédia e o ogol não têm esta edição (começam em 1976/77, o ano de fundação da liga) e contam um título a menos para o Fanja (9 na Wikipédia, 10 na RSSSF); primeira temporada da lista da RSSSF: só a decisão do título ("Fanja defeated Rowi 4-0 to claim the title"), sem a data; a Wikipédia e o ogol começam em 1976/77
- 1982/83: vice: Al-Nasr de Salalah (nota da lista da RSSSF)
- 1983/84: a RSSSF só tem a ordem final ("Final Ranking", 11 clubes), sem os números; a Wikipédia lista 12 clubes (com o Muttrah), também sem os números
- 1984/85: vice: Al-Nasr de Salalah (nota da lista da RSSSF)
- 1985/86: "Super League": dois grupos de 5 (ida e volta) e o grupo do título com os dois primeiros de cada um (turno único); a RSSSF só tem as tabelas; classificação: o grupo do título, depois a primeira fase, pela posição no grupo e pelos pontos; os números somam as tabelas das duas fases
- 1989/90: vice: Al-Nasr de Salalah (nota da lista da RSSSF)
- 1994/95: a RSSSF só tem os dois primeiros (Sur e Al-Seeb, 58 pontos em 26 jogos) e o desempate do título (Sur 2-1 Al-Seeb, a data do ogol)
- 1996/97: a RSSSF tem a tabela final e só 4 rodadas (12, 18, 19 e 22); a nota da tabela: "goal difference incorrect"; a RSSSF avisa que o saldo de gols da tabela está errado ("Note: goal difference incorrect": 317 gols pró e 310 contra); sem outra fonte, ficam os números dela; os 24 jogos das 4 rodadas não bastam para conferir
- 1997/98: a linha do Al-Oruba na RSSSF (16 jogos, 9-6-3, 25-20, 27 pontos) não fecha (9-6-3 são 18 jogos e 33 pontos); a Wikipédia dá 9-6-1; 6-9-1 fecharia os 16 jogos e os 27 pontos (a ordem da tabela, 3º atrás do Sur com 28), mas a tabela inteira também não fecha (59 a 62 vitórias para 56 a 58 derrotas, 249 gols pró e 247 contra): ficam os números da RSSSF, sem o ajuste de pontos (SEM_AJUSTE)
- 1998/99: Al-Nasr e Al-Suwaiq empatados em 2º (27 pontos): desempate do 2º lugar (Al-Nasr 2-1 Al-Suwaiq); 3 par(es) com o mesmo mando nos dois jogos (Al-Nasr de Salalah x Oman Club; Al-Suwaiq x Al-Seeb; Dhofar x Al-Ittihad de Salalah): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda)
- 1999/00: a 14ª rodada é "[Mar 10-13]": os jogos dela ficam em 10/03/2000, o primeiro dia; o Al-Nasr e o Sohar aparecem com dois jogos nesse dia (o Al-Nasr 3-1 Sohar da 10ª rodada, adiado para 10/03, e os da 14ª, jogados entre 10 e 13/03); 5 par(es) com o mesmo mando nos dois jogos (Al-Nasr de Salalah x Fanja; Al-Oruba de Sur x Muscat; Fanja x Al-Seeb; Sohar x Al-Suwaiq; Sur x Muscat): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda)
- 2000/01: 3 par(es) com o mesmo mando nos dois jogos (Al-Oruba de Sur x Muscat; Al-Suwaiq x Oman Club; Dhofar x Al-Nasr de Salalah): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda)
- 2001/02: a RSSSF tem os jogos das rodadas 1 a 11 e 18 (58 de 90) e a tabela final só dos três primeiros (o Al-Seeb só com os pontos); os outros 7 clubes ficam fora da classificação (a ordem final não é conhecida); sem rebaixamento ("no relegation this season"); 2 par(es) com o mesmo mando nos dois jogos (Al-Nasr de Salalah x Oman Club; Sur x Sidab): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda); a tabela da 11ª rodada da RSSSF fecha com os jogos das rodadas 1 a 11
- 2002/03: 19 par(es) com o mesmo mando nos dois jogos (Ahli Sidab x Al-Suwaiq; Ahli Sidab x Oman Club; Al-Khaburah x Muscat; Al-Salam de Sohar x Sidab; Al-Seeb x Al-Khaburah; Al-Suwaiq x Al-Salam de Sohar; Al-Suwaiq x Nizwa; Dhofar x Sidab; Muscat x Ahli Sidab; Muscat x Al-Nasr de Salalah; Muscat x Nizwa; Muscat x Oman Club; Oman Club x Al-Seeb; Oman Club x Nizwa; Saham x Ahli Sidab; Saham x Al-Seeb; Saham x Al-Suwaiq; Sur x Al-Oruba de Sur; Sur x Sidab): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda)
- 2003/04: o Rowi e o Al-Bustan se fundiram no meio da temporada e o time passou a se chamar Muscat (RSSSF: "Rowi and Bustan merged to form Muscat during the season"): fica o Muscat; 7 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); Muscat: -4 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2004/05: 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2006/07: 9 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); 2 par(es) com o mesmo mando nos dois jogos (Al-Nahda de Buraimi x Al-Salam de Sohar; Dhofar x Sur): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda)
- 2007/08: 11 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); 1 par(es) com o mesmo mando nos dois jogos (Oman Club x Dhofar): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda)
- 2008/09: 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2010/11: a RSSSF só tem a tabela: os jogos são os da matriz de resultados da Wikipédia (sem a data); a nota da RSSSF "promoted side Al-Itihad were renamed Salalah" está errada: o Salalah é o antigo Al-Hilal (clubes_oma.py); a matriz de resultados da Wikipédia (a única fonte dos jogos) não fecha a tabela da RSSSF em 3 clubes (Al-Oruba de Sur 14-4-4 nos jogos e 12-4-6 na tabela, Ahli Sidab e Al-Tali'aa): uns dois ou três placares errados na matriz, que a tabela da própria Wikipédia também não confirma; sem outra fonte dos jogos, ficam os da matriz e a tabela da RSSSF; a tabela da Wikipédia dá ao Al-Nasr 5-7-10 (a RSSSF, 4-7-11, que fecha com os 19 pontos); jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data
- 2011/12: a RSSSF só tem a tabela e o desempate do título (Fanja 3-3 Al-Shabab, 7-6 nos pênaltis): os jogos são os da matriz de resultados da Wikipédia (sem a data); depois da temporada a liga passou a 14 clubes e o Salalah e o Al-Musannah ficaram na 1ª divisão; jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data
- 2012/13: Al-Suwaiq e Fanja empatados em 1º (50 pontos): desempate do título (Al-Suwaiq 3-1 Fanja)
- 2015/16: 3 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2016/17: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2017/18: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2018/19: o calendário do ogol tem só 90 dos 182 jogos e 51 placares diferentes dos da RSSSF (16 invertidos); a RSSSF fecha a tabela final com os seus jogos: fica ela; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019/20: parada em março de 2020 pela covid e retomada em 23/10/2020 (rodadas 24 a 26); o Fanja desistiu depois da temporada ("withdrew", por motivos financeiros) e o Oman Club ficou na 1ª divisão; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020/21: a lista da Wikipédia põe "2020–21 Dhofar (12)", mas o artigo da temporada diz "No Champion", e a RSSSF e o ogol dão sem campeão; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; sem campeão: campeonato abandonado em 01/04/2021 pela pandemia de covid-19 e anulado (RSSSF: "abandoned"; "season declared void"); a classificação é a tabela no momento do abandono; Dhofar: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Nahda de Buraimi: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Saham: -6 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2021/22: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Ittihad de Salalah x Al-Nahda de Buraimi: mando do ogol (a lista da RSSSF repete o mando do par)
- 2022/23: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2023/24: o Al-Musannah e o Al-Suwaiq desistiram ou foram excluídos antes da temporada (12 clubes); depois da temporada o Dhofar foi excluído (sem as licenças local e asiática) e o Bahla ficou na 1ª divisão; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2024/25: o Bahla foi readmitido em 08/09/2024, no lugar do Dhofar, e começou a jogar depois das três primeiras rodadas; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2025/26: só o ogol tem os jogos (a RSSSF só a tabela; a Wikipédia não tem o artigo): com o 7-1 do Al-Seeb sobre o Ibri corrigido (JOGO_CORRIGE), a tabela da RSSSF ainda não fecha em 10 clubes (uma vitória a mais ou a menos e 1 ou 2 gols cada um: uns 5 ou 6 placares invertidos no ogol, como o do Al-Seeb, que só uma terceira fonte com os jogos pode apontar); ficam os placares do ogol e a tabela da RSSSF; Al-Rustaq x Bahla (2025-09-20): corrigido: o ogol dá Al-Rustaq 0-0 Bahla em 20/09/2025; o Sportradar (statshub, 3ª rodada) e o Planet Sport dão Al-Rustaq 0-1 Bahla em 25/09/2025 (0-1 no intervalo), e a tabela da RSSSF (Bahla 12-4-10 39-32, Al-Rustaq 3-6-17 24-46) só fecha com a vitória do Bahla; Ibri x Al-Seeb (2026-05-23): corrigido: o ogol dá "Ibri Club 7-1 Al-Seeb" na 26ª rodada; o Sportytrader dá "Al-Seeb vs Ibri", 7-1, em 23/05/2026 (o turno em Ibri foi o 1-0 do Ibri em 07/02/2026), e a tabela da RSSSF (Al-Seeb 59-14 e uma derrota; Ibri 27-52) só fecha com a vitória do Al-Seeb por 7-1: mando e placar invertidos no ogol; Al-Khaburah x Dhofar (2026-05-23): o ogol repete o mando do par; fica Dhofar 2-1 Al-Khaburah, que fecha a tabela da RSSSF; Al-Nasr de Salalah x Saham (2026-05-23): o ogol repete o mando do par; fica Saham 0-2 Al-Nasr de Salalah, que fecha a tabela da RSSSF; Al-Shabab de Barka x Al-Nahda de Buraimi (2026-05-23): o ogol repete o mando do par; fica Al-Nahda de Buraimi 2-3 Al-Shabab de Barka, que fecha a tabela da RSSSF; Bahla x Samail (2026-05-23): o ogol repete o mando do par; fica Samail 0-1 Bahla, que fecha a tabela da RSSSF; Oman Club x Al-Rustaq (2026-05-23): o ogol repete o mando do par; fica Al-Rustaq 0-1 Oman Club, que fecha a tabela da RSSSF; 1 par(es) com o mesmo mando nos dois jogos (Sohar x Sur): a lista da fonte dá os dois jogos com o mesmo clube na frente e nenhuma outra fonte diz o mando certo de um deles (a tabela não muda)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Dhofar: 11
- Fanja: 10
- Al-Nasr de Salalah: 5
- Al-Seeb: 5
- Al-Oruba de Sur: 4
- Al-Nahda de Buraimi: 4
- Al-Suwaiq: 4
- Muscat: 3
- Sur: 2
- Ahli Sidab: 1
- Oman Club: 1
- Sem campeão: 2020/21

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1975/76 | Fanja | Muscat |
| 1976/77 | Fanja | — |
| 1977/78 | Muscat | — |
| 1978/79 | Fanja | — |
| 1979/80 | Al-Nasr de Salalah | — |
| 1980/81 | Al-Nasr de Salalah | — |
| 1981/82 | Ahli Sidab | — |
| 1982/83 | Dhofar | Al-Nasr de Salalah |
| 1983/84 | Fanja | Ahli Sidab |
| 1984/85 | Dhofar | Al-Nasr de Salalah |
| 1985/86 | Fanja | Al-Ittihad de Salalah |
| 1986/87 | Fanja | — |
| 1987/88 | Fanja | Dhofar |
| 1988/89 | Al-Nasr de Salalah | — |
| 1989/90 | Dhofar | Al-Nasr de Salalah |
| 1990/91 | Fanja | — |
| 1991/92 | Dhofar | Al-Oruba de Sur |
| 1992/93 | Dhofar | — |
| 1993/94 | Dhofar | — |
| 1994/95 | Sur | Al-Seeb |
| 1995/96 | Sur | Oman Club |
| 1996/97 | Oman Club | Sur |
| 1997/98 | Al-Nasr de Salalah | Sur |
| 1998/99 | Dhofar | Al-Nasr de Salalah |
| 1999/00 | Al-Oruba de Sur | Al-Nasr de Salalah |
| 2000/01 | Dhofar | Al-Oruba de Sur |
| 2001/02 | Al-Oruba de Sur | Sur |
| 2002/03 | Muscat | Dhofar |
| 2003/04 | Al-Nasr de Salalah | Muscat |
| 2004/05 | Dhofar | Al-Oruba de Sur |
| 2005/06 | Muscat | Al-Nahda de Buraimi |
| 2006/07 | Al-Nahda de Buraimi | Al-Oruba de Sur |
| 2007/08 | Al-Oruba de Sur | Dhofar |
| 2008/09 | Al-Nahda de Buraimi | Muscat |
| 2009/10 | Al-Suwaiq | Dhofar |
| 2010/11 | Al-Suwaiq | Al-Oruba de Sur |
| 2011/12 | Fanja | Al-Shabab de Barka |
| 2012/13 | Al-Suwaiq | Fanja |
| 2013/14 | Al-Nahda de Buraimi | Fanja |
| 2014/15 | Al-Oruba de Sur | Fanja |
| 2015/16 | Fanja | Al-Suwaiq |
| 2016/17 | Dhofar | Al-Shabab de Barka |
| 2017/18 | Al-Suwaiq | Al-Shabab de Barka |
| 2018/19 | Dhofar | Al-Nasr de Salalah |
| 2019/20 | Al-Seeb | Dhofar |
| 2020/21 | — | — |
| 2021/22 | Al-Seeb | Al-Nahda de Buraimi |
| 2022/23 | Al-Nahda de Buraimi | Al-Suwaiq |
| 2023/24 | Al-Seeb | Al-Nahda de Buraimi |
| 2024/25 | Al-Seeb | Al-Nahda de Buraimi |
| 2025/26 | Al-Seeb | Al-Shabab de Barka |

**Rebaixados marcados na classificação:** 65 em 27 edições (só onde a tabela publicada marca a queda); quem mais caiu: Ahli Sidab (4), Al-Khaburah (4), Oman Club (4), Al-Ittihad de Salalah (4), Al-Suwaiq (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2003/04: Muscat -4
- 2020/21: Dhofar -6
- 2020/21: Al-Nahda de Buraimi -6
- 2020/21: Saham -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/oma-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 5)

- **2015/16 · 1:** «Roud 4» → «Round 4»: o título da 4ª rodada escrito "Roud 4" (os 7 jogos ficavam sem a rodada)
- **1998/99 · 1:** «Yasser Saeed 90,Mustaph Al-Haddaoui 5» → «Yasser Saeed 90; Mustaph Al-Haddaoui 5»: Fanja 2-2 Al-Suwaiq (5ª rodada): falta o ";" entre os lados (Yasser Saeed é do Fanja: o gol dele na 2ª rodada, Fanja 1-2 Zofar; 2 autores de cada lado)
- **1998/99 · 2:** «Khaled Jassem 53,Jassem Ibrahim 66» → «Khaled Jassem 53; Jassem Ibrahim 66»: Al-Suwaiq 3-1 Sohar (12ª rodada): falta o ";" antes do autor do Sohar (Jassem Ibrahim marcou pelo Sohar na 1ª e na 11ª rodadas)
- **1998/99 · 3:** «[Shoaib Mohamed 68, Dawood Suleyman 69; Tareq Thani 8, Akbar Eid 30, Sharafeddine Ramadan 52]» → «[Tareq Thani 8, Akbar Eid 30, Sharafeddine Ramadan 52; Shoaib Mohamed 68, Dawood Suleyman 69]»: Ittihad 3-2 Sohar (8ª rodada): os lados dos autores vêm trocados (2 antes do ";" e 3 depois; Dawood Suleyman é do Sohar: os gols dele na 1ª, 3ª e 5ª rodadas)
- **1999/00 · 1:** «Fouad Samhan (26']» → «Fouad Samhan (26')]»: Oruba 4-2 Sohar (9ª rodada): falta o ")" do minuto do último autor

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 2)

- **1975/76:** Fanja 4-0 Rowi (Final, omanchamp) 
- **1994/95:** Sur 2-1 Al Seib (Desempate do título, oman95) 

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 6)

- **1996/97:** a RSSSF avisa que o saldo de gols da tabela está errado ("Note: goal difference incorrect": 317 gols pró e 310 contra); sem outra fonte, ficam os números dela; os 24 jogos das 4 rodadas não bastam para conferir
- **1997/98:** a linha do Al-Oruba na RSSSF (16 jogos, 9-6-3, 25-20, 27 pontos) não fecha (9-6-3 são 18 jogos e 33 pontos); a Wikipédia dá 9-6-1; 6-9-1 fecharia os 16 jogos e os 27 pontos (a ordem da tabela, 3º atrás do Sur com 28), mas a tabela inteira também não fecha (59 a 62 vitórias para 56 a 58 derrotas, 249 gols pró e 247 contra): ficam os números da RSSSF, sem o ajuste de pontos (SEM_AJUSTE)
- **1999/00:** a 14ª rodada é "[Mar 10-13]": os jogos dela ficam em 10/03/2000, o primeiro dia; o Al-Nasr e o Sohar aparecem com dois jogos nesse dia (o Al-Nasr 3-1 Sohar da 10ª rodada, adiado para 10/03, e os da 14ª, jogados entre 10 e 13/03)
- **2010/11:** a matriz de resultados da Wikipédia (a única fonte dos jogos) não fecha a tabela da RSSSF em 3 clubes (Al-Oruba de Sur 14-4-4 nos jogos e 12-4-6 na tabela, Ahli Sidab e Al-Tali'aa): uns dois ou três placares errados na matriz, que a tabela da própria Wikipédia também não confirma; sem outra fonte dos jogos, ficam os da matriz e a tabela da RSSSF; a tabela da Wikipédia dá ao Al-Nasr 5-7-10 (a RSSSF, 4-7-11, que fecha com os 19 pontos)
- **2018/19:** o calendário do ogol tem só 90 dos 182 jogos e 51 placares diferentes dos da RSSSF (16 invertidos); a RSSSF fecha a tabela final com os seus jogos: fica ela
- **2025/26:** só o ogol tem os jogos (a RSSSF só a tabela; a Wikipédia não tem o artigo): com o 7-1 do Al-Seeb sobre o Ibri corrigido (JOGO_CORRIGE), a tabela da RSSSF ainda não fecha em 10 clubes (uma vitória a mais ou a menos e 1 ou 2 gols cada um: uns 5 ou 6 placares invertidos no ogol, como o do Al-Seeb, que só uma terceira fonte com os jogos pode apontar); ficam os placares do ogol e a tabela da RSSSF

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 2)

- **2025/26 · 2026-05-23 · Ibri · Al-Seeb:** [mandante = Al-Seeb, visitante = Ibri, gm = 7, gv = 1] o ogol dá "Ibri Club 7-1 Al-Seeb" na 26ª rodada; o Sportytrader dá "Al-Seeb vs Ibri", 7-1, em 23/05/2026 (o turno em Ibri foi o 1-0 do Ibri em 07/02/2026), e a tabela da RSSSF (Al-Seeb 59-14 e uma derrota; Ibri 27-52) só fecha com a vitória do Al-Seeb por 7-1: mando e placar invertidos no ogol
- **2025/26 · 2025-09-20 · Al-Rustaq · Bahla:** [gm = 0, gv = 1, data = 2025-09-25] o ogol dá Al-Rustaq 0-0 Bahla em 20/09/2025; o Sportradar (statshub, 3ª rodada) e o Planet Sport dão Al-Rustaq 0-1 Bahla em 25/09/2025 (0-1 no intervalo), e a tabela da RSSSF (Bahla 12-4-10 39-32, Al-Rustaq 3-6-17 24-46) só fecha com a vitória do Bahla

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 4)

- **2019/20 · Al-Ahli Muscat:** [clube = Muscat] o ogol chama o Muscat Club de "Al-Ahli Muscat" em 2019/20 (os 26 jogos do Muscat da RSSSF, com o mesmo adversário e a mesma data: "Muscat 1-3 Saham" na 1ª rodada, em 15/09/2019); o Ahli Sidab não jogou a 1ª divisão em 2019/20
- **2019/20 · Al-Shabab Seeb:** [clube = Al-Seeb] em 2019/20 o ogol põe o Al-Seeb com o nome e o id do Al-Shabab ("Al-Shabab Seeb", 56419): o Al-Shabab não jogou a 1ª divisão nesse ano (a tabela da RSSSF tem o Seeb e não o Al-Shabab) e os 26 jogos do "Al-Shabab Seeb" são os do Seeb na RSSSF (mesmos adversários, datas e placares)
- **2021/22 · Al-Shabab Seeb:** [clube = Al-Seeb] em 2021/22 o ogol põe o Al-Seeb com o nome e o id do Al-Shabab ("Al-Shabab Seeb", 56419): o Al-Shabab não jogou a 1ª divisão nesse ano (a tabela da RSSSF tem o Seeb e não o Al-Shabab) e os 26 jogos do "Al-Shabab Seeb" são os do Seeb na RSSSF (mesmos adversários, datas e placares)
- **2022/23 · Al-Shabab Seeb:** [clube = Al-Seeb] em 2022/23 o ogol põe o Al-Seeb com o nome e o id do Al-Shabab ("Al-Shabab Seeb", 56419): o Al-Shabab não jogou a 1ª divisão nesse ano (a tabela da RSSSF tem o Seeb e não o Al-Shabab) e os 26 jogos do "Al-Shabab Seeb" são os do Seeb na RSSSF (mesmos adversários, datas e placares)

### Identidade dos clubes

Regras em `coleta/oma-1/clubes_oma.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga omanita: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome do clube na grafia da Wikipédia em inglês, sem "SC"/"Club"; com a cidade quando o nome já é de
um clube de outro país (Al-Nasr de Salalah, Al-Ittihad de Salalah, Al-Oruba de Sur, Al-Wahda de Sur, Al-Shabab de
Barka, Al-Nahda de Buraimi, Al-Salam de Sohar, Al-Shorta de Muscat; Al-Bashaer de Omã, sem a cidade conhecida). As
grafias variam muito (Zofar = Dhofar; Al-Oruba, Al-Urooba, Arouba, Arooba, Al Uruba; Seeb, Al-Seeb, Al Seib; Khaboora,
Khabourah, Al-Khaburah; Musna'a, Masnaah, Al-Musannah; Tali'aa, Talee'a, Taliya): a chave tira o "Al-", os apóstrofos
e o "SC"/"Club".

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/oma-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas
das páginas da RSSSF e pela lista de campeões da RSSSF (rsssf/omanchamp.html):
- troca de nome, o mesmo clube: Salalah = Al-Hilal (Salalah; a Wikipédia: "rename the club as 'Salalah' ... rather
  than being named Al-Hilal ... in 2010", e o vice da 1ª divisão de 2009/10 é o Hilal da RSSSF, finalista contra o
  Ahli/Sidab). A nota da RSSSF de 2010/11 ("promoted side Al-Itihad were renamed Salalah") está errada: na mesma página
  (copa de 2010/11) jogam o Salalah e o Itihad, e na 1ª divisão de 2009/10 o Itihad perdeu a semifinal e o 3º lugar;
  o Al-Ittihad de Salalah (1985/86 a 2004/05 e de 2020/21 em diante, "Al-Itihad") é outro clube, com artigo próprio;
- fusão que continua um clube (o novo fica com a história): Muscat = Rowi/Ruwi (RSSSF 2003/04: "Rowi and Bustan merged
  to form Muscat during the season", o mesmo time na tabela, "Muscat (formerly Rowi)"; a Wikipédia dá ao Muscat os
  títulos do Ruwi de 1977/78 e 2002/03; a lista da RSSSF conta os dois à parte: "does not include titles of Rowi").
  O Al-Bustan fica separado. Ahli Sidab = Al-Ahli (Muscat) (fusão do Al-Ahli com o Sidab em 18/04/2004; a Wikipédia dá
  ao Ahli Sidab o título do Al-Ahli de 1981/82 e o vice de 1983/84); o Sidab (Sedab, Sadab) fica separado. A RSSSF
  conta à parte. Confirmado em 24/12/2026 que os novos ficaram com a história: o jornal Al-Jazirah (27/08/2006,
  "فريق مسقط العماني في سطور") diz que o Muscat nasceu em 15/02/2004 da fusão do Rowi com o Bustan e põe nas
  conquistas dele a liga de 1977 e a de 2002 (as do Rowi); a página do Ahli Sidab no site da federação (ofa.om,
  clubs.aspx?id=26, cópia do Archive de 01/06/2023) fala das conquistas "antes e depois da fusão" e lista as Copas do
  Sultão de 1972, 1982, 1983, 1984 e 1988 (as do Al-Ahli);
- fusão em que o nome fica: Nizwa (2002/03: "Nazwa are a merger of Nazwa and Barkat Al-Moz") = o Nizwa de 2020/21
  (o mesmo artigo da Wikipédia). Confirmado em 24/12/2026: o Nizwa Club é de 1970 (RSSSF, tableso/omanfound.html); o
  jornal Oman Daily (omandaily.om, artigos 1207361 e 1217465, lidos pela busca: o site não abre daqui) diz que o
  Nizwa de hoje é a fusão de 2002 com o Barkat Al-Moz, ainda em vigor (sócios pedem desfazê-la); o Barkat Al-Moz
  nunca jogou a 1ª divisão;
- clube novo de fusão: Al-Nahda de Buraimi (2003: "amalgamation of Buraimi and Mehdha"; a lista da RSSSF diz "Al-Nahda
  (Nizwa)", mas o clube é de Al-Buraimi, como a Wikipédia e a nota da RSSSF de 2003/04): o Buraimi (1995/96 e 1997/98)
  fica separado; Al-Salam de Sohar (2002: "merger of Shenas and Lowa");
- o mesmo clube com grafias diferentes: Al-Wahda de Sur = "Al-Wuhda" (2023/24, o mesmo artigo e o ogol "Al-Wahda SC");
  Al-Musannah = "Musna'a" (1987/88); Al-Shabab de Barka (Wikipédia: "based in Barka", fundado em 2003; o ogol: "Al-Shabab
  Seeb");
- separados: Al-Bashaer ≠ Bosher (os dois jogam a copa de 2010/11; em 2022/23 a Wikipédia liga o "Al-Bashaeer" ao
  artigo do Bosher, mas a RSSSF e o ogol dão o Al-Bashaer).
```

## 8. O que não deu para coletar

- **Fora do pacote:** a Sultan Qaboos Cup, a Supercopa, a Prime Cup, a Professional Cup, a Copa da Federação, a 1ª divisão (2º nível) e a repescagem contra ela.
- **Edições sem jogos:** 20 (1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1995/96, 1997/98).
- **Edições sem jogos** (20): 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1995/96, 1997/98.
- **Décadas com menos da metade dos gols com autor:** 1970s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- 2025/26: só o ogol tem os jogos. Dois jogos foram corrigidos pelo Sportytrader e pelo Sportradar, e 5 mandos foram virados por inferência, pela tabela da RSSSF. Uma fonte com o calendário completo (Sportradar statshub ou o site da OFA) confirmaria esses jogos e o par Sohar x Sur, que tem o mesmo mando nos dois jogos.
- 2010/11: os jogos vêm só da matriz da Wikipédia, que não fecha a tabela da RSSSF em 3 clubes (Al-Oruba de Sur, Ahli Sidab, Al-Tali'aa). Uma terceira fonte com os jogos (goalzz/soccerway arquivados) resolveria.
- De 1998/99 a 2002/03 ficam 32 pares com o mesmo mando nos dois jogos (19 em 2002/03), e não há matriz nem ogol nessas temporadas. 2001/02 tem só 58 dos 90 jogos e a tabela final só dos 3 primeiros. Faltaria uma fonte da época (jornais omanenses, Times of Oman).
- As 15 temporadas sem página na RSSSF (1975/76 a 1982/83, 1984/85, 1986/87, 1988/89 a 1990/91, 1992/93 e 1993/94) têm só o campeão. As tabelas de 1987/88, 1991/92, 1995/96 e 1997/98 não têm jogos, e a de 1997/98 tem erro na linha do Al-Oruba. Faltaria o arquivo da Oman Football Association.
- Falta a cidade do Al-Bashaer. (Muscat = Rowi, Ahli Sidab = Al-Ahli e Nizwa = Nazwa confirmados em 24/12: jornal Al-Jazirah de 2006, site da federação e Oman Daily; docstring do clubes_oma.py.)

## 10. Arquivos e comandos

Código em `coleta/oma-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Liga omanita no ogol ("liga-oma", id 3360): guarda a página da competição (data/coleta/oma-1/ogol/ |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga omanita para data/coleta/oma-1/rsssf/: a lista de campeões (omanchamp.html) e as |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/oma-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga omanita pela lista da RSSSF (data/coleta/oma-1/rsssf/omanchamp.html: "1975/76 |
| `clubes_oma.py` | Identidade dos clubes da liga omanita: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga omanita, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga omanita, já com o nome de exibição dos clubes (clubes_oma.py). A temporada é a |
| `importar.py` | Monta o pacote do Campeonato Omanense (oma-1) em data/coleta/oma-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga omanita (data/coleta/oma-1/rsssf/, pasta tableso/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga omanita em fases, pela página da RSSSF: só 1985/86 (a "Super League" em dois grupos de 5, ida e |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/oma-1.md) a partir do pacote e de data/coleta/oma-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/oma-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-oma-1/`.
- Pacote: `data/coleta/oma-1/pacote/`; relatório: `docs/coleta/oma-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/oma-1/baixar_ogol.py
python coleta/oma-1/baixar_rsssf.py
python coleta/oma-1/baixar_wikipedia.py
python coleta/oma-1/importar.py
python coleta/oma-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py oma-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

