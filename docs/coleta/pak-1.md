# Campeonato Paquistanês (1ª divisão) — coleta de dados

Gerado por `python coleta/pak-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/pak-1/pacote/`.

**Edições:** 62. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: as 62 edições numeradas da lista de campeões da
RSSSF, `pakichamp.html`, de Syed Akber Ali Wahidi e Malik Riaz Hai Naveed, atualizada em 19/11/2025), em duas partes no
mesmo pacote. Campeão e vice: a lista. Títulos: PIA 9, Punjab 8, WAPDA 8, Karachi 6, KRL 5, Pakistan Army 4, Balochistan 3, Allied Bank 3, Sindh 2, Dacca Division 2, Pakistan Railways 2, Crescent Textile Mills 2, East Pakistan 1, Peshawar Division 1, Chittagong Division 1, Habib Bank 1, Quetta Division 1, Pakistan Air Force 1, K-Electric 1.

- **Parte 1, a liga (edições 50 a 62), de 2004 a 2021/22:** National A Division Football League em 2004, Pakistan Premier
  League depois; pontos corridos. Tabela e jogos da RSSSF (2004 com 51 dos 240 jogos pela matriz de resultados da
  Wikipédia, 2 deles com o dia pelo Dawn; 2011 com a tabela da RSSSF e os 240 jogos do Soccerway, que a fecham). 2021/22 abandonada e anulada, sem campeão, com a tabela e os 71 jogos do abandono. Sem
  liga de 2015 a 2018 e de 2019 a 2021.
- **Parte 2, o National Football Championship (edições 1 a 49), de 1948 a 2003:** um torneio por ano em sede única, de
  seleções de província e de divisão e times de departamento. Com os jogos (as fichas dos artigos da Wikipédia, que a
  RSSSF confere quando tem a página): 1957, 1960, 1961/62, 1981 (semifinais e final), 1983 a 1985, 1991 (semifinais e
  final) e 1999 a 2003; com a página da RSSSF: 1975-2 (a final), 1994 (a fase de liga e a final), 1997-1 e 1997-2 (o
  mata-mata); em liga, só com a tabela: 1992/93 e 1993/94; as outras, só o campeão e o vice, com a final quando a lista
  dá o placar (1975-1, 1982 e 1995).
- **Decisões do Guilherme (23/12/2026):** as 4 edições que a PFF não reconhece (1989-1, 1992/93, 1993/94 e 1994, as da
  gestão de Hafiz Salman Butt) entram como oficiais, com a nota; 1975, 1989 e 1997 com duas edições no mesmo ano e os
  rótulos da RSSSF ("1975-1", "1975-2"); as seleções entram como clubes, com as cores juntas como na RSSSF; East
  Pakistan, Dacca e Chittagong com o país BAN; 1948 com o Sindh Red campeão (algumas fontes dão o Karachi Red); 2018/19
  com o KRL campeão oficial (a liga das duas federações), sem os jogos anulados do Ashraf Sugar; os rótulos da lista
  (2008, 2009, 2010, 2011, 2012/13...).

**Fora do pacote:** as copas (National Challenge Cup, PFF Cup, President's Cup), a 2ª divisão (PFF League, B-Division), as
ligas de cidade (Karachi, Lahore), os National Games, a Super Football League de 2007 (franquias), o campeonato regional
da North-West India (1937) e o anúncio de uma liga nova em 2026.

**Fontes:** RSSSF (`data/coleta/pak-1/rsssf/`, pasta `tablesp/`: a lista e as páginas das temporadas; a temporada pelo rótulo
da lista, não pelo título da página: `paki08.html` diz "2008/09" e é a liga de 2008, `paki98.html` é a 1997-2; a liga
lida só no trecho dela, `ler_rsssf.TRECHO`); Wikipédia em inglês (os artigos das 28 temporadas, com as fichas de jogo
do campeonato nacional e a tabela e a matriz de resultados da liga; os artigos dos clubes em
`data/coleta/pak-1/wikipedia/clubes/`); ogol (competição "liga-paquistao", id 703: só 2018/19 e 2021/22 têm o
calendário, e conferem os placares; as outras edições do ogol só têm o campeão, com os rótulos trocados); Soccerway
(`coleta/pak-1/soccerway.py`, `data/coleta/pak-1/soccerway/`: os 240 jogos de 2011, que a RSSSF não tem; fecham a tabela
da RSSSF clube a clube, e os 25 do KRL até 29/11 batem com a página da RSSSF da série invicta do KRL); Dawn (8/9/2004: o
dia de 2 jogos de 2004 da matriz da Wikipédia).

**Clubes:** 74 (6 de Bangladesh). Nome atual, sem "FC", na grafia do artigo da Wikipédia; "Pakistan" na frente dos
times das Forças Armadas, das ferrovias e da polícia (Army, Navy, Air Force, Railways e Police já existem em outros
países); as seleções de divisão com "Division". Identidade pela regra D-29 a (motivos no `coleta/pak-1/clubes_pak.py`):
- as cores das seleções juntas como na RSSSF (Punjab Blue, Red e A = Punjab; Karachi Red, Yellow, Blue e White = Karachi;
  Railway White = Pakistan Railways); o segundo time da mesma seleção no mesmo ano é outro clube, "<seleção> B": o Sindh
  Blue de 1948 (decisão do Guilherme) e, pela mesma regra (do agente), as "Green" de 1997 a 2003 (Punjab B, Sindh B,
  Balochistan B, NWFP B), o East Pakistan Green de 1957, o Karachi Greens e o Punjab Reds de 1960, o Karachi Whites de
  1961/62 e o Karachi Greens de 1984;
- K-Electric = KESC; WAPDA = WAPDA Lahore; PIA = Pakistan Airlines; Afghan Chaman = Afghan Club = Afghan FC; Muslim FC =
  Muslim Club; Wohaib = Wohaib Club = Wohaib FC; Karachi Metropolitan Corporation = KMC = CDGK; Higher Education
  Commission = University Grants Commission; PMC Athletico = Punjab Medical College; Bahawalpur State = Bahawalpur
  Division;
- separados: o Baloch Nushki (de 2009 em diante) e o Baloch Quetta (2004 e 2014/15).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; a vitória dada sem o placar (2000, "awarded to HBL") com
`wo_v`, e o "bt" sem placar (2005) com `vit_m` (código comum (a), 02/01/2027); os jogos anulados (2018/19, o Ashraf Sugar) e o
abandonado de 2021/22 ficam fora. Na liga, os jogos são da RSSSF (2011: do Soccerway); o ogol e a matriz da Wikipédia conferem; o mando é o da
lista da RSSSF (no par com os dois jogos no mesmo mando, a matriz da Wikipédia decide quando bate com os placares e o ogol
não confirma a lista). No campeonato nacional, a fase sai do título da seção do artigo; no mata-mata com jogo de
desempate ("replay", 1957 a 1961/62), o confronto é do vencedor do último jogo. Correções com prova em
`coleta/pak-1/explicacoes.py` (`CONSERTA_TEXTO`, `CORRIGE_RSSSF`, `WIKI_CORRIGE`, `WIKI_FORA`, `FORA_RSSSF`,
`TABELA_RSSSF`). Classificação: na liga, a tabela final da RSSSF com o campeão em cima; no campeonato nacional, o campeão e
o vice da lista e depois a fase alcançada (D-02, D-263; entre os eliminados na mesma fase, os pontos da última fase de
grupos que todos jogaram, por jogo só com grupos de tamanhos diferentes, D-247, depois o saldo e os gols pró); nas edições
só com o campeão, os dois sem números. O dia com "?" da RSSSF ("[Jul 12?]", 2004) fica, com "data incerta (a página:
12/07?)" (D-246). Pontos por vitória tirados
da tabela (2 até 1994; 3 de 1999 em diante). Rebaixados: os que a tabela da RSSSF marca ("Relegated") e os de
`importar.REBAIXADOS` (2004: os 5 que caíram com a liga reduzida a 12; 2011: os 2 abaixo da linha de corte, com a
Wikipédia e a temporada seguinte); sem a marca, com a nota, quem foi readmitido ou teve o rebaixamento revogado
(`importar.NAO_REBAIXADOS`: 2004 Allied Bank e Panther Club, 2006/07 Habib Bank, 2009 PMC Athletico e Baloch Nushki).
Artilheiro: só com a lista final de duas fontes que se conferem, a RSSSF e a Wikipédia (D-75;
`explicacoes.ARTILHEIROS`: 2000, 2003, 2005, 2007/08, 2008, 2009, 2010 e 2012/13); a soma dos autores não serve (uma
fonte só, e o mesmo jogador com o nome inteiro numa ficha e só o sobrenome em outra).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (na liga) e contra a dos grupos (no campeonato nacional);
a tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra o ogol, a matriz da Wikipédia e as fichas.

