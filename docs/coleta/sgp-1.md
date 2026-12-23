# Campeonato Singapuriano (1ª divisão) — coleta de dados

Gerado por `python coleta/sgp-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/sgp-1/pacote/`.

**Edições:** 51. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1975 a 2025/26, as 51 edições da
contagem "since 1975" da lista de campeões da RSSSF): a National Football League Division One (1975 a 1987, amadora), a
FAS Premier League (1988 a 1995, semiprofissional) e a S.League, hoje Singapore Premier League (1996 a 2025/26,
profissional). Campeão: a lista da RSSSF (`singchamp.html`), menos 1995: o Geylang International (2º da tabela), e não a
seleção de Singapura (as Singapore Lions, 1ª da tabela, que não podiam ser campeãs pelo regulamento), decisão do
Guilherme de 23/12/2026. Vice: a tabela; nos anos sem a tabela, a Wikipédia (1975 a 1981). Títulos: Geylang International 12, Warriors 12, Tampines Rovers 8, Lion City Sailors 6, Albirex Niigata (S) 6, Tanjong Pagar United 2, DPMM 2, Farrer Park United 1, Perth Kangaroos 1, Étoile FC 1.

**Fora do pacote:** a liga da FAS de 1904 a 1974 (a singhist.html; os clubes eram regimentos britânicos e associações
sem ligação com os de hoje), as copas (President Cup, FA Cup, Singapore Cup, League Cup, Pools Cup, Charity/Community
Shield), as divisões de baixo (NFL/SFL, Prime League, Island Wide League) e a 2026/27 (em andamento).

**O que há por período:** 1975 a 1978, 1980, 1981, 1987, 1988 e 1990 só com o campeão (e o vice, quando há); 1979,
1982 a 1986, 1989, 1991, 1992 e 1994 com a tabela final da RSSSF (1994 também com os 18 jogos do Perth Kangaroos); 1993
e 1995 só com a ordem dos primeiros; de 1996 a 2025/26, a tabela e todos os jogos, com a data e a rodada (2011 pelo
ogol, porque a RSSSF só tem a tabela); 1996 em duas séries e final; 2013 e 2014 com a segunda fase em dois grupos de
pontos acumulados.

**Fontes:** RSSSF (`data/coleta/sgp-1/rsssf/`, pasta `tabless/`: uma página por temporada, de autores diferentes; os
autores dos gols de 1996 e de 2002 a 2009, cheios de 2002 a 2005 e em 2008); ogol (competição "liga-singapura", jogos
de 2008 em diante, `data/coleta/sgp-1/ogol/` e `data/cache/ogol-sgp-1/`); Wikipédia em inglês (os artigos da liga, das
temporadas de 1996 em diante, com a tabela e, em parte, a matriz de resultados, e os dos clubes, em
`data/coleta/sgp-1/wikipedia/`).

