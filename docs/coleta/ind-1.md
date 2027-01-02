# Campeonato Indiano (1ª divisão) — coleta de dados

Gerado por `python coleta/ind-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/ind-1/pacote/`.

**Edições:** 38. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A):
- a NFL (National Football League), de 1996/97 a 2006/07 (11);
- a I-League, de 2007/08 a 2021/22 (15; é a 2ª divisão desde 2022/23);
- a ISL (Indian Super League), de 2014 a 2025/26 (12). A de 2014, 2015 e 2016 é edição não oficial (`oficial` = "não",
  sem contar título, como o jpn-1 2026): liga de exibição de ano civil, por franquias, sem acesso e descenso e sem o
  reconhecimento da AFC.

De 2017/18 a 2021/22 as duas ligas dividiram o 1º nível: cada uma é uma edição da temporada, com o nome da liga no
rótulo ("2017/18 I-League" e "2017/18 ISL"), como a LPF e a APEA de 1913 a 1916 no `bra-sp-1`.

**Campeão** (`coleta/ind-1/campeoes.py`): a lista da RSSSF (`indiachamp.html`), com as decisões do Guilherme de 23/12/2026:
- na ISL, de 2014 a 2022/23, o vencedor do playoff (2022/23 = ATK Mohun Bagan; o Mumbai City, do Shield, na observação);
- 2023/24 e 2024/25, o vencedor do League Winners Shield (o 1º da fase de liga), pela regra da AIFF. Em 2023/24 é o
  Mohun Bagan; a RSSSF dá o Mumbai City, que venceu o playoff;
- 2025/26, o 1º da tabela (não houve playoff);
- I-League 2019/20: o Mohun Bagan, declarado campeão pela AIFF depois da parada pela covid.

Vice: o derrotado da final nas edições de playoff; nas outras, o 2º da classificação.

Títulos (sem as não oficiais): Mohun Bagan 8, Dempo 5, East Bengal 4, Bengaluru FC 3, Salgaocar 2, Churchill Brothers 2, Gokulam Kerala FC 2, JCT 1, Mahindra United 1, Aizawl FC 1, Punjab FC 1, Chennaiyin FC 1, Chennai City FC 1, ATK 1, Mumbai City 1, Sporting Club Delhi 1.

**Fora do pacote:** antes de 1996/97 (não havia liga nacional); a I-League de 2022/23 em diante (2ª divisão); as copas
(Federation Cup, Super Cup, Durand, IFA Shield); o Santosh Trophy (seleções estaduais); as ligas estaduais; a ISL e a
I-League de 2026/27 (em andamento).

**Fontes:**
- RSSSF (`data/coleta/ind-1/rsssf/`, pasta `tablesi/`): uma página por temporada, com a NFL/I-League (âncora `nfl1`;
  em 2020/21 e 2021/22 `nflreg`, `nflch`/`champ` e `nflrel`/`releg`) e a ISL (`circreg` e `circpo`). Têm a tabela e os
  jogos com a data. Os autores vêm de 1997/98 a 2008/09, com o local de 2006/07 em diante. 2010/11, 2011/12 e a ISL de
  2025/26 só têm a tabela.
- ogol: as competições "i-league" (id 643) e "liga-indiana" (id 2732), em `data/coleta/ind-1/ogol/` e
  `data/cache/ogol-ind-1/`. São a base de 2010/11, 2011/12 e 2025/26 e conferem as outras edições.
- Wikipédia em inglês: os artigos das temporadas, com as tabelas e, na maioria, a matriz de resultados; os artigos dos
  clubes (`wikipedia/clubes/`); a lista de campeões.

**Clubes:** 56, todos da Índia. A identidade segue a regra D-29 a; os motivos estão no `coleta/ind-1/clubes_ind.py`:
- fusão (D-29 a 4, decisão do Guilherme): Mohun Bagan = Mohun Bagan AC = ATK Mohun Bagan = Mohun Bagan Super Giant;
- clube à parte: o ATK (Atlético de Kolkata, 2014-2020), encerrado em 2020, com os 3 títulos dele;
- troca de nome ou de dono (o mesmo clube): East Bengal (Quess, SC e Emami East Bengal); Punjab FC = Minerva Punjab;
  United SC = Chirag United = Prayag United; Viva Kerala = Chirag Kerala; JCT = JCT Mills; Mahindra United = Mahindra &
  Mahindra;
- mudança de cidade (D-29 a 1, o mesmo clube, com o nome e a cidade de época na observação das linhas): Odisha FC =
  Delhi Dynamos (Nova Délhi, 2014 a 2018/19); Sporting Club Delhi = Hyderabad FC (Hyderabad, 2019/20 a 2024/25); Indian
  Arrows = AIFF XI = Pailan Arrows;
- outro clube: FC Pune City ≠ Hyderabad FC; Pune FC ≠ FC Pune City; Mumbai FC ≠ Mumbai City; Chennai City FC ≠
  Chennaiyin FC;