**Edições sem jogos:** 30 (1948, 1950, 1952, 1953, 1954, 1955, 1956, 1958, 1959, 1962, 1963, 1964/65, 1966, 1968, 1969, 1969/70, 1971, 1972, 1973, 1976, 1978, 1979, 1980, 1986, 1987, 1989-1, 1989-2, 1990, 1992/93, 1993/94).

**Resumo:** 2651 jogos, 2492 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1948 |  | 0 | 0 | 0 | nenhuma | Sindh | Sindh B |
| 1950 |  | 0 | 0 | 0 | nenhuma | Balochistan | Sindh |
| 1952 |  | 0 | 0 | 0 | nenhuma | Punjab | NWFP |
| 1953 |  | 0 | 0 | 0 | nenhuma | Punjab | NWFP |
| 1954 |  | 0 | 0 | 0 | nenhuma | Punjab | Pakistan Railways |
| 1955 |  | 0 | 0 | 0 | nenhuma | Punjab | NWFP |
| 1956 |  | 0 | 0 | 0 | nenhuma | Balochistan | Pakistan Railways |
| 1957 | 12 | 14 | 47 | 37 | Wikipédia | Punjab | East Pakistan |
| 1958 |  | 0 | 0 | 0 | nenhuma | Punjab | Pakistan Railways |
| 1959 |  | 0 | 0 | 0 | nenhuma | Balochistan | East Pakistan |
| 1960 | 13 | 23 | 92 | 80 | Wikipédia | East Pakistan | Karachi |
| 1961/62 | 20 | 23 | 94 | 70 | Wikipédia | Dacca Division | Karachi |
| 1962 |  | 0 | 0 | 0 | nenhuma | Dacca Division | Karachi |
| 1963 |  | 0 | 0 | 0 | nenhuma | Karachi | Pakistan Railways |
| 1964/65 |  | 0 | 0 | 0 | nenhuma | Karachi | Pakistan Railways |
| 1966 |  | 0 | 0 | 0 | nenhuma | Karachi | Pakistan Railways |
| 1968 |  | 0 | 0 | 0 | nenhuma | Peshawar Division | Lahore Division |
| 1969 |  | 0 | 0 | 0 | nenhuma | Pakistan Railways | Karachi |
| 1969/70 |  | 0 | 0 | 0 | nenhuma | Chittagong Division | Peshawar Division |
| 1971 |  | 0 | 0 | 0 | nenhuma | PIA | Karachi |
| 1972 |  | 0 | 0 | 0 | nenhuma | PIA | Peshawar Division |
| 1973 |  | 0 | 0 | 0 | nenhuma | Karachi | Rawalpindi Division |
| 1975-1 |  | 1 | 4 | 0 | RSSSF | PIA | Punjab |
| 1975-2 | 2 | 1 | 4 | 0 | RSSSF | Sindh | Balochistan |
| 1976 |  | 0 | 0 | 0 | nenhuma | PIA | Pakistan Railways |
| 1978 |  | 0 | 0 | 0 | nenhuma | PIA | Sindh |
| 1979 |  | 0 | 0 | 0 | nenhuma | Karachi | PIA |
| 1980 |  | 0 | 0 | 0 | nenhuma | Karachi | Pakistan Army |
| 1981 | 4 | 3 | 6 | 5 | Wikipédia | PIA | Pakistan Air Force |
| 1982 |  | 1 | 1 | 0 | RSSSF | Habib Bank | Pakistan Railways |
| 1983 | 8 | 13 | 35 | 21 | Wikipédia | WAPDA | Habib Bank |
| 1984 | 8 | 18 | 47 | 17 | Wikipédia | Pakistan Railways | WAPDA |
| 1985 | 8 | 4 | 14 | 12 | Wikipédia | Quetta Division | PIA |
| 1986 |  | 0 | 0 | 0 | nenhuma | Pakistan Air Force | PIA |
| 1987 |  | 0 | 0 | 0 | nenhuma | Crescent Textile Mills | Karachi Port Trust |
| 1989-1 |  | 0 | 0 | 0 | nenhuma | Punjab | Pakistan Railways |
| 1989-2 |  | 0 | 0 | 0 | nenhuma | PIA | Sindh Government Press |
| 1990 |  | 0 | 0 | 0 | nenhuma | Punjab | PIA |
| 1991 | 4 | 3 | 6 | 1 | Wikipédia | WAPDA | Habib Bank |
| 1992/93 | 9 | 0 | 0 | 0 | nenhuma | PIA | Pakistan Army |
| 1993/94 | 8 | 0 | 0 | 0 | nenhuma | Pakistan Army | WAPDA |
| 1994 | 8 | 1 | 1 | 0 | RSSSF | Crescent Textile Mills | WAPDA |
| 1995 |  | 1 | 1 | 0 | RSSSF | Pakistan Army | Allied Bank |
| 1997-1 | 9 | 8 | 13 | 0 | RSSSF | Allied Bank | PIA |
| 1997-2 | 8 | 7 | 15 | 0 | RSSSF | PIA | Allied Bank |
| 1999 | 24 | 39 | 144 | 0 | Wikipédia | Allied Bank | Pakistan Navy |
| 2000 | 24 | 39 | 106 | 47 | Wikipédia e RSSSF | Allied Bank | Habib Bank |
| 2001 | 23 | 37 | 106 | 106 | Wikipédia | WAPDA | KRL |
| 2003 | 25 | 42 | 105 | 105 | Wikipédia | WAPDA | Pakistan Army |
| 2004 | 16 | 240 | 869 | 351 | RSSSF e Wikipédia | WAPDA | Pakistan Army |
| 2005 | 12 | 132 | 346 | 277 | RSSSF | Pakistan Army | WAPDA |
| 2006/07 | 11 | 110 | 244 | 160 | RSSSF | Pakistan Army | WAPDA |
| 2007/08 | 14 | 182 | 448 | 404 | RSSSF | WAPDA | Pakistan Army |
| 2008 | 14 | 182 | 487 | 421 | RSSSF | WAPDA | Pakistan Army |
| 2009 | 14 | 182 | 454 | 378 | RSSSF | KRL | Pakistan Army |
| 2010 | 16 | 240 | 615 | 0 | RSSSF | WAPDA | KRL |
| 2011 | 16 | 240 | 564 | 0 | Soccerway | KRL | Afghan Chaman |
| 2012/13 | 16 | 240 | 550 | 0 | RSSSF | KRL | K-Electric |
| 2013/14 | 16 | 240 | 564 | 0 | RSSSF | KRL | K-Electric |
| 2014/15 | 12 | 132 | 308 | 0 | RSSSF | K-Electric | Pakistan Army |
| 2018/19 | 14 | 182 | 399 | 0 | RSSSF | KRL | Pakistan Air Force |
| 2021/22 | 12 | 71 | 203 | 0 | RSSSF | — | — |