**Clubes:** 42. Nome sem o patrocinador, o último da 1ª divisão. Identidade pela regra D-29 a, pelos artigos dos
clubes e pela lista de campeões da RSSSF (motivos no `coleta/sgp-1/clubes_sgp.py`): Warriors = Singapore Armed Forces =
SAFSA; Geylang International = Geylang United; Lion City Sailors = Home United = Police = Police SA (a confirmar: a
RSSSF conta o título de 1985 do Police SA à parte); Tanjong Pagar United = Tiong Bahru United = Tiong Bahru CSC; Balestier
Khalsa = Balestier Central = Balestier United (a fusão de 2002/03 com o Clementi Khalsa ficou com a história do
Balestier); Hougang United = Sengkang Punggol = Sengkang Marine = Marine Castle United (o Paya Lebar Punggol, que se fundiu
a ele em 2006, é outro); Gombak United = Redhill Rangers; Jurong FC = Jurong Town; a seleção de 1995 (Singapore Lions) =
Singapore FA, o time da federação na liga da Malásia; separados: Sembawang Rangers (fusão de 1996) ≠ Gibraltar Crescent.
Os convidados de fora com o país deles: Albirex Niigata (S) JPN, Étoile FC FRA, Super Reds KOR, Sinchi, Liaoning
Guangyuan, Dalian Shide Siwu e Beijing Guoan Talent CHN, DPMM BRU, Harimau Muda A e B MAS, Perth Kangaroos e Darwin Cubs
AUS.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora;
jogos anulados (o DPMM em 2009 e em 2020) ficam de fora. 2003: o empate decidido nos pênaltis (2 pontos ao vencedor, 1
ao perdedor), com os pênaltis no jogo e o ponto a mais em `ajuste_pontos`. Correções com prova em
`coleta/sgp-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; 1996, o campeão e o vice
pela final e os outros pela soma das duas séries; 2013 e 2014, as tabelas finais dos dois grupos da segunda fase. Pontos
por vitória tirados da tabela (2 até 1980 e na FAS Premier League; 3 de 1981 a 1987 e desde 1996). Rebaixado: o
marcado na tabela. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 20 (1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1995).

**Resumo:** 4197 jogos, 3812 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1975 |  | 0 | 0 | 0 | nenhuma | Geylang International | Warriors |
| 1976 |  | 0 | 0 | 0 | nenhuma | Geylang International | Farrer Park United |
| 1977 |  | 0 | 0 | 0 | nenhuma | Geylang International | Toa Payoh United |
| 1978 |  | 0 | 0 | 0 | nenhuma | Warriors | Tampines Rovers |
| 1979 | 10 | 0 | 0 | 0 | nenhuma | Tampines Rovers | Geylang International |
| 1980 |  | 0 | 0 | 0 | nenhuma | Tampines Rovers | Warriors |
| 1981 |  | 0 | 0 | 0 | nenhuma | Warriors | Farrer Park United |
| 1982 | 10 | 0 | 0 | 0 | nenhuma | Farrer Park United | Lion City Sailors |
| 1983 | 10 | 0 | 0 | 0 | nenhuma | Tanjong Pagar United | Toa Payoh United |
| 1984 | 10 | 0 | 0 | 0 | nenhuma | Tampines Rovers | Farrer Park United |
| 1985 | 10 | 0 | 0 | 0 | nenhuma | Lion City Sailors | Farrer Park United |
| 1986 | 10 | 0 | 0 | 0 | nenhuma | Warriors | Tanjong Pagar United |
| 1987 |  | 0 | 0 | 0 | nenhuma | Tanjong Pagar United | — |
| 1988 |  | 0 | 0 | 0 | nenhuma | Geylang International | — |
| 1989 | 7 | 0 | 0 | 0 | nenhuma | Geylang International | Jurong FC |
| 1990 |  | 0 | 0 | 0 | nenhuma | Geylang International | — |
| 1991 | 8 | 0 | 0 | 0 | nenhuma | Geylang International | Tanjong Pagar United |
| 1992 | 8 | 0 | 0 | 0 | nenhuma | Geylang International | Tanjong Pagar United |
| 1993 | 2 | 0 | 0 | 0 | nenhuma | Geylang International | Tanjong Pagar United |
| 1994 | 10 | 18 | 83 | 0 | RSSSF | Perth Kangaroos | Darwin Cubs |
| 1995 | 3 | 0 | 0 | 0 | nenhuma | Geylang International | Singapore FA |
| 1996 | 8 | 113 | 364 | 3 | RSSSF | Geylang International | Warriors |
| 1997 | 9 | 72 | 249 | 0 | RSSSF | Warriors | Tanjong Pagar United |
| 1998 | 11 | 110 | 368 | 0 | RSSSF | Warriors | Tanjong Pagar United |
| 1999 | 12 | 132 | 410 | 175 | RSSSF | Lion City Sailors | Warriors |
| 2000 | 12 | 132 | 379 | 0 | RSSSF | Warriors | Tanjong Pagar United |
| 2001 | 12 | 198 | 689 | 0 | RSSSF | Geylang International | Warriors |
| 2002 | 12 | 198 | 742 | 742 | RSSSF | Warriors | Lion City Sailors |
| 2003 | 12 | 197 | 626 | 614 | RSSSF | Lion City Sailors | Geylang International |
| 2004 | 10 | 135 | 513 | 501 | RSSSF | Tampines Rovers | Lion City Sailors |
| 2005 | 10 | 135 | 476 | 476 | RSSSF | Tampines Rovers | Warriors |
| 2006 | 11 | 165 | 557 | 349 | RSSSF | Warriors | Tampines Rovers |
| 2007 | 12 | 198 | 619 | 269 | RSSSF | Warriors | Lion City Sailors |
| 2008 | 12 | 198 | 572 | 572 | RSSSF | Warriors | Super Reds |
| 2009 | 11 | 165 | 452 | 111 | RSSSF | Warriors | Tampines Rovers |
| 2010 | 12 | 198 | 464 | 0 | RSSSF | Étoile FC | Tampines Rovers |
| 2011 | 12 | 198 | 616 | 0 | ogol | Tampines Rovers | Lion City Sailors |
| 2012 | 13 | 156 | 424 | 0 | RSSSF | Tampines Rovers | DPMM |
| 2013 | 12 | 162 | 456 | 0 | RSSSF | Tampines Rovers | Lion City Sailors |
| 2014 | 12 | 162 | 515 | 0 | RSSSF | Warriors | DPMM |
| 2015 | 10 | 135 | 357 | 0 | RSSSF | DPMM | Tampines Rovers |
| 2016 | 9 | 108 | 350 | 0 | RSSSF | Albirex Niigata (S) | Tampines Rovers |
| 2017 | 9 | 108 | 322 | 0 | RSSSF | Albirex Niigata (S) | Tampines Rovers |
| 2018 | 9 | 108 | 336 | 0 | RSSSF | Albirex Niigata (S) | Lion City Sailors |
| 2019 | 9 | 108 | 370 | 0 | RSSSF | DPMM | Tampines Rovers |
| 2020 | 8 | 56 | 188 | 0 | RSSSF | Albirex Niigata (S) | Tampines Rovers |
| 2021 | 8 | 84 | 334 | 0 | RSSSF | Lion City Sailors | Albirex Niigata (S) |
| 2022 | 8 | 112 | 506 | 0 | RSSSF | Albirex Niigata (S) | Lion City Sailors |
| 2023 | 9 | 108 | 452 | 0 | RSSSF | Albirex Niigata (S) | Lion City Sailors |
| 2024/25 | 9 | 144 | 613 | 0 | RSSSF | Lion City Sailors | Tampines Rovers |
| 2025/26 | 8 | 84 | 304 | 0 | RSSSF | Lion City Sailors | Tampines Rovers |

## Conferência e observações, edição a edição

### 1975

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a primeira temporada da National Football League (a FAS reorganizou os 118 clubes da liga em três divisões, "NB: in 1975 the Football League was revamped from 118 clubs to 30"); a RSSSF tem só a tabela depois da 3ª rodada e 7 jogos, e o campeão; o vice pela Wikipédia.
- vice: a lista da RSSSF só tem o campeão; o vice SAFSA pela Wikipédia ("Singapore National Football League", com o Straits Times de 13/04/1976).

### 1976

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia).
- vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o GIFFA e o Straits Times de 15/03/1977).

### 1977

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia).
- vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o Straits Times de 12/08/1977).

### 1978

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia).
- vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o New Nation de 06/09/1978 e o Straits Times de 02/01/1979).

### 1979

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1980

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão e o vice: a página sing80 da RSSSF dá como campeão da Division 1 o Singapore Air-Transport Workers Union (vice SAFSA), que a lista da RSSSF põe em 1974, e a sing74 dá o Tampines Rovers (vice SAFSA), que a lista põe em 1980: as duas páginas parecem trocadas; ficam a lista e a Wikipédia (Straits Times de 18/08/1980, "Rovers are NFL champions again").
- vice: a lista da RSSSF só tem o campeão; o vice SAFSA pela Wikipédia ("Singapore National Football League", com o Straits Times de 18/08/1980, "Rovers are NFL champions again") e pela página sing74 da RSSSF (ver a observação da temporada).

### 1981

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF não tem a página da temporada: só o campeão (lista da RSSSF) e o vice (Wikipédia); a NFL passou a dar 3 pontos por vitória (Wikipédia, Straits Times de 25/03/1981).
- vice: a lista da RSSSF só tem o campeão; o vice pela Wikipédia ("Singapore National Football League", com o Straits Times de 05/11/1981, "Police's loss is F.Park's gain").

### 1982

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1983

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1984

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF dá entre colchetes, como de outra fonte ([Sim 85]), outros gols para o Farrer Park United (37-16), o Tiong Bahru (24-19) e o Jubilee SA (12-35); ficam os da tabela.

### 1985

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF anota "total goal difference -5" (a soma dos saldos da tabela não fecha em zero); ficam os números da tabela, com os 28 pontos do SAFSA (ver CONSERTA_TEXTO).

### 1986

- Formato: pontos corridos, 10 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1987

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão: a liga foi em turno único e os 8 primeiros foram ao mata-mata, com a final Tiong Bahru 2-1 Tampines Rovers (Wikipédia, com o Straits Times de 26/03/1987); a RSSSF tem uma "Table in June" de 3 rodadas, que não é a da liga, e a lista da Wikipédia dá o Police SA de vice, contra o texto do próprio artigo: sem vice.

### 1988

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a primeira FAS Premier League (semiprofissional, 8 clubes); a RSSSF não tem a página da temporada: só o campeão.

### 1989

- Formato: pontos corridos, 7 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1990

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a RSSSF não tem a página da temporada: só o campeão.

### 1991

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.

### 1992

- Formato: pontos corridos, 8 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a soma dos saldos da tabela da RSSSF dá -10: o Gibraltar Crescent e o Police SA têm os mesmos gols (21-45), e o Tyrwhitt Soccerites e o Redhill Rangers também (15-33), o que sugere linhas copiadas; sem outra fonte, ficam os números da tabela.

### 1993

- Formato: pontos corridos (só os 2 primeiros, sem os números).
- Jogos: nenhuma.
- a RSSSF dá só os dois primeiros ("Top Final Table").
- vice: a RSSSF dá só os dois primeiros ("Top Final Table": Geylang International, Tiong Bahru).

### 1994

- Formato: pontos corridos, 10 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF tem a tabela e só os 18 jogos do Perth Kangaroos ("Results Perth Kangaroos"); o Perth Kangaroos e o Darwin Cubs eram convidados da Austrália.
- a RSSSF anota "total goal difference +6" (a soma dos saldos da tabela não fecha em zero); ficam os números da tabela.

### 1995

- Formato: pontos corridos, 9 clubes (só os 3 primeiros, sem os números).
- Jogos: nenhuma.
- 9 participantes; a RSSSF dá só os três primeiros (Singapore Lions, Geylang International, Tiong Bahru) e a lista dos outros (Police, SAFSA, Tampines Rovers, Balestier United, Gibraltar Crescent e Darwin Cubs, que desistiu perto do fim); a seleção de Singapura jogou como Singapore Lions, fora da disputa do título ("not entitled to the league's prize"), e terminou em 1º; o campeão foi o Geylang International, 2º colocado (Wikipédia, "FAS Premier League"); a lista da RSSSF dá o título às Singapore Lions.
- campeão: decisão do Guilherme (23/12/2026): a lista da RSSSF dá o título às Singapore Lions (a seleção de Singapura, 1ª da tabela), mas a seleção não podia ser campeã pelo regulamento ("not entitled to the league's prize if they won the league") e o título ficou com o Geylang International, 2º colocado (Wikipédia, "FAS Premier League", com o Straits Times de 11/03 e 02/10/1995).
- vice: a seleção de Singapura ("Singapore Lions"), 1ª da tabela da RSSSF e fora da disputa do título: fica em 2º, atrás do campeão; o 2º com direito ao título foi o Tiong Bahru (o Tanjong Pagar United), 3º da tabela.

### 1996

- Formato: duas séries em pontos corridos (8 clubes, ida e volta em cada uma; Tiger Beer Series e Pioneer Series) e final entre os vencedores das séries.
- Jogos: RSSSF.
- a primeira S.League, profissional.
- classificação: o campeão e o vice pela final; do 3º em diante, a soma das duas séries (a RSSSF e a Wikipédia não dão uma tabela geral); os números são os das duas séries, sem a final.

### 1997

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- tabela da Wikipédia: 9 iguais, 0 diferentes.

### 1998

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- tabela da Wikipédia: 11 iguais, 0 diferentes.

### 1999

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- tabela da Wikipédia: 12 iguais, 0 diferentes.

### 2000

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- tabela da Wikipédia: 12 iguais, 0 diferentes.

### 2001

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia dá ao Woodlands Wellington 27 jogos (3-5-19, 40-64); a da RSSSF, 33 (5-9-19, 40-64), que fecha com os jogos.
- tabela da Wikipédia: 11 iguais, 1 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Woodlands Wellington: 33 5-9-19 40-64 x 27 3-5-19 40-64.

### 2002

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- tabela da Wikipédia: 12 iguais, 0 diferentes.
- Artilheiro: Mirko Grabovac (Warriors), 34.

### 2003

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- empate decidido nos pênaltis (só em 2003): 2 pontos ao vencedor e 1 ao perdedor (RSSSF: "draws won on penalties yield 2 points"); o ponto a mais de cada disputa ganha fica em ajuste_pontos.
- o Singapore Armed Forces (o Warriors) x Tampines Rovers da 19ª rodada foi adiado ("p-p", 13/08) e a RSSSF não dá o placar do jogo remarcado: ficam 197 dos 198 jogos (pela tabela da RSSSF, foi 1-3, a confirmar).
- tabela da Wikipédia: 12 iguais, 0 diferentes.
- Artilheiro: Peres De Oliveira (Lion City Sailors), 30.

### 2004

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- Artilheiro: Egmar Goncalves (Lion City Sailors), 30.

### 2005

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- os jogos da RSSSF dão o Home United (o Lion City Sailors) 3-2 Balestier Khalsa (31/05, com os 5 autores) e a tabela dela conta esse jogo como empate por 3-3 (o Home United com 14-4-9 e 62-44 na tabela e 15-3-9 e 62-43 nos jogos; o Balestier com 10-6-11 e 45-52 na tabela e 10-5-12 e 44-52 nos jogos); a tabela da Wikipédia é igual à da RSSSF; sem outra fonte (o ogol não tem os jogos de 2005), ficam o jogo e a tabela da RSSSF.
- Sinchi: -3 pontos (RSSSF: "3 points deducted for gross misconduct").
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- Diferenças: tabela, Lion City Sailors: RSSSF {'jogos': 27, 'vitorias': 14, 'empates': 4, 'derrotas': 9, 'gols_pro': 62, 'gols_contra': 44}, jogos {'jogos': 27, 'vitorias': 15, 'empates': 3, 'derrotas': 9, 'gols_pro': 62, 'gols_contra': 43}; tabela, Balestier Khalsa: RSSSF {'jogos': 27, 'vitorias': 10, 'empates': 6, 'derrotas': 11, 'gols_pro': 45, 'gols_contra': 52}, jogos {'jogos': 27, 'vitorias': 10, 'empates': 5, 'derrotas': 12, 'gols_pro': 44, 'gols_contra': 52}.
- Artilheiro: Mirko Grabovac (Tampines Rovers), 26.

### 2006

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- tabela da Wikipédia: 11 iguais, 0 diferentes.

### 2007

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- Woodlands Wellington: -6 pontos (RSSSF: "6 points deducted for abandoning match on Sep 5" (o Woodlands Wellington x Tampines Rovers, dado 0-2)).
- tabela da Wikipédia: 12 iguais, 0 diferentes.

### 2008

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o ogol dá outro placar em 5 jogos (Tampines Rovers x Home United e Balestier Khalsa x Gombak United em 27/02, Geylang United x Home United em 01/07, Gombak United x Tampines Rovers em 29/08, Gombak United x Young Lions em 18/09): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 193 iguais, 5 diferentes.
- tabela da Wikipédia: 12 iguais, 0 diferentes.
- Diferenças: 2008-02-27 Tampines Rovers 1-2 Lion City Sailors (ogol 1-0); 2008-02-27 Balestier Khalsa 0-1 Gombak United (ogol 0-0); 2008-07-01 Geylang International 1-2 Lion City Sailors (ogol 1-0); 2008-08-29 Gombak United 2-1 Tampines Rovers (ogol 2-0); 2008-09-18 Gombak United 2-1 Young Lions (ogol 2-0).
- Artilheiro: Aleksandar Duric (Warriors), 28.

### 2009

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- o DPMM foi excluído depois que a FIFA suspendeu o Brunei (30/09/2009) e os jogos dele foram anulados (RSSSF: "excluded; all matches annulled"; campanha até a exclusão: 28 jogos, 14-8-6, 43-35, 50 pontos): fica fora da tabela.
- o ogol dá Singapore Armed Forces 1-1 Albirex Niigata (S) (23/09) e a RSSSF 2-1, que fecha a tabela dela e a da Wikipédia: fica a RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 163 iguais, 1 diferentes.
- tabela da Wikipédia: 11 iguais, 0 diferentes.
- Diferenças: 2009-09-23 Warriors 2-1 Albirex Niigata (S) (ogol 1-1).

### 2010

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o ogol dá outro placar em 4 jogos (Hougang United x Singapore Armed Forces em 08/06, Woodlands Wellington x Albirex Niigata (S) em 15/07, Singapore Armed Forces x Hougang United em 02/09, Singapore Armed Forces 5-2 Young Lions em 07/10, 0-1 no ogol): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- Young Lions: -5 pontos (RSSSF: "5 points deducted because of incidents in their match on Sep 7" (o Young Lions 1-1 Beijing Guoan Talent, abandonado aos 88 minutos)).
- Beijing Guoan Talent: -5 pontos (RSSSF: "5 points deducted because of incidents in their match on Sep 7" (o Young Lions 1-1 Beijing Guoan Talent, abandonado aos 88 minutos)).
- ogol: 194 iguais, 4 diferentes.
- tabela da Wikipédia: 12 iguais, 0 diferentes.
- Diferenças: 2010-06-08 Hougang United 0-1 Warriors (ogol 1-2); 2010-07-15 Woodlands Wellington 0-0 Albirex Niigata (S) (ogol 0-1); 2010-09-02 Warriors 2-1 Hougang United (ogol 1-0); 2010-10-07 Warriors 5-2 Young Lions (ogol 0-1).

### 2011

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- a RSSSF só tem a tabela: os 198 jogos são do ogol (as datas do ogol, que às vezes grava o dia seguinte nos jogos da noite) e fecham a tabela da RSSSF sem nenhuma diferença; a matriz da Wikipédia tem só dois dos três turnos.
- jogos pelo ogol (a RSSSF só tem a tabela), conferidos com a tabela da RSSSF.
- Étoile FC: -5 pontos (Wikipédia: "deducted five points each for gross misconduct and bringing the game into disrepute which led to their match on 23 May 2011 being called off before kick-off" (o jogo com o Hougang United)).
- Hougang United: -5 pontos (Wikipédia: "deducted five points each for gross misconduct and bringing the game into disrepute which led to their match on 23 May 2011 being called off before kick-off" (o jogo com o Étoile FC)).
- tabela da Wikipédia: 12 iguais, 0 diferentes.

### 2012

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 156 iguais, 0 diferentes.
- Wikipédia: 156 iguais, 0 diferentes.
- tabela da Wikipédia: 13 iguais, 0 diferentes.

### 2013

- Formato: primeira fase em turno e returno (12 clubes), segunda fase em dois grupos em turno único (título, 6 clubes; rebaixamento, 6) com os pontos da primeira.
- Jogos: RSSSF.
- classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 144 iguais, 0 diferentes.

### 2014

- Formato: primeira fase em turno e returno (12 clubes), segunda fase em dois grupos em turno único (título, 6 clubes; rebaixamento, 6) com os pontos da primeira.
- Jogos: RSSSF.
- classificação: o grupo do título (1º ao 6º) e o do rebaixamento (7º ao 12º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 162 iguais, 0 diferentes.

### 2015

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 107 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.

### 2016

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia dá ao Hougang United 35 gols pró; a da RSSSF, 33, que fecha com os jogos.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 108 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 1 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Hougang United: 24 9-5-10 33-39 x 24 9-5-10 35-39.

### 2017

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 108 iguais, 0 diferentes.
- tabela da Wikipédia: 9 iguais, 0 diferentes.

### 2018

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- o ogol dá Warriors 0-3 DPMM (15/09) e Balestier Khalsa 2-2 DPMM (29/09); a RSSSF, 1-2 e 0-0, que fecham a tabela dela e a da Wikipédia: fica a RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 106 iguais, 2 diferentes.
- tabela da Wikipédia: 9 iguais, 0 diferentes.
- Diferenças: 2018-09-15 Warriors 1-2 DPMM (ogol 0-3); 2018-09-29 Balestier Khalsa 0-0 DPMM (ogol 2-2).

### 2019

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 108 iguais, 0 diferentes.
- tabela da Wikipédia: 9 iguais, 0 diferentes.

### 2020

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- turno e returno com 8 clubes (a pandemia de covid-19); o DPMM desistiu em 26/10/2020 e o único jogo dele foi anulado (RSSSF: "withdrew on Oct 26; result annulled"): fica fora da tabela.
- a tabela da RSSSF conta o Tanjong Pagar United 0-1 Geylang International (04/11) com o placar de campo; o jogo foi dado 0-3 ao Geylang (a matriz e a tabela da Wikipédia, com a nota da liga): a classificação fica com os gols do 0-3 (Geylang 18-22, Tanjong Pagar 14-33) e a tabela publicada, com os da RSSSF (16-22 e 14-31).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 55 iguais, 0 diferentes.
- Wikipédia: 55 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.

### 2021

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 83 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.

### 2022

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 112 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.

### 2023

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 108 iguais, 0 diferentes.
- tabela da Wikipédia: 9 iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- temporada de transição para o calendário de agosto a maio (10/05/2024 a 25/05/2025), em quatro turnos.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 144 iguais, 0 diferentes.
- tabela da Wikipédia: 9 iguais, 0 diferentes.

### 2025/26

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o ogol repete o Albirex Niigata (S) 3-0 Young Lions de 16/05 e não tem o Albirex Niigata (S) 1-0 Young Lions de 04/05 (a RSSSF tem os dois, e a tabela dela e a da Wikipédia fecham com eles); o Hougang United 2-0 Young Lions de 30/01 foi dado 0-3 por escalação irregular (Gloire Amanda; a RSSSF, "awarded 0-3", e a Wikipédia).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 80 iguais, 1 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- Diferenças: 2026-05-04 Albirex Niigata (S) 1-0 Young Lions (ogol 3-0).