- o Mohammedan leva a cidade ("Mohammedan de Calcutá"), porque o de Daca (Bangladesh) é outro clube.

**Regras:**
- Placar oficial. O jogo dado (`awd`) fica com o placar dado. O abandonado com derrota aos dois (Salgaocar x Air India,
  1996/97) fica sem placar, com `awd` e a derrota contada aos dois.
- Pênaltis e prorrogação do playoff pelo colchete da RSSSF ("[aet, 2-4 pen]", na ordem mandante-visitante).
- Classificação: a tabela final da RSSSF.
  - Nas edições de playoff, é a da fase de liga, com o campeão e o vice em cima.
  - NFL 1996/97 e 1998/99: a última fase em cima e os eliminados abaixo; os números somam as fases.
  - I-League 2020/21 e 2021/22: o grupo do título e o do rebaixamento, com os pontos acumulados, como a RSSSF.
- Pontos: 3 por vitória.
- Rebaixado: o marcado na tabela, conferido contra a temporada seguinte; o rebaixamento revogado pela AIFF (Aizawl
  2015/16, Churchill Brothers 2017/18, NEROCA 2020/21) fica sem a marca, com a nota (D-319).
- Artilheiro só com duas fontes (D-75): o que a RSSSF publica (`explicacoes.ARTILHEIRO_RSSSF`, e a lista de artilheiros
  da RSSSF, indiatops); nas outras edições, a soma dos gols com autor quando ao menos 95% dos gols têm autor; as duas
  conferidas com a caixa da temporada na Wikipédia en (`explicacoes.ARTILHEIRO_CONFERE`).
- Grafias do mesmo autor no mesmo clube e temporada juntas (acento, caixa, espaço, apóstrofo, hífen).
- Correções com prova: `coleta/ind-1/explicacoes.py`.

**Conferência:**
- a tabela calculada dos jogos contra a da RSSSF, fase a fase e grupo a grupo;
- a tabela da RSSSF contra a da Wikipédia;
- os placares da RSSSF contra os do ogol;
- os placares que ficam contra a matriz de resultados da Wikipédia.

**Resumo:** 4295 jogos, 3083 gols com autor. Sem cartões: nenhuma fonte acessível os tem.

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1996/97 | 12 | 86 | 189 | 0 | RSSSF | JCT | Churchill Brothers |
| 1997/98 | 10 | 90 | 185 | 153 | RSSSF | Mohun Bagan | East Bengal |
| 1998/99 | 12 | 90 | 205 | 201 | RSSSF | Salgaocar | East Bengal |
| 1999/00 | 12 | 132 | 270 | 256 | RSSSF | Mohun Bagan | Churchill Brothers |
| 2000/01 | 12 | 132 | 282 | 278 | RSSSF | East Bengal | Mohun Bagan |
| 2001/02 | 12 | 132 | 302 | 300 | RSSSF | Mohun Bagan | Churchill Brothers |
| 2002/03 | 12 | 132 | 381 | 372 | RSSSF | East Bengal | Salgaocar |
| 2003/04 | 12 | 132 | 304 | 300 | RSSSF | East Bengal | Dempo |
| 2004/05 | 12 | 132 | 314 | 311 | RSSSF | Dempo | Sporting Clube de Goa |
| 2005/06 | 10 | 81 | 180 | 171 | RSSSF | Mahindra United | East Bengal |
| 2006/07 | 10 | 90 | 243 | 225 | RSSSF | Dempo | JCT |
| 2007/08 | 10 | 90 | 226 | 226 | RSSSF | Dempo | Churchill Brothers |
| 2008/09 | 12 | 132 | 318 | 290 | RSSSF | Churchill Brothers | Mohun Bagan |
| 2009/10 | 14 | 182 | 486 | 0 | RSSSF | Dempo | Churchill Brothers |
| 2010/11 | 14 | 182 | 489 | 0 | ogol | Salgaocar | East Bengal |
| 2011/12 | 14 | 182 | 522 | 0 | ogol | Dempo | East Bengal |
| 2012/13 | 14 | 182 | 531 | 0 | RSSSF | Churchill Brothers | Pune FC |
| 2013/14 | 13 | 156 | 402 | 0 | RSSSF | Bengaluru FC | East Bengal |
| 2014 | 8 | 61 | 129 | 0 | RSSSF | ATK (não oficial) | Kerala Blasters |
| 2014/15 | 11 | 110 | 280 | 0 | RSSSF | Mohun Bagan | Bengaluru FC |
| 2015 | 8 | 61 | 186 | 0 | RSSSF | Chennaiyin FC (não oficial) | FC Goa |
| 2015/16 | 9 | 72 | 186 | 0 | RSSSF | Bengaluru FC | Mohun Bagan |
| 2016 | 8 | 61 | 145 | 0 | RSSSF | ATK (não oficial) | Kerala Blasters |
| 2016/17 | 10 | 90 | 225 | 0 | RSSSF | Aizawl FC | Mohun Bagan |
| 2017/18 I-League | 10 | 90 | 204 | 0 | RSSSF | Punjab FC | NEROCA |
| 2017/18 ISL | 10 | 95 | 261 | 0 | RSSSF | Chennaiyin FC | Bengaluru FC |
| 2018/19 I-League | 11 | 109 | 303 | 0 | RSSSF | Chennai City FC | East Bengal |
| 2018/19 ISL | 10 | 95 | 254 | 0 | RSSSF | Bengaluru FC | FC Goa |
| 2019/20 I-League | 11 | 87 | 228 | 0 | RSSSF | Mohun Bagan | East Bengal |
| 2019/20 ISL | 10 | 95 | 294 | 0 | RSSSF | ATK | Chennaiyin FC |
| 2020/21 I-League | 11 | 80 | 216 | 0 | RSSSF | Gokulam Kerala FC | Churchill Brothers |
| 2020/21 ISL | 11 | 115 | 298 | 0 | RSSSF | Mumbai City | Mohun Bagan |
| 2021/22 I-League | 13 | 114 | 294 | 0 | RSSSF | Gokulam Kerala FC | Mohammedan de Calcutá |
| 2021/22 ISL | 11 | 115 | 354 | 0 | RSSSF | Sporting Club Delhi | Kerala Blasters |
| 2022/23 | 11 | 117 | 345 | 0 | RSSSF | Mohun Bagan | Bengaluru FC |
| 2023/24 | 12 | 139 | 385 | 0 | RSSSF | Mohun Bagan | Mumbai City |
| 2024/25 | 13 | 163 | 468 | 0 | RSSSF | Mohun Bagan | FC Goa |
| 2025/26 | 14 | 91 | 221 | 0 | ogol | East Bengal | Mohun Bagan |