## Conferência e observações, edição a edição

### 1948

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 1ª edição, em Karachi, de 28/5 a 5/6 (lista de campeões da RSSSF).
- algumas fontes dão o Karachi Red como campeão; a RSSSF e a Wikipédia dão o Sindh Red (decisão do Guilherme de 23/12/2026); o vice, o Sindh Blue, era o segundo time do Sindh (RSSSF: "the second-string team of Sindh").

### 1950

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 2ª edição, em Quetta, de 4/9 a 12/9 (lista de campeões da RSSSF).

### 1952

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 3ª edição, em Dacca, de 12/2 a 2/3 (lista de campeões da RSSSF).

### 1953

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 4ª edição, em Peshawar, de 21/4 a 3/5 (lista de campeões da RSSSF).

### 1954

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 5ª edição, em Lahore, de 17/10 a 31/10 (lista de campeões da RSSSF).

### 1955

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 6ª edição, em Bahawalpur, de 15/11 a 27/11 (lista de campeões da RSSSF).

### 1956

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 7ª edição, em Karachi, de 20/10 a 11/11 (lista de campeões da RSSSF).

### 1957

- Formato: 12 clubes conhecidos, primeira fase, segunda fase, semifinais, final.
- Jogos: Wikipédia.
- 8ª edição, em Dacca, de 27/10 a 10/11 (lista de campeões da RSSSF).
- 12 clubes, em mata-mata com jogo de desempate no empate; o Pakistan Railways, o Punjab, o Sindh e o Balochistan entraram direto na segunda fase ("received bye"); o NWFP x Bahawalpur Division da primeira fase tem três jogos na Wikipédia (1-0 em 27/10, 1-1 em 29/10 e 3-0 em 31/10, os dois últimos como "Replay" e "Second replay"), e a semifinal East Pakistan x Balochistan, dois (2-3 em 3/11, o jogo da briga da torcida com o árbitro, e 2-1 no desempate de 5/11): vale o último jogo de cada par, como na Wikipédia.
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, fases comuns (isento, D-292)].

### 1958

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 9ª edição, em Multan, de 7/11 a 21/11 (lista de campeões da RSSSF).

### 1959

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 10ª edição, em Hyderabad, de 26/10 a 7/11 (lista de campeões da RSSSF).

### 1960

- Formato: 13 clubes conhecidos, fase eliminatória, fase de grupos (2 grupos), semifinais, final.
- Jogos: Wikipédia.
- 11ª edição, em Karachi, de 6/11 a 27/11 (lista de campeões da RSSSF).
- a fase eliminatória com jogo de desempate no empate, dois grupos de 4 e o mata-mata (com desempate na semifinal); depois do título o campeão jogou uma partida de exibição que não entra.
- grupo 1: a tabela da Wikipédia dá ao Punjab 2 vitórias, 0 empate e 1 derrota, 10-8; as fichas do grupo dão 1-1-1 e 10-9 (Punjab 5-1 NWFP, Karachi 5-2 Punjab e Punjab 3-3 Balochistan), e as linhas dos outros três clubes fecham com as fichas: a linha do Punjab da tabela está errada (os 3-3 com o Balochistan viram 3-2 na linha dele, mas não na do Balochistan); ficam as fichas.
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, última fase de grupos comum (isento, D-268)]; os números somam as tabelas dos grupos (sem o mata-mata).
- Diferenças: tabela, Fase de grupos Grupo 1, Punjab: Wikipédia {'jogos': 3, 'vitorias': 2, 'empates': 0, 'derrotas': 1, 'gols_pro': 10, 'gols_contra': 8}, jogos {'jogos': 3, 'vitorias': 1, 'empates': 1, 'derrotas': 1, 'gols_pro': 10, 'gols_contra': 9}.

### 1961/62

- Formato: 20 clubes conhecidos, primeira fase, segunda fase, quartas de final, semifinais, final.
- Jogos: Wikipédia.
- 12ª edição, em Karachi, de 31/12 a 12/1 (lista de campeões da RSSSF).
- a primeira edição com as seleções de divisão no lugar das de província; mata-mata com jogo de desempate no empate; a Wikipédia põe parte dos jogos da segunda fase sob o título "Second replay".
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, fases comuns (isento, D-292)].

### 1962

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 13ª edição, em Dacca, de 4/12 a 23/12 (lista de campeões da RSSSF).

### 1963

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 14ª edição, em Karachi, de 28/11 a 25/12 (lista de campeões da RSSSF).

### 1964/65

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 15ª edição, em Peshawar, de 8/12 a 9/2 (lista de campeões da RSSSF).

### 1966

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 16ª edição, em Karachi, de 1/11 a 18/11 (lista de campeões da RSSSF).

### 1968

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 17ª edição, em Jessore, de 9/2 a 3/3 (lista de campeões da RSSSF).

### 1969

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 18ª edição, em Lahore, de 1/1 a 23/1 (lista de campeões da RSSSF).

### 1969/70

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 19ª edição, em Comilla, de 8/8 a 14/1 (lista de campeões da RSSSF).

### 1971

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 20ª edição, em Multan, de 22/2 a 16/3 (lista de campeões da RSSSF).

### 1972

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 21ª edição, em Peshawar, de 19/5 a 18/6 (lista de campeões da RSSSF).

### 1973

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 22ª edição, em Karachi, de 2/12 a 25/12 (lista de campeões da RSSSF).

### 1975-1

- Formato: só o campeão e o vice e a final (a RSSSF não tem os jogos nem a tabela).
- Jogos: RSSSF.
- 23ª edição, em Multan, de 21/2 a 9/3 (lista de campeões da RSSSF).

### 1975-2

- Formato: 2 clubes conhecidos, final.
- Jogos: RSSSF.
- 24ª edição, em Quetta, de 17/8 a 5/9 (lista de campeões da RSSSF).
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321).

### 1976

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 25ª edição, em Sukkur, de 30/3 a 11/4 (lista de campeões da RSSSF).

### 1978

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 26ª edição, em Rawalpindi, de 1/3 a 24/3 (lista de campeões da RSSSF).

### 1979

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 27ª edição, em Karachi, de 3/4 a 30/4 (lista de campeões da RSSSF).

### 1980

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 28ª edição, em Faisalabad, de 6/4 a 25/4 (lista de campeões da RSSSF).

### 1981

- Formato: 4 clubes conhecidos, semifinais, final.
- Jogos: Wikipédia.
- 29ª edição, em Peshawar, de 10/4 a 4/5 (lista de campeões da RSSSF).
- a Wikipédia e a RSSSF só têm as semifinais e a final; a fase de grupos (dois grupos) fica sem os jogos.
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha].

### 1982

- Formato: só o campeão e o vice e a final (a RSSSF não tem os jogos nem a tabela).
- Jogos: RSSSF.
- 30ª edição, em Quetta, de 25/4 a 15/5 (lista de campeões da RSSSF).

### 1983

- Formato: 8 clubes conhecidos, fase final (2 grupos), semifinais, final.
- Jogos: Wikipédia.
- 31ª edição, em Lahore, de 18/10 a 18/11 (lista de campeões da RSSSF).
- um jogo de cada grupo sem placar na Wikipédia ("N/A"); a classificação dos grupos é a da tabela da Wikipédia.
- fase final, Grupo A: PIA x Sibi Division sem placar na Wikipédia ("N/A"): não entra.
- fase final, Grupo B: Quetta Division x National Bank of Pakistan sem placar na Wikipédia ("N/A"): não entra.
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]; os números somam as tabelas dos grupos (sem o mata-mata).

### 1984

- Formato: 8 clubes conhecidos, fase classificatória, fase final (2 grupos), semifinais, disputa do 3º lugar, final.
- Jogos: Wikipédia.
- 32ª edição, em Karachi, de 26/10 a 24/11 (lista de campeões da RSSSF).
- a fase classificatória em quatro centros (Sahiwal, Karachi, Peshawar e Quetta), com a final de cada um, e a fase final com dois grupos de 4 e o mata-mata, em Karachi.
- fase classificatória: Pakistan Army x Malakand Division sem placar na Wikipédia ("N/A"): não entra.
- fase classificatória: Karachi x Quetta Division sem placar na Wikipédia ("N/A"): não entra.
- fase final, grupo a: Karachi B x Malakand Division fora: a ficha Karachi Greens 3-1 Malakand Division aparece duas vezes, no grupo A e no grupo B; os dois são do grupo B (a tabela da RSSSF e a da Wikipédia): fica só a do grupo B.
- final, WAPDA x Pakistan Railways: a ficha da Wikipédia dá 0-2 na final; a página da RSSSF ("WAPDA  0-1 Pakistan Railways") e a lista de campeões ("Railways  1-0 W.A.P.D.A.") dão 1-0 para o Railways: fica o placar da RSSSF, sem os autores da ficha.
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: última fase de grupos comum (isento, D-268)]; os números somam as tabelas dos grupos (sem o mata-mata).
- RSSSF: 3 iguais, 0 diferentes.

### 1985

- Formato: 8 clubes conhecidos, fase de grupos (2 grupos), semifinais, disputa do 3º lugar, final.
- Jogos: Wikipédia.
- 33ª edição, em Quetta, de 21/7 a 16/9 (lista de campeões da RSSSF).
- dois grupos de 4 e o mata-mata, em Quetta; a Wikipédia e a RSSSF só têm a tabela dos grupos, sem os jogos.
- fase de grupos, grupo a: só a tabela (sem os 6 jogos).
- fase de grupos, grupo b: só a tabela (sem os 6 jogos).
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]; os números somam as tabelas dos grupos (sem o mata-mata).
- RSSSF: 4 iguais, 0 diferentes.

### 1986

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 34ª edição, em Peshawar, de 19/10 a 19/11 (lista de campeões da RSSSF).

### 1987

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 35ª edição, em Quetta, de 12/4 a 30/6 (lista de campeões da RSSSF).

### 1989-1

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 36ª edição, em Lahore, de 27/3 a 6/4 (lista de campeões da RSSSF).
- a PFF não reconhece esta edição (RSSSF: "the PFF hierarchy do not recognise 4 editions in 1989, 1992, 1993 and 1994 ... denoting them as national leagues initiated by Haafiz Salman Butt and not as national championships"); fica oficial, como na lista e na contagem da RSSSF e da Wikipédia (decisão do Guilherme de 23/12/2026).

### 1989-2

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 37ª edição, em Quetta, de 26/3 a 15/4 (lista de campeões da RSSSF).

### 1990

- Formato: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela).
- Jogos: nenhuma.
- 38ª edição, em Islamabad, de 22/6 a 5/7 (lista de campeões da RSSSF).

### 1991

- Formato: 4 clubes conhecidos, semifinais, final.
- Jogos: Wikipédia.
- 39ª edição, em Lahore, de 16/5 a 31/5 (lista de campeões da RSSSF).
- a Wikipédia só tem as semifinais, a disputa do 3º lugar (sem placar) e a final.
- disputa do 3º lugar: Punjab x PIA sem placar na Wikipédia ("N/A"): não entra.
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha].

### 1992/93

- Formato: pontos corridos, 9 clubes, turno e returno (sem jogos: só a tabela final); 2 pontos por vitória.
- Jogos: nenhuma.
- 40ª edição, em Lahore, de 20/10 a 14/2 (lista de campeões da RSSSF).
- a PFF não reconhece esta edição (RSSSF: "the PFF hierarchy do not recognise 4 editions in 1989, 1992, 1993 and 1994 ... denoting them as national leagues initiated by Haafiz Salman Butt and not as national championships"); fica oficial, como na lista e na contagem da RSSSF e da Wikipédia (decisão do Guilherme de 23/12/2026).
- a 40ª edição em formato de liga ("Final Table"), em Rawalpindi, Karachi e Lahore, de 20/10/1992 a 14/2/1993; a RSSSF e a Wikipédia só têm a tabela final.
- tabela da Wikipédia: 9 iguais, 0 diferentes.

### 1993/94

- Formato: pontos corridos, 8 clubes, três turnos (sem jogos: só a tabela final); 2 pontos por vitória.
- Jogos: nenhuma.
- 41ª edição, em Karachi, de 17/8 a 9/2 (lista de campeões da RSSSF).
- a PFF não reconhece esta edição (RSSSF: "the PFF hierarchy do not recognise 4 editions in 1989, 1992, 1993 and 1994 ... denoting them as national leagues initiated by Haafiz Salman Butt and not as national championships"); fica oficial, como na lista e na contagem da RSSSF e da Wikipédia (decisão do Guilherme de 23/12/2026).
- a 41ª edição em formato de liga, em três turnos (21 jogos por clube), em Quetta, Lahore, Faisalabad, Rawalpindi, Peshawar e Karachi, de 17/8/1993 a 9/2/1994; a RSSSF e a Wikipédia só têm a tabela final.
- tabela da Wikipédia: 8 iguais, 0 diferentes.

### 1994

- Formato: 8 clubes conhecidos, fase de liga (8 clubes, turno único), final.
- Jogos: RSSSF.
- 42ª edição, em Faisalabad, de 16/4 a 9/5 (lista de campeões da RSSSF).
- a PFF não reconhece esta edição (RSSSF: "the PFF hierarchy do not recognise 4 editions in 1989, 1992, 1993 and 1994 ... denoting them as national leagues initiated by Haafiz Salman Butt and not as national championships"); fica oficial, como na lista e na contagem da RSSSF e da Wikipédia (decisão do Guilherme de 23/12/2026).
- a fase de liga (8 clubes em turno único, em Peshawar) e a final entre os dois primeiros (em Faisalabad, 15/5/1994).
- fase de liga: só a tabela (sem os 28 jogos).
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]; os números somam as tabelas dos grupos (sem o mata-mata).

### 1995

- Formato: só o campeão e o vice e a final (a RSSSF não tem os jogos nem a tabela).
- Jogos: RSSSF.
- 43ª edição, em Peshawar, de 18/11 a 3/12 (lista de campeões da RSSSF).

### 1997-1