## Conferência e observações, edição a edição

### 1996/97

- Formato: duas fases: 2 grupos de 6 em turno único e a segunda fase com 8 em turno e returno.
- Jogos: RSSSF (86 de 86 esperados).
- primeira liga nacional ("Philips National League"): dois grupos de 6 em turno único (de dezembro de 1996 a janeiro de 1997; a RSSSF dá só os dias de cada rodada) e a segunda fase com os 4 primeiros de cada grupo, em turno e returno, sem os pontos da primeira.
- Segunda fase: em 13 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (Dempo x Salgaocar, JCT x Churchill Brothers, JCT x Indian Bank, JCT x Dempo...); o ogol também (13 deles); sem outra fonte do mando, fica a ordem da RSSSF.
- Tabelas da RSSSF x jogos: 3 conferida(s), 0 com diferença.
- RSSSF x ogol: 55 placares iguais, 0 diferentes (o ogol tem 56 jogos).
- Tabelas da RSSSF x Wikipédia: 3 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Baichung Bhutia (JCT), 14 (RSSSF (india97: Topscorer); Wikipédia en (artigo da temporada: "top_goalscorer = Bhaichung Bhutia (14 goals)") e a lista de artilheiros da RSSSF (indiatops: "Baichung Bhutia (JCT Mills) 14")).

### 1997/98

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF (90 de 90 esperados).
- Churchill Brothers x Mahindra United (1998-01-08): divergência: a RSSSF e o ogol dão 08/01/1998, o mesmo dia do FC Kochin x Mahindra United (4ª rodada); pela rodada (a 9ª, de 25 a 30/01) deve ser 28/01, mas fica a data das duas fontes.
- Liga: em 17 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (JCT x Churchill Brothers, Salgaocar x Mahindra United, Air India x Mohun Bagan, JCT x East Bengal...); o ogol também (17 deles); sem outra fonte do mando, fica a ordem da RSSSF.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 4 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 10 a uma letra, a letra trocada (fica a mais usada).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 89 placares iguais, 0 diferentes (o ogol tem 90 jogos).
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Raman Vijayan (FC Kochin), 10 (RSSSF (lista de artilheiros, indiatops: "1997/98 Raman Vijayan (FC Kochin) 10"); Wikipédia en (artigo da temporada: "top_goalscorer = Raman Vijayan (10 goals)")).

### 1998/99

- Formato: duas fases: 2 grupos de 6 em turno e returno e a Super League com 6 em turno e returno.
- Jogos: RSSSF (90 de 90 esperados).
- dois grupos de 6 em turno e returno e a "Super League" com os 3 primeiros de cada, em turno e returno (o primeiro turno em Margao e o segundo em Calcutá), sem os pontos da primeira fase.
- Segunda fase: em 2 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (Salgaocar x FC Kochin, JCT x FC Kochin); o ogol também (2 deles); sem outra fonte do mando, fica a ordem da RSSSF.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 1 a uma letra, a letra trocada (fica a mais usada).
- Tabelas da RSSSF x jogos: 3 conferida(s), 0 com diferença.
- RSSSF x ogol: 30 placares iguais, 0 diferentes (o ogol tem 30 jogos).
- Tabelas da RSSSF x Wikipédia: 2 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Philip Mensah (Churchill Brothers), 11 (soma dos gols com autor (201 de 205); Wikipédia en (artigo da temporada: "top_goalscorer = Philip Mensah (11 goals)") e a lista de artilheiros da RSSSF (indiatops: "Philip Mensah (Churchill Brothers) 11")).

### 1999/00

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF (132 de 132 esperados).
- Liga: em 2 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (East Bengal x Tollygunge Agragami, FC Kochin x State Bank of Travancore); sem outra fonte do mando, fica a ordem da RSSSF.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 2 a uma letra, a letra trocada (fica a mais usada).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 50 placares iguais, 0 diferentes (o ogol tem 50 jogos).
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Igor Shkvyrin (Mohun Bagan), 11 (RSSSF (india00: Topscorers); Wikipédia en (artigo da temporada: "top_goalscorer = Igor Shkvyrin (11 goals)") e a lista de artilheiros da RSSSF (indiatops: "Igor Shkvyrin (Mohun Bagan) 11")).

### 2000/01

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF (132 de 132 esperados).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 3 a uma letra, a letra trocada (fica a mais usada).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 132 placares iguais, 0 diferentes (o ogol tem 132 jogos).
- Artilheiro: Jose Barreto (Mohun Bagan), 14 (RSSSF (india01: Topscorers); Wikipédia en (artigo da temporada: "top_goalscorer = José Ramirez Barreto (14 goals)") e a lista de artilheiros da RSSSF (indiatops: "Jose Barreto (Mohun Bagan) 14")).

### 2001/02

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF (132 de 132 esperados).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 2 a uma letra, a letra trocada (fica a mais usada).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 132 placares iguais, 0 diferentes (o ogol tem 132 jogos).
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Yakubu Yusif (Churchill Brothers), 18 (RSSSF (india02: Topscorers); Wikipédia en (artigo da temporada: "top_goalscorer = Yusif Yakubu (18 goals)") e a lista de artilheiros da RSSSF (indiatops: "Yakubu Yusif (Churchill Brothers) 18")).

### 2002/03

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF (132 de 132 esperados).
- Liga: em 1 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (East Bengal x Tollygunge Agragami); o ogol também (1 deles); sem outra fonte do mando, fica a ordem da RSSSF.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 5 a uma letra, a letra trocada (fica a mais usada).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 132 placares iguais, 0 diferentes (o ogol tem 132 jogos).
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Yakubu Yusif (Churchill Brothers), 21 (RSSSF (india03: Topscorers); Wikipédia en (artigo da temporada: "top_goalscorer = Yusif Yakubu (21 goals)") e a lista de artilheiros da RSSSF (indiatops: "Yakubu Yusif (Churchill Brothers) 21")).

### 2003/04

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF (132 de 132 esperados).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 2 a uma letra, a letra trocada (fica a mais usada).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 132 placares iguais, 0 diferentes (o ogol tem 132 jogos).
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Cristiano Junior (East Bengal), 15 (soma dos gols com autor (300 de 304); Wikipédia en (artigo da temporada: "top_goalscorer = Cristiano Júnior (15 goals)")).

### 2004/05

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF (132 de 132 esperados).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 a uma letra, a letra trocada (fica a mais usada).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 132 placares iguais, 0 diferentes (o ogol tem 132 jogos).
- Artilheiro: MacPherlin Dudu Omagbemi (Sporting Clube de Goa), 21 (RSSSF (india05: Topscorers); Wikipédia en (artigo da temporada: "top_goalscorer = Dudu Omagbemi (21 goals)")).

### 2005/06

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF (81 de 81 esperados).
- o Fransa-Pax abandonou o campeonato depois do primeiro turno (o dono acusou a federação de querer rebaixar o clube; o artigo do clube dá 30/01/2006): o jogo com o Air-India de 03/02/2006 foi dado 0-3 ("Fransa dns") e os 9 do returno não foram disputados (RSSSF: "n/p"); o Fransa-Pax fica na tabela com os 9 jogos.
- Liga: em 2 par(es) a RSSSF põe o mesmo clube na frente nos dois jogos (Dempo x Mahindra United, Dempo x Air India); o ogol também (2 deles); sem outra fonte do mando, fica a ordem da RSSSF.
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 80 placares iguais, 0 diferentes (o ogol tem 81 jogos).
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Ranty Martins Soleye (Dempo), 13 (RSSSF (india06: Topscorers); Wikipédia en (artigo da temporada: "top_goalscorer = Ranti Martins (13 goals)")).