- Formato: 9 clubes conhecidos, fase de grupos, quartas de final, semifinais, final.
- Jogos: RSSSF.
- 44ª edição, em Sahiwal, de 30/3 a 13/4 (lista de campeões da RSSSF).
- 24 clubes em 8 grupos de 3 e o mata-mata, em Sahiwal; da fase de grupos a RSSSF só tem um resultado ("Known data of league stage: 24 matches, 3 drawn, 92 goals scored").
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, fases comuns (isento, D-292)].
- sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): a RSSSF dá "Topscorer: Zahid Niaz (PIA) 7" (paki97); a Wikipédia não tem o artigo da edição.

### 1997-2

- Formato: 8 clubes conhecidos, quartas de final, semifinais, final.
- Jogos: RSSSF.
- 45ª edição, em Faisalabad, de 4/12 a 21/12 (lista de campeões da RSSSF).
- 24 clubes em 8 grupos de 3 e o mata-mata, em Faisalabad (a página paki98 da RSSSF); da fase de grupos não há os jogos; a final foi decidida nos pênaltis sem prorrogação ("no extra time").
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha].

### 1999

- Formato: 24 clubes conhecidos, fase de grupos (8 grupos), oitavas de final, quartas de final, semifinais, final.
- Jogos: Wikipédia.
- 46ª edição, em Lahore, de 7/5 a 1/6 (lista de campeões da RSSSF).
- 24 clubes em 8 grupos de 3, depois o mata-mata de 16; nenhum jogo tem a data (nem a RSSSF nem a Wikipédia a dão).
- fase de grupos, grupo f: a ordem do grupo é a da RSSSF (NWFP, WAPDA, Pakistan Automobile Corporation); a tabela da Wikipédia dá WAPDA, NWFP, Pakistan Automobile Corporation.
- fase de grupos, grupo g: a ordem do grupo é a da RSSSF (Habib Bank, Balochistan B, Pakistan Police); a tabela da Wikipédia dá Habib Bank, Pakistan Police, Balochistan B.
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]; os números somam as tabelas dos grupos (sem o mata-mata).
- RSSSF: 39 iguais, 0 diferentes.

### 2000

- Formato: 24 clubes conhecidos, fase de grupos (8 grupos), oitavas de final, quartas de final, semifinais, final.
- Jogos: Wikipédia e RSSSF.
- 47ª edição, em Karachi, de 22/7 a 13/8 (lista de campeões da RSSSF).
- 24 clubes (16 de departamento e 8 seleções de província) em 8 grupos de 3, depois o mata-mata de 16.
- grupo A: a tabela da RSSSF (e a da Wikipédia, que a copia) dá 3-4 de gols ao Police e 3-9 ao Punjab Reds; os três jogos do grupo (ABL 6-1 Police, ABL 2-0 Punjab Reds, Police 3-2 Punjab Reds) dão 4-8 e 2-5, e a linha do ABL (8-1) fecha com eles: ficam os jogos.
- semifinais: Pakistan Navy x Habib Bank sem placar na Wikipédia ("awd"): não entra.
- fase de grupos, grupo d: a ordem do grupo é a da RSSSF (PTCL, PIA, NWFP B); a tabela da Wikipédia dá PIA, PTCL, NWFP B.
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]; os números somam as tabelas dos grupos (sem o mata-mata).
- 5 gol(s) com o nome curto da ficha da Wikipédia trocado pelo do link do jogador (D-313: Zaman -> Gohar Zaman).
- RSSSF: 38 iguais, 0 diferentes.
- Diferenças: tabela, Fase de grupos Grupo A, Pakistan Police: Wikipédia {'jogos': 2, 'vitorias': 1, 'empates': 0, 'derrotas': 1, 'gols_pro': 3, 'gols_contra': 4}, jogos {'jogos': 2, 'vitorias': 1, 'empates': 0, 'derrotas': 1, 'gols_pro': 4, 'gols_contra': 8}; tabela, Fase de grupos Grupo A, Punjab: Wikipédia {'jogos': 2, 'vitorias': 0, 'empates': 0, 'derrotas': 2, 'gols_pro': 3, 'gols_contra': 9}, jogos {'jogos': 2, 'vitorias': 0, 'empates': 0, 'derrotas': 2, 'gols_pro': 2, 'gols_contra': 5}.
- Artilheiro: Gohar Zaman (Allied Bank), 7.

### 2001

- Formato: 23 clubes conhecidos, fase de grupos (8 grupos), oitavas de final, quartas de final, semifinais, final.
- Jogos: Wikipédia.
- 48ª edição, em Quetta, de 29/7 a 19/8 (lista de campeões da RSSSF).
- 24 clubes em 8 grupos de 3 (o KMC desistiu: o grupo F ficou com 2), depois o mata-mata de 16; os jogos de exibição antes da fase de grupos ("demonstration matches?") não entram.
- fase de grupos, grupo f: Karachi Metropolitan Corporation desistiu e não jogou (a linha zerada da tabela fica fora).
- fase de grupos, grupo c: a ordem do grupo é a da RSSSF (Punjab, National Bank of Pakistan, Pakistan Navy); a tabela da Wikipédia dá Pakistan Navy, National Bank of Pakistan, Punjab.
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, campanha por jogo]; os números somam as tabelas dos grupos (sem o mata-mata).
- sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): a Wikipédia dá Allah Nawaz (KRL) e Gohar Zaman (Allied Bank), 6 cada; a RSSSF não tem a lista, e os autores dela (31 dos 37 jogos) dão 2 ao Gohar Zaman; a soma dos autores do pacote (106 dos 106 gols) também dá 6 aos dois, mas vem das fichas do mesmo artigo da Wikipédia: uma fonte só (D-324).
- 6 gol(s) com o nome curto da ficha da Wikipédia trocado pelo do link do jogador (D-313: Zaman -> Gohar Zaman).
- RSSSF: 37 iguais, 0 diferentes.

### 2003

- Formato: 25 clubes conhecidos, fase de grupos (8 grupos), oitavas de final, quartas de final, semifinais, final.
- Jogos: Wikipédia.
- 49ª edição, em Bannu, de 25/4 a 18/5 (lista de campeões da RSSSF).
- 25 clubes em 8 grupos (o grupo E com 4: Army, Punjab Red, FATA e CDGK; os outros com 3), depois o mata-mata de 16, em Bannu; o CDGK (o antigo KMC) anunciou a desistência mas jogou.
- classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, campanha por jogo]; os números somam as tabelas dos grupos (sem o mata-mata).
- 5 gol(s) com o nome curto da ficha da Wikipédia trocado pelo do link do jogador (D-313: Hussain -> Imran Hussain).
- 2 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Khuda Bukhsh -> Khuda Bakhsh).
- RSSSF: 42 iguais, 0 diferentes.
- Artilheiro: Imran Hussain (Pakistan Army), 7.

### 2004