### 2006/07

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF (90 de 90 esperados).
- a última NFL (a RSSSF já conta como I-League, a Wikipédia ainda como NFL).
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 2 a uma letra, a letra trocada (fica a mais usada).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 90 placares iguais, 0 diferentes (o ogol tem 90 jogos).
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2007/08

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF (90 de 90 esperados).
- primeira I-League (a RSSSF chama de "12th National Football League").
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 a uma letra, a letra trocada (fica a mais usada).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 90 placares iguais, 0 diferentes (o ogol tem 90 jogos).
- Matriz de resultados da Wikipédia: 90 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Artilheiro: Odafe Onyeka Okolie (Churchill Brothers), 22 (soma dos gols com autor (226 de 226); Wikipédia en (artigo da temporada: "top_goalscorer = Odafa Onyeka Okolie" e a tabela de artilheiros: "Odafe Onyeka Okolie", Churchill Brothers, 22) e a lista "I-League Golden Boot" da Wikipédia en (artigo I-League, com a referência "From the history books" do the-aiff.com: Odafa Onyeka Okolie, Churchill Brothers, 22)).

### 2008/09

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF (132 de 132 esperados).
- Mahindra United x Dempo (2009-01-19): corrigido: a RSSSF dá "19-Jan-08", mas a temporada começou em 26/09/2008; o worldfootball.net (calendário do Mahindra United na I-League 2008/2009) dá 19/01/2009, Mahindra United 3-1 Dempo.
- Mumbai FC x Mohammedan de Calcutá (2009-01-20): corrigido: a RSSSF dá "20-Jan-08", mas a temporada começou em 26/09/2008 (e os dois clubes subiram para a I-League de 2008/09); o worldfootball.net dá 20/01/2009, Mumbai FC 3-0 Mohammedan.
- autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 a uma letra, a letra trocada (fica a mais usada).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 132 placares iguais, 0 diferentes (o ogol tem 132 jogos).
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2009/10

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF (182 de 182 esperados).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 177 placares iguais, 5 diferentes (o ogol tem 182 jogos).
- Matriz de resultados da Wikipédia: 182 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Diferenças: 2009-10-16 Churchill Brothers 1-1 Mumbai FC (ogol 1-10); 2010-01-17 Salgaocar 1-3 Pune FC (ogol 1-2); 2010-04-17 Sporting Clube de Goa 2-1 Churchill Brothers (ogol 1-0); 2010-04-17 JCT 5-1 Viva Kerala (ogol 2-0); 2010-04-17 Mohun Bagan 4-0 Air India (ogol 2-0).

### 2010/11

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol (182 de 182 esperados).
- jogos pelo ogol (a RSSSF só tem a tabela final).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- Matriz de resultados da Wikipédia: 182 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2011/12

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol (182 de 182 esperados).
- jogos pelo ogol (a RSSSF só tem a tabela final).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2012/13

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF (182 de 182 esperados).
- o Mohun Bagan perdeu 12 pontos pelo jogo contra o East Bengal (9 de dezembro de 2012), abandonado com 1-0 para o East Bengal no intervalo, quando um jogador do Mohun Bagan foi atingido por um objeto atirado pela própria torcida e o time não voltou: o jogo foi dado ao East Bengal por 3-0 (o Mohun Bagan foi excluído e readmitido em 15/01/2013, com a perda dos pontos).
- Mohun Bagan: -12 ponto(s) na tabela (RSSSF; punição).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 50 placares iguais, 0 diferentes (o ogol tem 50 jogos).
- Matriz de resultados da Wikipédia: 181 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2013/14

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF (156 de 156 esperados).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 156 placares iguais, 0 diferentes (o ogol tem 156 jogos).
- Matriz de resultados da Wikipédia: 156 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2014

- Formato: pontos corridos, 8 clubes, e playoff (semifinais em ida e volta e final).
- Jogos: RSSSF (61 de 61 esperados).
- edição não oficial: a ISL de 2014 (liga de exibição de ano civil, por franquias, sem acesso e descenso) não tinha o reconhecimento da AFC nem da federação como 1ª divisão; a RSSSF conta o título e a lista de campeões da Wikipédia não (a ISL entra nela em 2017/18): edição não oficial, sem contar título, como o jpn-1 2026.
- primeira ISL (Indian Super League), liga de franquias de outubro a dezembro, organizada pela IMG-Reliance e não reconhecida pela AFC como 1ª divisão; a I-League seguia como a 1ª divisão oficial.
- a matriz de resultados da Wikipédia dá ATK 0-1 Chennaiyin (14/11/2014); fica o 0-0 da RSSSF, que fecha a tabela da RSSSF e a da Wikipédia.
- campeão: o vencedor do playoff (a final).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 61 placares iguais, 0 diferentes (o ogol tem 61 jogos).
- Matriz de resultados da Wikipédia: 55 placares iguais, 1 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Diferenças: 2014-11-14 ATK 0-0 Chennaiyin FC (Wikipédia 0-1).

### 2014/15

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF (110 de 110 esperados).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- Matriz de resultados da Wikipédia: 110 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2015

- Formato: pontos corridos, 8 clubes, e playoff (semifinais em ida e volta e final).
- Jogos: RSSSF (61 de 61 esperados).
- edição não oficial: a ISL de 2015 (liga de exibição de ano civil, por franquias, sem acesso e descenso) não tinha o reconhecimento da AFC nem da federação como 1ª divisão; a RSSSF conta o título e a lista de campeões da Wikipédia não (a ISL entra nela em 2017/18): edição não oficial, sem contar título, como o jpn-1 2026.
- FC Goa x ATK (2015-10-07): corrigido: mando trocado na lista da RSSSF ("Atlético de Kolkata 1-1 FC Goa"): o ogol dá FC Goa 1-1 Atlético de Kolkata e o returno foi em Calcutá (ATK 4-0 FC Goa, 22/11/2015, no Salt Lake Stadium, pela tabela de público da Wikipédia).
- campeão: o vencedor do playoff (a final).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 61 placares iguais, 0 diferentes (o ogol tem 61 jogos).
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2015/16

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF (72 de 72 esperados).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 72 placares iguais, 0 diferentes (o ogol tem 72 jogos).
- Matriz de resultados da Wikipédia: 72 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2016

- Formato: pontos corridos, 8 clubes, e playoff (semifinais em ida e volta e final).
- Jogos: RSSSF (61 de 61 esperados).
- edição não oficial: a ISL de 2016 (liga de exibição de ano civil, por franquias, sem acesso e descenso) não tinha o reconhecimento da AFC nem da federação como 1ª divisão; a RSSSF conta o título e a lista de campeões da Wikipédia não (a ISL entra nela em 2017/18): edição não oficial, sem contar título, como o jpn-1 2026.
- a tabela da Wikipédia dá ao Kerala Blasters 12-14 em gols; a da RSSSF (13-15) fecha com os 56 jogos, que batem com a matriz de resultados da Wikipédia.
- campeão: o vencedor do playoff (a final).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 61 placares iguais, 0 diferentes (o ogol tem 61 jogos).
- Matriz de resultados da Wikipédia: 56 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 1 linha(s) diferente(s).
- Diferenças: tabela RSSSF x Wikipédia, Liga, Kerala Blasters: 14 6-4-4 13-15 x 14 6-4-4 12-14.

### 2016/17

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF (90 de 90 esperados).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 90 placares iguais, 0 diferentes (o ogol tem 90 jogos).
- Matriz de resultados da Wikipédia: 90 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2017/18 I-League

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF (90 de 90 esperados).
- de 2017/18 a 2021/22 a ISL e a I-League dividiram o 1º nível (a AFC reconheceu as duas, e a lista de campeões da Wikipédia conta as duas como "joint top-tier").
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 90 placares iguais, 0 diferentes (o ogol tem 90 jogos).
- Matriz de resultados da Wikipédia: 90 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2017/18 ISL

- Formato: pontos corridos, 10 clubes, e playoff (semifinais em ida e volta e final).
- Jogos: RSSSF (95 de 95 esperados).
- a ISL passa a ser reconhecida pela AFC como 1ª divisão, ao lado da I-League (de 2017/18 a 2021/22); primeira ISL em temporada de inverno (de novembro a março).
- campeão: o vencedor do playoff (a final).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 95 placares iguais, 0 diferentes (o ogol tem 95 jogos).
- Matriz de resultados da Wikipédia: 90 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2018/19 I-League

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF (109 de 109 esperados).
- Real Kashmir: +1 ponto(s) fora de campo: o jogo Minerva Punjab x Real Kashmir (fevereiro de 2019, adiado depois do atentado de Pulwama) não foi disputado e a AIFF deu 1 ponto a cada um (reunião do comitê da liga de 13/04/2019; a nota da tabela da Wikipédia); a tabela da RSSSF não conta o ponto (19 jogos).
- Punjab FC: +1 ponto(s) fora de campo: o jogo Minerva Punjab x Real Kashmir (fevereiro de 2019, adiado depois do atentado de Pulwama) não foi disputado e a AIFF deu 1 ponto a cada um (reunião do comitê da liga de 13/04/2019; a nota da tabela da Wikipédia); a tabela da RSSSF não conta o ponto (19 jogos).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 109 placares iguais, 0 diferentes (o ogol tem 109 jogos).
- Matriz de resultados da Wikipédia: 109 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 2 linha(s) diferente(s).
- Diferenças: tabela RSSSF x Wikipédia, Liga, Real Kashmir: 19 10-6-3 25-14 x 20 10-7-3 25-14; tabela RSSSF x Wikipédia, Liga, Punjab FC: 19 4-5-10 10-19 x 20 4-6-10 10-19.

### 2018/19 ISL