- Formato: pontos corridos, 16 clubes, turno e returno.
- Jogos: RSSSF e Wikipédia.
- a primeira liga nacional (National A Division Football League), com 16 clubes em turno e returno; o Allied Bank dissolveu o time em junho e voltou depois (RSSSF: "[*1] ABL disbanded their team in June ...; they meanwhile restored their team and returned playing"); o Naka Muhammadan desistiu antes do jogo de 14/7 e voltou depois.
- a RSSSF tem 189 dos 240 jogos; os 51 que faltam vêm da matriz de resultados da Wikipédia, sem a data (2 deles, o Pakistan Army 6-0 Afghan Club e o Mardan FC 2-5 Naka Muhammadan, com o dia 7/9/2004 pelo Dawn). A tabela da RSSSF não fecha em quatro clubes, por 1 gol ou 1 resultado: o Pakistan Navy 2-0 KPT de 17/9 (a RSSSF dá os dois autores do Navy, Nomi Martin e Abdul Khalid; a matriz da Wikipédia dá 1-1, que fecharia a tabela: Navy 14-11-5, 62-28; KPT 18-7-5, 68-34) e os gols do Naka Muhammadan x Mardan FC (a tabela dá um gol a mais ao Naka, 32-154, e um sofrido a mais ao Mardan, 20-116; a RSSSF dá 2-1 em 6/8 com os três autores, e a matriz dá 3-1 nesse jogo e 2-5 no outro, que a RSSSF não tem): ficam os placares da RSSSF, com os autores; a matriz da Wikipédia também erra o Wohaib 1-0 Panther Club de 6/6 (dá 5-0, e a tabela fecha com 1-0).
- KRL x Pakistan Army (2004-06-08): a lista da RSSSF dá KRL 0-1 Army em 8/6, sem autores; a matriz de resultados da Wikipédia dá 1-0 para o KRL, e com 1-0 a tabela da própria RSSSF fecha nas linhas dos dois clubes (KRL 23-4-3, 98-24; Army 23-5-2, 98-16; com 0-1 seriam 22-4-4 e 24-5-1).
- PTCL x Young Eleven (2004-08-12): a lista da RSSSF dá PTCL 4-1 Young XI DIK em 12/8, sem autores; a matriz da Wikipédia dá 4-2, e com 4-2 a tabela da RSSSF fecha nas linhas dos dois clubes (PTCL 63-29, Young XI 38-90; com 4-1 seriam 63-28 e 37-90).
- Wohaib x Pakistan Navy (2004-09-26): mando trocado (a matriz de resultados da Wikipédia dá Wohaib 0-2 Pakistan Navy; na lista da RSSSF os dois jogos têm o Pakistan Navy na frente).
- Panther Club x Pakistan Navy (2004-10-02): mando trocado (a matriz de resultados da Wikipédia dá Panther Club 1-4 Pakistan Navy; na lista da RSSSF os dois jogos têm o Pakistan Navy na frente).
- Allied Bank x KRL (2004-10-02): mando trocado (a matriz de resultados da Wikipédia dá Allied Bank 1-5 KRL; na lista da RSSSF os dois jogos têm o KRL na frente).
- Wohaib x PTCL (2004-10-01): mando trocado (a matriz de resultados da Wikipédia dá Wohaib 1-4 PTCL; na lista da RSSSF os dois jogos têm o PTCL na frente).
- Pakistan Navy x Afghan Chaman (2004-09-09): mando trocado (a matriz de resultados da Wikipédia dá Pakistan Navy 1-0 Afghan Chaman; na lista da RSSSF os dois jogos têm o Afghan Chaman na frente).
- Allied Bank x PTCL (2004-10-13): mando trocado (a matriz de resultados da Wikipédia dá Allied Bank 0-5 PTCL; na lista da RSSSF os dois jogos têm o PTCL na frente).
- WAPDA x PTCL (2004-10-10): mando trocado (a matriz de resultados da Wikipédia dá WAPDA 1-0 PTCL; na lista da RSSSF os dois jogos têm o PTCL na frente).
- 51 jogo(s) que a RSSSF não tem, pela matriz de resultados da Wikipédia (sem a data).
- Karachi Port Trust: -1 ponto(s) na tabela (RSSSF; punição ou bônus).
- sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): a Wikipédia dá Arif Mehmood (WAPDA), 20 gols; a RSSSF só dá "Eventual topscorer: Arif Mehmood (WAPDA)", sem o número (a lista dela é do começo de setembro: "Topscorers (early Sep)", Imran Hussain 20).
- 18 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Aamir Khan -> Amir Khan; Arif Mahmood -> Arif Mehmood; Khuda Bakpsh -> Khuda Bakhsh; Khuda Bukhsh -> Khuda Bakhsh; Khuda Buksh -> Khuda Bakhsh; Lal Buksh -> Lal Bukhsh).
- 6 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246).
- Wikipédia: 235 iguais, 3 diferentes.
- tabela da Wikipédia: 16 iguais, 0 diferentes.
- Diferenças: 2004-06-06 Wohaib 1-0 Panther Club (Wikipédia 5-0); 2004-08-06 Naka Muhammadan 2-1 Mardan FC (Wikipédia 3-1); 2004-09-17 Pakistan Navy 2-0 Karachi Port Trust (Wikipédia 1-1); tabela, Karachi Port Trust: RSSSF {'jogos': 30, 'vitorias': 18, 'empates': 7, 'derrotas': 5, 'gols_pro': 68, 'gols_contra': 34}, jogos {'jogos': 30, 'vitorias': 18, 'empates': 6, 'derrotas': 6, 'gols_pro': 67, 'gols_contra': 35}; tabela, Pakistan Navy: RSSSF {'jogos': 30, 'vitorias': 14, 'empates': 11, 'derrotas': 5, 'gols_pro': 62, 'gols_contra': 28}, jogos {'jogos': 30, 'vitorias': 15, 'empates': 10, 'derrotas': 5, 'gols_pro': 63, 'gols_contra': 27}; tabela, Naka Muhammadan: RSSSF {'jogos': 30, 'vitorias': 5, 'empates': 0, 'derrotas': 25, 'gols_pro': 32, 'gols_contra': 154}, jogos {'jogos': 30, 'vitorias': 5, 'empates': 0, 'derrotas': 25, 'gols_pro': 31, 'gols_contra': 154}; tabela, Mardan FC: RSSSF {'jogos': 30, 'vitorias': 3, 'empates': 1, 'derrotas': 26, 'gols_pro': 20, 'gols_contra': 116}, jogos {'jogos': 30, 'vitorias': 3, 'empates': 1, 'derrotas': 26, 'gols_pro': 20, 'gols_contra': 115}.

### 2005

- Formato: pontos corridos, 12 clubes, turno e returno.
- Jogos: RSSSF.
- a RSSSF tem os 132 jogos (o segundo PTCL x WAPDA, de 13/10, entrou em 30/12/2026: a sigla "wAPDA" em minúscula impedia a leitura; com ele a tabela da RSSSF fecha com os jogos); o Afghan Club x Panther Club ("bt", "missing goals of 1 match") entra só com o vencedor; a tabela da Wikipédia dá 24-26 de gols ao Habib Bank (a RSSSF 24-36).
- correção na página da RSSSF: o WAPDA 1-2 PTCL de 13/10/2005 vem com a sigla em minúscula ("wAPDA") e não era lido: é o segundo PTCL x WAPDA, que faltava (com ele a lista tem os 132 jogos e a tabela da RSSSF fecha nas linhas dos dois clubes); o mando é o da lista (os dois jogos do par com o WAPDA na frente; nenhuma outra fonte tem o jogo).
- 13 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Abdul Qayyam -> Abdul Qayyum; Arif Mahmood -> Arif Mehmood; Basjir Ahmed -> Bashir Ahmed; Khuda Bukhsh -> Khuda Bakhsh; Khuda Buksh -> Khuda Bakhsh; Mohammad Amin -> Muhammad Amin; Mohammad Ashraf -> Muhammad Ashraf; Mohammad Essa -> Muhammad Essa; Mohammad Ijaz -> Muhammad Ejaz; Mohammad Jan -> Muhammad Jan; Muhammad Ijaz -> Muhammad Ejaz; Qurvan Ali -> Qurban Ali).
- tabela da Wikipédia: 11 iguais, 1 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Habib Bank: 22 7-5-10 24-36 x 22 7-5-10 24-26.
- Artilheiro: Imran Hussain (Pakistan Army), 21.