- Formato: pontos corridos, 10 clubes, e playoff (semifinais em ida e volta e final).
- Jogos: RSSSF (95 de 95 esperados).
- campeão: o vencedor do playoff (a final).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 95 placares iguais, 0 diferentes (o ogol tem 95 jogos).
- Matriz de resultados da Wikipédia: 90 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2019/20 I-League

- Formato: pontos corridos, 11 clubes (interrompida).
- Jogos: RSSSF (87 de 87 esperados).
- parada pela pandemia de covid-19 em março de 2020, com o Mohun Bagan já campeão matemático; a AIFF encerrou a temporada e declarou o Mohun Bagan campeão (a tabela e os jogos são os da parada).
- a tabela da Wikipédia não tem o NEROCA x Chennai City (2-2), que a RSSSF e a matriz de resultados da Wikipédia têm (a tabela da Wikipédia ficou com 15 e 16 jogos nos dois).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 87 placares iguais, 0 diferentes (o ogol tem 87 jogos).
- Matriz de resultados da Wikipédia: 73 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 2 linha(s) diferente(s).
- Diferenças: tabela RSSSF x Wikipédia, Liga, Chennai City FC: 16 5-6-5 20-21 x 15 5-5-5 20-21; tabela RSSSF x Wikipédia, Liga, NEROCA: 17 5-4-8 27-35 x 16 5-3-8 27-35.

### 2019/20 ISL

- Formato: pontos corridos, 10 clubes, e playoff (semifinais em ida e volta e final).
- Jogos: RSSSF (95 de 95 esperados).
- o 1º da fase de liga (League Winners Shield) foi o FC Goa.
- campeão: o vencedor do playoff (a final).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 94 placares iguais, 0 diferentes (o ogol tem 95 jogos).
- Matriz de resultados da Wikipédia: 90 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Diferenças: 2020-03-14 Chennaiyin FC 1-3 ATK (o ogol dá o mando trocado: ATK 3-1 Chennaiyin FC, 2020-03-14).

### 2020/21 I-League

- Formato: duas fases: turno único com 11 clubes e os grupos do título (6) e do rebaixamento (5) em turno único, com os pontos acumulados.
- Jogos: RSSSF (80 de 80 esperados).
- por causa da pandemia, jogada toda em Calcutá: a primeira fase em turno único e a segunda em dois grupos (o do título, com os 6 primeiros, e o do rebaixamento, com os outros 5) em turno único, com os pontos da primeira fase.
- a tabela da Wikipédia dá um gol a mais contra o Real Kashmir (23-18) e um a favor do Aizawl (21-12) na segunda fase; as tabelas da RSSSF fecham com os jogos da RSSSF.
- Tabelas da RSSSF x jogos: 3 conferida(s), 0 com diferença.
- RSSSF x ogol: 80 placares iguais, 0 diferentes (o ogol tem 80 jogos).
- Tabelas da RSSSF x Wikipédia: 3 tabela(s) conferida(s), 2 linha(s) diferente(s).
- Diferenças: tabela RSSSF x Wikipédia, Segunda fase, Grupo do título, Real Kashmir: 15 5-6-4 23-17 x 15 5-6-4 23-18; tabela RSSSF x Wikipédia, Segunda fase, Grupo do rebaixamento, Aizawl FC: 14 7-3-4 20-12 x 14 7-3-4 21-12.

### 2020/21 ISL

- Formato: pontos corridos, 11 clubes, e playoff (semifinais em ida e volta e final).
- Jogos: RSSSF (115 de 115 esperados).
- a matriz de resultados da Wikipédia dá Mumbai City 1-1 Hyderabad (16/01/2021); fica o 0-0 da RSSSF, que fecha a tabela da RSSSF e a da Wikipédia.
- campeão: o vencedor do playoff (a final).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 114 placares iguais, 1 diferentes (o ogol tem 115 jogos).
- Matriz de resultados da Wikipédia: 109 placares iguais, 1 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).
- Diferenças: 2020-11-20 Kerala Blasters 0-1 Mohun Bagan (ogol 0-2); 2021-01-16 Mumbai City 0-0 Sporting Club Delhi (Wikipédia 1-1).

### 2021/22 I-League

- Formato: duas fases: turno único com 13 clubes e os grupos do título (7) e do rebaixamento (6) em turno único, com os pontos acumulados.
- Jogos: RSSSF (114 de 114 esperados).
- jogada toda em Calcutá: a primeira fase em turno único e a segunda em dois grupos (o do título, com os 7 primeiros, e o do rebaixamento, com os outros 6) em turno único, com os pontos da primeira fase; a última I-League como 1ª divisão (é a 2ª desde 2022/23).
- Tabelas da RSSSF x jogos: 3 conferida(s), 0 com diferença.
- RSSSF x ogol: 113 placares iguais, 0 diferentes (o ogol tem 113 jogos).
- Tabelas da RSSSF x Wikipédia: 3 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2021/22 ISL