### 2006/07

- Formato: pontos corridos, 11 clubes, turno e returno.
- Jogos: RSSSF.
- sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): só a Wikipédia (Arif Mehmood, WAPDA, 14 gols); a RSSSF não tem a lista.
- 1 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Sitraj Uddin -> Siraj Uddin).
- tabela da Wikipédia: 11 iguais, 0 diferentes.

### 2007/08

- Formato: pontos corridos, 14 clubes, turno e returno.
- Jogos: RSSSF.
- a tabela da Wikipédia dá ao Pakistan Railways 4-7-15, 22-51 (a RSSSF 5-6-15, 23-49, que fecha com os jogos).
- correção na página da RSSSF: o fim da nota do Afghan x NBP de 28/1/2008 ("not played due to heavy snowfall; awarded 0-0") vem na coluna da direita da linha de baixo, a do WAPDA 2-1 Army: a nota volta para o jogo dela.
- 12 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Haroon Yousuf -> Haroon Yousof; Jaded Khan -> Jadeed Khan; Mahmood Khan -> Mehmood Khan; Michael Nasih -> Michael Masih; Naimatullah -> Naimat Ullah; Naseer Ahmad -> Naseer Ahmed; Nasr ullah Khan -> Nasr Ullah Khan; Nasrullah Khan -> Nasr Ullah Khan; Nomi Martin Gil -> Nomi Martin Gill; Qader Ahmed -> Qadeer Ahmed; Sajjad Ahmad -> Sajjad Ahmed; Sana ullah -> Sana Ullah).
- tabela da Wikipédia: 13 iguais, 1 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Pakistan Railways: 26 5-6-15 23-49 x 26 4-7-15 22-51.
- Artilheiro: Arif Mehmood (WAPDA), 21.

### 2008

- Formato: pontos corridos, 14 clubes, turno e returno.
- Jogos: RSSSF.
- 23 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Amer Hamza -> Amir Hamza; Asmat ullah -> Asmat Ullah; Haji Ahmad Shah -> Haji Ahmed Shah; Haroon Yousuf -> Haroon Yousof; Haroon Yusuf -> Haroon Yousof; Hayat ullah -> Hayat Ullah; Hayatuallah -> Hayat Ullah; Khayyal Muhammad -> Khayal Muhammad; Mahmood Khan -> Mehmood Khan; Mohammad Akmal -> Muhammad Akmal; Mohammad Bakhsh -> Muhammad Bakhsh; Mohammad Essa -> Muhammad Essa; Muhammad Shazad -> Muhammad Shahzad; Muhammasd Ishtiaq -> Muhammad Ishtiaq; Muneer Ahmad -> Muneer Ahmed; Muzammal Hussain -> Muzammil Hussain; Shakir Laskari -> Shakir Lashari; Tanveer Ul Hassnain -> Tanveerul Hassnain; Tanveer ul Hassnain -> Tanveerul Hassnain; Tanveer-ul Hassnain -> Tanveerul Hassnain).
- tabela da Wikipédia: 14 iguais, 0 diferentes.
- Artilheiro: Muhammad Rasool (KRL), 22.

### 2009

- Formato: pontos corridos, 14 clubes, turno e returno.
- Jogos: RSSSF.
- a matriz de resultados da Wikipédia difere da RSSSF em 5 placares; em três deles dá 0-3 (Baloch Nushki x Habib Bank, Baloch Nushki x Pak Elektron, Afghan x PMC Athletico), onde a RSSSF dá o placar de campo (0-0, 1-0 e 2-1); a tabela da RSSSF fecha com os jogos da RSSSF, que ficam.
- 12 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Akhter Mamil -> Akhtar Mamil; Ansar Abbass -> Ansar Abbas; Asif Mahmood -> Asif Mehmood; Asmatullah -> Asmat Ullah; Haroon Yousuf -> Haroon Yousof; Mohammad Essa -> Muhammad Essa; Muhammad Aadil -> Muhammad Adil; Muhammad bin Younos -> Muhammad bin Younus; Nasr ullah Khan -> Nasr Ullah Khan; Shirjeel Vicky -> Sharjeel Vicky).
- Wikipédia: 157 iguais, 5 diferentes.
- tabela da Wikipédia: 14 iguais, 0 diferentes.
- Diferenças: 2009-10-14 Baloch Nushki 0-0 Habib Bank (Wikipédia 0-3); 2009-10-15 K-Electric 0-1 Karachi Port Trust (Wikipédia 1-2); 2009-11-23 PIA 3-0 Pak Elektron (Wikipédia 3-3); 2009-12-07 Baloch Nushki 1-0 Pak Elektron (Wikipédia 0-3); 2009-12-07 Afghan Chaman 2-1 PMC Athletico (Wikipédia 0-3).
- Artilheiro: Arif Mehmood (WAPDA), 20.

### 2010

- Formato: pontos corridos, 16 clubes, turno e returno.
- Jogos: RSSSF.
- a matriz da Wikipédia difere da RSSSF em 3 placares e a tabela da Wikipédia dá 20-36 de gols ao Sui Southern Gas (a RSSSF 36-72); a tabela da RSSSF fecha com os jogos da RSSSF, que ficam.
- Wikipédia: 229 iguais, 3 diferentes.
- tabela da Wikipédia: 15 iguais, 1 diferentes.
- Diferenças: 2010-10-22 Pakistan Army 2-0 Afghan Chaman (Wikipédia 1-0); 2010-12-27 K-Electric 0-1 KRL (Wikipédia 1-0); 2010-12-30 K-Electric 2-1 WAPDA (Wikipédia 0-2); tabela RSSSF x Wikipédia, Sui Southern Gas: 30 5-5-20 36-72 x 30 5-5-20 20-36.
- Artilheiro: Arif Mehmood (WAPDA), 21.

### 2011

- Formato: pontos corridos, 16 clubes, turno e returno.
- Jogos: Soccerway.
- a RSSSF só tem a tabela final; os 240 jogos são do Soccerway (pendência de fonte, 30/12/2026), com a data, e fecham a tabela da RSSSF clube a clube; os 25 jogos do KRL de 6/7 a 29/11 batem no dia, no mando e no placar com a página da RSSSF da série invicta do KRL ("KRL's series of 32 matches unbeaten in the Pakistani League", miscellaneous/unb-krl-32.html).
- a RSSSF só tem a tabela; a da Wikipédia difere em 6 clubes por 1 ou 2 gols (KRL 56-10 x 54-9, WAPDA 41-25 x 40-23...); fica a da RSSSF.
- sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): só a Wikipédia (Jadeed Khan, Afghan Chaman, 22 gols); a RSSSF só tem a tabela final.
- tabela da Wikipédia: 10 iguais, 6 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, KRL: 30 24-5-1 54-9 x 30 24-5-1 56-10; tabela RSSSF x Wikipédia, WAPDA: 30 15-7-8 40-23 x 30 15-7-8 41-25; tabela RSSSF x Wikipédia, PIA: 30 14-7-9 49-33 x 30 14-7-9 50-33; tabela RSSSF x Wikipédia, Habib Bank: 30 10-10-10 34-31 x 30 10-10-10 34-29; tabela RSSSF x Wikipédia, Karachi Port Trust: 30 9-5-16 40-58 x 30 9-5-16 38-58; tabela RSSSF x Wikipédia, Pakistan Police: 30 7-3-20 28-62 x 30 7-3-20 28-63.

### 2012/13

- Formato: pontos corridos, 16 clubes, turno e returno.
- Jogos: RSSSF.
- a tabela da Wikipédia dá 22-29 de gols ao Zarai Taraqiati (a RSSSF 22-39, que fecha com os jogos).
- Wikipédia: 222 iguais, 0 diferentes.
- tabela da Wikipédia: 15 iguais, 1 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Zarai Taraqiati Bank: 30 6-9-15 22-39 x 30 6-9-15 22-29.
- Artilheiro: Kaleemullah (KRL), 35.

### 2013/14

- Formato: pontos corridos, 16 clubes, turno e returno.
- Jogos: RSSSF.
- a tabela da Wikipédia difere da RSSSF em 11 clubes (1 a 3 gols ou um resultado); a da RSSSF fecha com os 240 jogos da RSSSF e fica.
- sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): só a Wikipédia (Muhammad Bin Younus, Karachi Port Trust, 27 gols); a RSSSF não tem a lista.
- tabela da Wikipédia: 5 iguais, 11 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, KRL: 30 21-6-3 53-9 x 30 20-6-4 52-10; tabela RSSSF x Wikipédia, WAPDA: 30 17-12-1 42-14 x 30 17-12-1 43-14; tabela RSSSF x Wikipédia, Pakistan Air Force: 30 15-8-7 44-26 x 30 14-8-8 41-29; tabela RSSSF x Wikipédia, Pakistan Army: 30 13-10-7 36-23 x 30 13-9-8 35-23; tabela RSSSF x Wikipédia, Muslim FC: 30 12-8-10 34-32 x 30 12-8-10 33-32; tabela RSSSF x Wikipédia, Karachi Port Trust: 30 10-8-12 63-51 x 30 11-7-12 63-50; tabela RSSSF x Wikipédia, Afghan Chaman: 30 9-9-12 37-38 x 30 9-9-12 35-36; tabela RSSSF x Wikipédia, Pakistan Navy: 30 9-8-13 28-36 x 30 9-8-13 28-37; tabela RSSSF x Wikipédia, Pak Afghan Clearing: 30 4-12-14 24-47 x 30 4-12-14 22-45; tabela RSSSF x Wikipédia, Lyallpur FC: 30 5-8-17 24-48 x 30 6-8-16 27-45; tabela RSSSF x Wikipédia, Baloch Nushki: 30 5-5-20 20-60 x 30 5-5-20 21-58.

### 2014/15

- Formato: pontos corridos, 12 clubes, turno e returno.
- Jogos: RSSSF.
- a matriz de resultados da Wikipédia difere da RSSSF em 12 placares e a tabela da Wikipédia dá 29-28 ao KPT e 13-25 ao Pakistan Railways (a RSSSF 29-38 e 13-45); a tabela da RSSSF fecha com os 132 jogos da RSSSF, que ficam.
- sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): só a Wikipédia (Muhammad Rasool, 22 gols); a RSSSF não tem a lista.
- Wikipédia: 120 iguais, 12 diferentes.
- tabela da Wikipédia: 10 iguais, 2 diferentes.
- Diferenças: 2014-09-21 Baloch Quetta 0-3 Muslim FC (Wikipédia 2-2); 2014-09-21 PIA 0-2 Karachi Port Trust (Wikipédia 2-0); 2014-09-23 WAPDA 1-1 Pakistan Air Force (Wikipédia 4-0); 2014-09-26 WAPDA 0-0 Pakistan Railways (Wikipédia 0-2); 2014-10-16 WAPDA 0-2 National Bank of Pakistan (Wikipédia 1-2); 2014-10-17 Pakistan Railways 1-1 Karachi Port Trust (Wikipédia 2-0); 2014-10-19 WAPDA 0-0 Karachi Port Trust (Wikipédia 2-0); 2014-10-20 Pakistan Railways 0-0 National Bank of Pakistan (Wikipédia 1-2); 2014-11-15 Muslim FC 0-3 Pakistan Army (Wikipédia 0-1); 2014-11-22 WAPDA 4-0 PIA (Wikipédia 0-1); 2014-12-19 Afghan Chaman 2-2 PIA (Wikipédia 3-0); 2015-01-20 National Bank of Pakistan 0-1 Pakistan Army (Wikipédia 0-3); tabela RSSSF x Wikipédia, Karachi Port Trust: 22 9-2-11 29-38 x 22 9-2-11 29-28; tabela RSSSF x Wikipédia, Pakistan Railways: 22 1-7-14 13-45 x 22 1-7-14 13-25.

### 2018/19

- Formato: pontos corridos, 14 clubes, turno e returno.
- Jogos: RSSSF.
- a liga foi organizada pela PFF de Faisal Saleh Hayat, numa época de duas federações rivais; a RSSSF e a Wikipédia dão o título ao KRL (51 pontos, saldo +28; o PAF também fez 51, com +27), e a FIFA e a AFC teriam deixado de reconhecê-la; fica oficial (decisão do Guilherme de 23/12/2026).
- o Ashraf Sugar Mills desistiu depois de 10 jogos e todos os resultados dele foram anulados (RSSSF: "withdrew; all results annulled"): fica fora da tabela e dos jogos; o PIA desistiu antes do começo (os jogos dele, "n/p", não entram); título no saldo de gols (KRL 51 pontos e +28, PAF 51 e +27).
- a matriz de resultados da Wikipédia difere da RSSSF em 6 placares: em três pares (KRL x Navy, NBP x Afghan e Army x Baloch Nushki, em 16/11/2018 e em 1 e 2/1/2019) a RSSSF e o ogol dão os dois jogos com o mesmo mandante, e a matriz põe um deles no outro mando; nos outros três a matriz erra (a tabela da RSSSF e o ogol fecham com a RSSSF).
- sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): só a Wikipédia (Ansar Abbas, 15 gols, com a tabela "updated 13 January 2019"); a RSSSF não tem a lista.
- ogol: 182 iguais, 0 diferentes.
- Wikipédia: 176 iguais, 6 diferentes.
- tabela da Wikipédia: 14 iguais, 0 diferentes.
- Diferenças: 2018-09-28 Sui Southern Gas 0-0 Civil Aviation Authority (Wikipédia 1-1); 2018-11-16 KRL 3-0 Pakistan Navy (Wikipédia 0-1); 2018-11-16 National Bank of Pakistan 1-0 Afghan Chaman (Wikipédia 0-1); 2018-11-16 Pakistan Army 5-0 Baloch Nushki (Wikipédia 1-0); 2018-12-25 Baloch Nushki 0-4 Sui Northern Gas (Wikipédia 0-0); 2019-01-06 Baloch Nushki 0-3 WAPDA (Wikipédia 0-2).

### 2021/22

- Formato: pontos corridos, 12 clubes (abandonada).
- Jogos: RSSSF.
- o KESC (K-Electric), o NBP e o Afghan FC desistiram antes do começo; a liga parou em novembro de 2021 e foi anulada; o Pakistan Army x Pakistan Navy de 30/8 (o "abd" da RSSSF) foi abandonado com 1 a 1 por falta de luz e não entra (a tabela do abandono não o conta).
- sem campeão: a liga foi abandonada em novembro de 2021 e anulada (RSSSF: "abandoned"; "league apparently abandoned"); a classificação é a tabela no momento do abandono.
- ogol: 71 iguais, 0 diferentes.
- tabela da Wikipédia: 12 iguais, 0 diferentes.