- Formato: pontos corridos, 11 clubes, e playoff (semifinais em ida e volta e final).
- Jogos: RSSSF (115 de 115 esperados).
- o 1º da fase de liga (League Winners Shield) foi o Jamshedpur FC.
- campeão: o vencedor do playoff (a final).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 115 placares iguais, 0 diferentes (o ogol tem 115 jogos).
- Matriz de resultados da Wikipédia: 110 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2022/23

- Formato: pontos corridos, 11 clubes, e playoff (eliminatória, semifinais em ida e volta e final).
- Jogos: RSSSF (117 de 117 esperados).
- a ISL passa a ser a única 1ª divisão, com acesso da I-League; playoff de 6 (a eliminatória do 3º ao 6º, as semifinais em ida e volta e a final); o campeão é o ATK Mohun Bagan, vencedor do playoff, como a RSSSF, a ESPN e o anúncio da AIFF ("2022/23 é a última temporada em que o vencedor do playoff é o campeão"; decisão do Guilherme de 23/12/2026); a lista de campeões da Wikipédia dá o título ao Mumbai City, do Shield.
- o 1º da fase de liga (League Winners Shield) foi o Mumbai City.
- campeão: o vencedor do playoff (a final).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 117 placares iguais, 0 diferentes (o ogol tem 117 jogos).
- Matriz de resultados da Wikipédia: 110 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 0 linha(s) diferente(s).

### 2023/24

- Formato: pontos corridos, 12 clubes, e playoff (eliminatória, semifinais em ida e volta e final).
- Jogos: RSSSF (139 de 139 esperados).
- a tabela da Wikipédia dá ao NorthEast United 28-32 em gols; a da RSSSF (30-34) fecha com os jogos, que batem com a matriz de resultados da Wikipédia.
- playoff: Mumbai City venceu a final contra o Mohun Bagan (o campeão é o do Shield, Mohun Bagan).
- campeão: o vencedor do League Winners Shield (1º da fase de liga), pela regra da AIFF para 2023/24 e 2024/25; a RSSSF dá o Mumbai City, que venceu o playoff.
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 138 placares iguais, 0 diferentes (o ogol tem 139 jogos).
- Matriz de resultados da Wikipédia: 131 placares iguais, 0 diferentes.
- Tabelas da RSSSF x Wikipédia: 1 tabela(s) conferida(s), 1 linha(s) diferente(s).
- Diferenças: tabela RSSSF x Wikipédia, Liga, NorthEast United: 22 6-8-8 30-34 x 22 6-8-8 28-32.

### 2024/25

- Formato: pontos corridos, 13 clubes, e playoff (eliminatória, semifinais em ida e volta e final).
- Jogos: RSSSF (163 de 163 esperados).
- playoff: Mohun Bagan venceu a final contra o Bengaluru FC (o campeão é o do Shield, Mohun Bagan).
- campeão: o vencedor do League Winners Shield (o 1º da fase de liga), pela regra da AIFF.
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- RSSSF x ogol: 163 placares iguais, 0 diferentes (o ogol tem 163 jogos).
- Matriz de resultados da Wikipédia: 156 placares iguais, 0 diferentes.

### 2025/26

- Formato: turno único, 14 clubes.
- Jogos: ogol (91 de 91 esperados).
- turno único de 13 rodadas, de fevereiro a maio de 2026, sem playoff (a temporada atrasou: o contrato comercial da liga, o "Master Rights Agreement" da FSDL com a AIFF, venceu em dezembro de 2025 e a concorrência de outubro de 2025 não teve propostas); o Hyderabad FC mudou para Nova Délhi como Sporting Club Delhi.
- 1 jogo(s) que o ogol não tem, pela matriz de resultados da Wikipédia (sem a data).
- jogos pelo ogol (a RSSSF só tem a tabela final).
- NorthEast United x Inter Kashi (2026-05-02): corrigido: mando trocado no ogol (Inter Kashi 2-3 NorthEast United): o site da ISL (indiansuperleague.com, "Parthib Gogoi's late strike helps NorthEast United edge Inter Kashi"), o ESPN e a Outlook India dão NorthEast United 3-2 Inter Kashi em 02/05/2026, no Indira Gandhi Athletic Stadium, em Guwahati, como a matriz de resultados da Wikipédia (30/12/2026).
- Odisha FC x Punjab FC (2026-05-16): corrigido: a data do ESPN (Odisha 2-3 Punjab FC, 16/05/2026, no Pandit Jawaharlal Nehru Stadium, em Fatorda) e da Outlook India (13ª rodada); o jogo fica no lugar de antes na ordem dos ids (30/12/2026).
- campeão: o 1º da tabela (sem playoff).
- Tabelas da RSSSF x jogos: 1 conferida(s), 0 com diferença.
- Matriz de resultados da Wikipédia: 90 placares iguais, 0 diferentes.
