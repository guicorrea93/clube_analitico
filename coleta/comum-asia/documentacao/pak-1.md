# Campeonato Paquistanês (`pak-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/pak-1/pacote/`, do código `coleta/pak-1/` e do relatório `docs/coleta/pak-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 62, de 1948 a 2021/22; 30 sem jogos.
- **Jogos:** 2651 (2649 com placar); **gols:** 6892; **gols com autor:** 2492 (36%); **cartões:** 0.
- **Clubes:** 74; **artilheiros:** 8 edições com artilheiro (8 linhas, com empates).
- **Classificação final:** 62 edições; **tabelas publicadas guardadas para conferência:** 336 linhas.
- **No banco:** sim; **último commit do pacote:** 01d54569.
- **Observação da competição:** o National Football Championship de 1948 a 2003 (torneio anual em sede única, de seleções de província e de divisão e times de departamento; edições 1 a 49, com duas em 1975, 1989 e 1997) e a liga nacional de 2004 a 2021/22 (National A Division Football League em 2004, Pakistan Premier League depois; edições 50 a 62): as 62 edições da lista da RSSSF; 2021/22 abandonada, sem campeão; de 1948 a 1991 quase só o campeão e o vice

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 62. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: as 62 edições numeradas da lista de campeões da RSSSF, `pakichamp.html`, de Syed Akber Ali Wahidi e Malik Riaz Hai Naveed, atualizada em 19/11/2025), em duas partes no mesmo pacote. Campeão e vice: a lista. Títulos: PIA 9, Punjab 8, WAPDA 8, Karachi 6, KRL 5, Pakistan Army 4, Balochistan 3, Allied Bank 3, Sindh 2, Dacca Division 2, Pakistan Railways 2, Crescent Textile Mills 2, East Pakistan 1, Peshawar Division 1, Chittagong Division 1, Habib Bank 1, Quetta Division 1, Pakistan Air Force 1, K-Electric 1.

**Fontes:** RSSSF (`data/coleta/pak-1/rsssf/`, pasta `tablesp/`: a lista e as páginas das temporadas; a temporada pelo rótulo da lista, não pelo título da página: `paki08.html` diz "2008/09" e é a liga de 2008, `paki98.html` é a 1997-2; a liga lida só no trecho dela, `ler_rsssf.TRECHO`); Wikipédia em inglês (os artigos das 28 temporadas, com as fichas de jogo do campeonato nacional e a tabela e a matriz de resultados da liga; os artigos dos clubes em `data/coleta/pak-1/wikipedia/clubes/`); ogol (competição "liga-paquistao", id 703: só 2018/19 e 2021/22 têm o calendário, e conferem os placares; as outras edições do ogol só têm o campeão, com os rótulos trocados); Soccerway (`coleta/pak-1/soccerway.py`, `data/coleta/pak-1/soccerway/`: os 240 jogos de 2011, que a RSSSF não tem; fecham a tabela da RSSSF clube a clube, e os 25 do KRL até 29/11 batem com a página da RSSSF da série invicta do KRL); Dawn (8/9/2004: o dia de 2 jogos de 2004 da matriz da Wikipédia).

**Clubes:** 74 (6 de Bangladesh). Nome atual, sem "FC", na grafia do artigo da Wikipédia; "Pakistan" na frente dos times das Forças Armadas, das ferrovias e da polícia (Army, Navy, Air Force, Railways e Police já existem em outros países); as seleções de divisão com "Division". Identidade pela regra D-29 a (motivos no `coleta/pak-1/clubes_pak.py`): - as cores das seleções juntas como na RSSSF (Punjab Blue, Red e A = Punjab; Karachi Red, Yellow, Blue e White = Karachi; Railway White = Pakistan Railways); o segundo time da mesma seleção no mesmo ano é outro clube, "<seleção> B": o Sindh Blue de 1948 (decisão do Guilherme) e, pela mesma regra (do agente), as "Green" de 1997 a 2003 (Punjab B, Sindh B, Balochistan B, NWFP B), o East Pakistan Green de 1957, o Karachi Greens e o Punjab Reds de 1960, o Karachi Whites de 1961/62 e o Karachi Greens de 1984; - K-Electric = KESC; WAPDA = WAPDA Lahore; PIA = Pakistan Airlines; Afghan Chaman = Afghan Club = Afghan FC; Muslim FC = Muslim Club; Wohaib = Wohaib Club = Wohaib FC; Karachi Metropolitan Corporation = KMC = CDGK; Higher Education Commission = University Grants Commission; PMC Athletico = Punjab Medical College; Bahawalpur State = Bahawalpur Division; - separados: o Baloch Nushki (de 2009 em diante) e o Baloch Quetta (2004 e 2014/15).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; a vitória dada sem o placar (2000, "awarded to HBL") com `wo_v`, e o "bt" sem placar (2005) com `vit_m` (código comum (a), 02/01/2027); os jogos anulados (2018/19, o Ashraf Sugar) e o abandonado de 2021/22 ficam fora. Na liga, os jogos são da RSSSF (2011: do Soccerway); o ogol e a matriz da Wikipédia conferem; o mando é o da lista da RSSSF (no par com os dois jogos no mesmo mando, a matriz da Wikipédia decide quando bate com os placares e o ogol não confirma a lista). No campeonato nacional, a fase sai do título da seção do artigo; no mata-mata com jogo de desempate ("replay", 1957 a 1961/62), o confronto é do vencedor do último jogo. Correções com prova em `coleta/pak-1/explicacoes.py` (`CONSERTA_TEXTO`, `CORRIGE_RSSSF`, `WIKI_CORRIGE`, `WIKI_FORA`, `FORA_RSSSF`, `TABELA_RSSSF`). Classificação: na liga, a tabela final da RSSSF com o campeão em cima; no campeonato nacional, o campeão e o vice da lista e depois a fase alcançada (D-02, D-263; entre os eliminados na mesma fase, os pontos da última fase de grupos que todos jogaram, por jogo só com grupos de tamanhos diferentes, D-247, depois o saldo e os gols pró); nas edições só com o campeão, os dois sem números. O dia com "?" da RSSSF ("[Jul 12?]", 2004) fica, com "data incerta (a página: 12/07?)" (D-246). Pontos por vitória tirados da tabela (2 até 1994; 3 de 1999 em diante). Rebaixados: os que a tabela da RSSSF marca ("Relegated") e os de `importar.REBAIXADOS` (2004: os 5 que caíram com a liga reduzida a 12; 2011: os 2 abaixo da linha de corte, com a Wikipédia e a temporada seguinte); sem a marca, com a nota, quem foi readmitido ou teve o rebaixamento revogado (`importar.NAO_REBAIXADOS`: 2004 Allied Bank e Panther Club, 2006/07 Habib Bank, 2009 PMC Athletico e Baloch Nushki). Artilheiro: só com a lista final de duas fontes que se conferem, a RSSSF e a Wikipédia (D-75; `explicacoes.ARTILHEIROS`: 2000, 2003, 2005, 2007/08, 2008, 2009, 2010 e 2012/13); a soma dos autores não serve (uma fonte só, e o mesmo jogador com o nome inteiro numa ficha e só o sobrenome em outra).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 17.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 1960, 2000, 2004.
- **Edições sem tabela para conferir** (42): 1948, 1950, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1961/62, 1962, 1963, 1964/65, 1966, 1968, 1969, 1969/70, 1971, 1972, 1973, 1975-1, 1975-2, 1976, 1978, 1979, 1980, 1981, 1982, 1985, 1986, 1987, 1989-1, 1989-2, 1990, 1991, 1992/93, 1993/94, 1994, 1995, 1997-1, 1997-2.
- **Edições com menos jogos que o esperado:** 1985 (4 de 16), 1994 (1 de 29).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1940s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 9 | 14 | 100% | 0% | 0% | 0% | 0% | 0% | 79% | 0.0 |
| 1960s | 9 | 46 | 100% | 0% | 0% | 0% | 0% | 0% | 81% | 0.0 |
| 1970s | 8 | 2 | 50% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 39 | 18% | 0% | 0% | 0% | 0% | 0% | 53% | 0.0 |
| 1990s | 9 | 59 | 7% | 0% | 0% | 0% | 0% | 0% | 1% | 0.0 |
| 2000s | 9 | 1146 | 93% | 0% | 0% | 0% | 0% | 0% | 71% | 0.0 |
| 2010s | 6 | 1274 | 99% | 0% | 14% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1 | 71 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1948 a 1956:  clubes
- 1957: 12 clubes
- 1958 a 1959:  clubes
- 1960: 13 clubes
- 1961/62: 20 clubes
- 1962 a 1975-1:  clubes
- 1975-2: 2 clubes
- 1976 a 1980:  clubes
- 1981: 4 clubes
- 1982:  clubes
- 1983 a 1985: 8 clubes
- 1986 a 1990:  clubes
- 1991: 4 clubes
- 1992/93: 9 clubes
- 1993/94 a 1994: 8 clubes
- 1995:  clubes
- 1997-1: 9 clubes
- 1997-2: 8 clubes
- 1999 a 2000: 24 clubes
- 2001: 23 clubes
- 2003: 25 clubes
- 2004: 16 clubes
- 2005: 12 clubes
- 2006/07: 11 clubes
- 2007/08 a 2009: 14 clubes
- 2010 a 2013/14: 16 clubes
- 2014/15: 12 clubes
- 2018/19: 14 clubes
- 2021/22: 12 clubes

**Pontos por vitória:**

- 1948 a 1959: 
- 1960: 2
- 1961/62 a 1982: 
- 1983 a 1985: 2
- 1986 a 1991: 
- 1992/93 a 1994: 2
- 1995 a 1997-2: 
- 1999 a 2021/22: 3

**Nome oficial:**

- 1948 a 1973: National Football Championship <ano>
- 1975-1: National Football Championship <ano>-1
- 1975-2: National Football Championship <ano>-2
- 1976 a 1987: National Football Championship <ano>
- 1989-1: National Football Championship <ano>-1
- 1989-2: National Football Championship <ano>-2
- 1990 a 1995: National Football Championship <ano>
- 1997-1: National Football Championship <ano>-1
- 1997-2: National Football Championship <ano>-2
- 1999 a 2003: National Football Championship <ano>
- 2004: National A Division Football League <ano>
- 2005 a 2021/22: Pakistan Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1948 a 1956: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela)
- 1957: 12 clubes conhecidos, primeira fase, segunda fase, semifinais, final
- 1958 a 1959: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela)
- 1960: 13 clubes conhecidos, fase eliminatória, fase de grupos (2 grupos), semifinais, final
- 1961/62: 20 clubes conhecidos, primeira fase, segunda fase, quartas de final, semifinais, final
- 1962 a 1973: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela)
- 1975-1: só o campeão e o vice e a final (a RSSSF não tem os jogos nem a tabela)
- 1975-2: 2 clubes conhecidos, final
- 1976 a 1980: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela)
- 1981: 4 clubes conhecidos, semifinais, final
- 1982: só o campeão e o vice e a final (a RSSSF não tem os jogos nem a tabela)
- 1983: 8 clubes conhecidos, fase final (2 grupos), semifinais, final
- 1984: 8 clubes conhecidos, fase classificatória, fase final (2 grupos), semifinais, disputa do 3º lugar, final
- 1985: 8 clubes conhecidos, fase de grupos (2 grupos), semifinais, disputa do 3º lugar, final
- 1986 a 1990: só o campeão e o vice (a RSSSF não tem os jogos nem a tabela)
- 1991: 4 clubes conhecidos, semifinais, final
- 1992/93: pontos corridos, 9 clubes, turno e returno (sem jogos: só a tabela final); 2 pontos por vitória
- 1993/94: pontos corridos, 8 clubes, três turnos (sem jogos: só a tabela final); 2 pontos por vitória
- 1994: 8 clubes conhecidos, fase de liga (8 clubes, turno único), final
- 1995: só o campeão e o vice e a final (a RSSSF não tem os jogos nem a tabela)
- 1997-1: 9 clubes conhecidos, fase de grupos, quartas de final, semifinais, final
- 1997-2: 8 clubes conhecidos, quartas de final, semifinais, final
- 1999 a 2000: 24 clubes conhecidos, fase de grupos (8 grupos), oitavas de final, quartas de final, semifinais, final
- 2001: 23 clubes conhecidos, fase de grupos (8 grupos), oitavas de final, quartas de final, semifinais, final
- 2003: 25 clubes conhecidos, fase de grupos (8 grupos), oitavas de final, quartas de final, semifinais, final
- 2004: pontos corridos, 16 clubes, turno e returno
- 2005: pontos corridos, 12 clubes, turno e returno
- 2006/07: pontos corridos, 11 clubes, turno e returno
- 2007/08 a 2009: pontos corridos, 14 clubes, turno e returno
- 2010 a 2013/14: pontos corridos, 16 clubes, turno e returno
- 2014/15: pontos corridos, 12 clubes, turno e returno
- 2018/19: pontos corridos, 14 clubes, turno e returno
- 2021/22: pontos corridos, 12 clubes (abandonada)

**Fases e grupos de cada edição com mais de uma fase:**

- 1957: Primeira fase (mata_mata, jogo_unico); Segunda fase (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1960: Fase eliminatória (mata_mata, jogo_unico); Fase de grupos (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1961/62: Primeira fase (mata_mata, jogo_unico); Segunda fase (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1981: Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1983: Fase final (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1984: Fase classificatória (mata_mata, jogo_unico); Fase final (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1985: Fase de grupos (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1991: Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1994: Fase de liga (liga); Final (mata_mata, jogo_unico)
- 1997-1: Fase de grupos (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1997-2: Quartas de final (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1999: Fase de grupos (grupos, 8 grupos); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2000: Fase de grupos (grupos, 8 grupos); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2001: Fase de grupos (grupos, 8 grupos); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2003: Fase de grupos (grupos, 8 grupos); Oitavas de final (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 50 edições
- Wikipédia: 12 edições

**Observações das edições:**

- 1948: 1ª edição, em Karachi, de 28/5 a 5/6 (lista de campeões da RSSSF); algumas fontes dão o Karachi Red como campeão; a RSSSF e a Wikipédia dão o Sindh Red (decisão do Guilherme de 23/12/2026); o vice, o Sindh Blue, era o segundo time do Sindh (RSSSF: "the second-string team of Sindh")
- 1950: 2ª edição, em Quetta, de 4/9 a 12/9 (lista de campeões da RSSSF)
- 1952: 3ª edição, em Dacca, de 12/2 a 2/3 (lista de campeões da RSSSF)
- 1953: 4ª edição, em Peshawar, de 21/4 a 3/5 (lista de campeões da RSSSF)
- 1954: 5ª edição, em Lahore, de 17/10 a 31/10 (lista de campeões da RSSSF)
- 1955: 6ª edição, em Bahawalpur, de 15/11 a 27/11 (lista de campeões da RSSSF)
- 1956: 7ª edição, em Karachi, de 20/10 a 11/11 (lista de campeões da RSSSF)
- 1957: 8ª edição, em Dacca, de 27/10 a 10/11 (lista de campeões da RSSSF); 12 clubes, em mata-mata com jogo de desempate no empate; o Pakistan Railways, o Punjab, o Sindh e o Balochistan entraram direto na segunda fase ("received bye"); o NWFP x Bahawalpur Division da primeira fase tem três jogos na Wikipédia (1-0 em 27/10, 1-1 em 29/10 e 3-0 em 31/10, os dois últimos como "Replay" e "Second replay"), e a semifinal East Pakistan x Balochistan, dois (2-3 em 3/11, o jogo da briga da torcida com o árbitro, e 2-1 no desempate de 5/11): vale o último jogo de cada par, como na Wikipédia; classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, fases comuns (isento, D-292)]
- 1958: 9ª edição, em Multan, de 7/11 a 21/11 (lista de campeões da RSSSF)
- 1959: 10ª edição, em Hyderabad, de 26/10 a 7/11 (lista de campeões da RSSSF)
- 1960: 11ª edição, em Karachi, de 6/11 a 27/11 (lista de campeões da RSSSF); a fase eliminatória com jogo de desempate no empate, dois grupos de 4 e o mata-mata (com desempate na semifinal); depois do título o campeão jogou uma partida de exibição que não entra; grupo 1: a tabela da Wikipédia dá ao Punjab 2 vitórias, 0 empate e 1 derrota, 10-8; as fichas do grupo dão 1-1-1 e 10-9 (Punjab 5-1 NWFP, Karachi 5-2 Punjab e Punjab 3-3 Balochistan), e as linhas dos outros três clubes fecham com as fichas: a linha do Punjab da tabela está errada (os 3-3 com o Balochistan viram 3-2 na linha dele, mas não na do Balochistan); ficam as fichas; classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, última fase de grupos comum (isento, D-268)]; os números somam as tabelas dos grupos (sem o mata-mata)
- 1961/62: 12ª edição, em Karachi, de 31/12 a 12/1 (lista de campeões da RSSSF); a primeira edição com as seleções de divisão no lugar das de província; mata-mata com jogo de desempate no empate; a Wikipédia põe parte dos jogos da segunda fase sob o título "Second replay"; classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, fases comuns (isento, D-292)]
- 1962: 13ª edição, em Dacca, de 4/12 a 23/12 (lista de campeões da RSSSF)
- 1963: 14ª edição, em Karachi, de 28/11 a 25/12 (lista de campeões da RSSSF)
- 1964/65: 15ª edição, em Peshawar, de 8/12 a 9/2 (lista de campeões da RSSSF)
- 1966: 16ª edição, em Karachi, de 1/11 a 18/11 (lista de campeões da RSSSF)
- 1968: 17ª edição, em Jessore, de 9/2 a 3/3 (lista de campeões da RSSSF)
- 1969: 18ª edição, em Lahore, de 1/1 a 23/1 (lista de campeões da RSSSF)
- 1969/70: 19ª edição, em Comilla, de 8/8 a 14/1 (lista de campeões da RSSSF)
- 1971: 20ª edição, em Multan, de 22/2 a 16/3 (lista de campeões da RSSSF)
- 1972: 21ª edição, em Peshawar, de 19/5 a 18/6 (lista de campeões da RSSSF)
- 1973: 22ª edição, em Karachi, de 2/12 a 25/12 (lista de campeões da RSSSF)
- 1975-1: 23ª edição, em Multan, de 21/2 a 9/3 (lista de campeões da RSSSF)
- 1975-2: 24ª edição, em Quetta, de 17/8 a 5/9 (lista de campeões da RSSSF); classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321)
- 1976: 25ª edição, em Sukkur, de 30/3 a 11/4 (lista de campeões da RSSSF)
- 1978: 26ª edição, em Rawalpindi, de 1/3 a 24/3 (lista de campeões da RSSSF)
- 1979: 27ª edição, em Karachi, de 3/4 a 30/4 (lista de campeões da RSSSF)
- 1980: 28ª edição, em Faisalabad, de 6/4 a 25/4 (lista de campeões da RSSSF)
- 1981: 29ª edição, em Peshawar, de 10/4 a 4/5 (lista de campeões da RSSSF); a Wikipédia e a RSSSF só têm as semifinais e a final; a fase de grupos (dois grupos) fica sem os jogos; classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]
- 1982: 30ª edição, em Quetta, de 25/4 a 15/5 (lista de campeões da RSSSF)
- 1983: 31ª edição, em Lahore, de 18/10 a 18/11 (lista de campeões da RSSSF); um jogo de cada grupo sem placar na Wikipédia ("N/A"); a classificação dos grupos é a da tabela da Wikipédia; fase final, Grupo A: PIA x Sibi Division sem placar na Wikipédia ("N/A"): não entra; fase final, Grupo B: Quetta Division x National Bank of Pakistan sem placar na Wikipédia ("N/A"): não entra; classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]; os números somam as tabelas dos grupos (sem o mata-mata)
- 1984: 32ª edição, em Karachi, de 26/10 a 24/11 (lista de campeões da RSSSF); a fase classificatória em quatro centros (Sahiwal, Karachi, Peshawar e Quetta), com a final de cada um, e a fase final com dois grupos de 4 e o mata-mata, em Karachi; fase classificatória: Pakistan Army x Malakand Division sem placar na Wikipédia ("N/A"): não entra; fase classificatória: Karachi x Quetta Division sem placar na Wikipédia ("N/A"): não entra; fase final, grupo a: Karachi B x Malakand Division fora: a ficha Karachi Greens 3-1 Malakand Division aparece duas vezes, no grupo A e no grupo B; os dois são do grupo B (a tabela da RSSSF e a da Wikipédia): fica só a do grupo B; final, WAPDA x Pakistan Railways: a ficha da Wikipédia dá 0-2 na final; a página da RSSSF ("WAPDA  0-1 Pakistan Railways") e a lista de campeões ("Railways  1-0 W.A.P.D.A.") dão 1-0 para o Railways: fica o placar da RSSSF, sem os autores da ficha; classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: última fase de grupos comum (isento, D-268)]; os números somam as tabelas dos grupos (sem o mata-mata)
- 1985: 33ª edição, em Quetta, de 21/7 a 16/9 (lista de campeões da RSSSF); dois grupos de 4 e o mata-mata, em Quetta; a Wikipédia e a RSSSF só têm a tabela dos grupos, sem os jogos; fase de grupos, grupo a: só a tabela (sem os 6 jogos); fase de grupos, grupo b: só a tabela (sem os 6 jogos); classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]; os números somam as tabelas dos grupos (sem o mata-mata)
- 1986: 34ª edição, em Peshawar, de 19/10 a 19/11 (lista de campeões da RSSSF)
- 1987: 35ª edição, em Quetta, de 12/4 a 30/6 (lista de campeões da RSSSF)
- 1989-1: 36ª edição, em Lahore, de 27/3 a 6/4 (lista de campeões da RSSSF); a PFF não reconhece esta edição (RSSSF: "the PFF hierarchy do not recognise 4 editions in 1989, 1992, 1993 and 1994 ... denoting them as national leagues initiated by Haafiz Salman Butt and not as national championships"); fica oficial, como na lista e na contagem da RSSSF e da Wikipédia (decisão do Guilherme de 23/12/2026)
- 1989-2: 37ª edição, em Quetta, de 26/3 a 15/4 (lista de campeões da RSSSF)
- 1990: 38ª edição, em Islamabad, de 22/6 a 5/7 (lista de campeões da RSSSF)
- 1991: 39ª edição, em Lahore, de 16/5 a 31/5 (lista de campeões da RSSSF); a Wikipédia só tem as semifinais, a disputa do 3º lugar (sem placar) e a final; disputa do 3º lugar: Punjab x PIA sem placar na Wikipédia ("N/A"): não entra; classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]
- 1992/93: 40ª edição, em Lahore, de 20/10 a 14/2 (lista de campeões da RSSSF); a PFF não reconhece esta edição (RSSSF: "the PFF hierarchy do not recognise 4 editions in 1989, 1992, 1993 and 1994 ... denoting them as national leagues initiated by Haafiz Salman Butt and not as national championships"); fica oficial, como na lista e na contagem da RSSSF e da Wikipédia (decisão do Guilherme de 23/12/2026); a 40ª edição em formato de liga ("Final Table"), em Rawalpindi, Karachi e Lahore, de 20/10/1992 a 14/2/1993; a RSSSF e a Wikipédia só têm a tabela final
- 1993/94: 41ª edição, em Karachi, de 17/8 a 9/2 (lista de campeões da RSSSF); a PFF não reconhece esta edição (RSSSF: "the PFF hierarchy do not recognise 4 editions in 1989, 1992, 1993 and 1994 ... denoting them as national leagues initiated by Haafiz Salman Butt and not as national championships"); fica oficial, como na lista e na contagem da RSSSF e da Wikipédia (decisão do Guilherme de 23/12/2026); a 41ª edição em formato de liga, em três turnos (21 jogos por clube), em Quetta, Lahore, Faisalabad, Rawalpindi, Peshawar e Karachi, de 17/8/1993 a 9/2/1994; a RSSSF e a Wikipédia só têm a tabela final
- 1994: 42ª edição, em Faisalabad, de 16/4 a 9/5 (lista de campeões da RSSSF); a PFF não reconhece esta edição (RSSSF: "the PFF hierarchy do not recognise 4 editions in 1989, 1992, 1993 and 1994 ... denoting them as national leagues initiated by Haafiz Salman Butt and not as national championships"); fica oficial, como na lista e na contagem da RSSSF e da Wikipédia (decisão do Guilherme de 23/12/2026); a fase de liga (8 clubes em turno único, em Peshawar) e a final entre os dois primeiros (em Faisalabad, 15/5/1994); fase de liga: só a tabela (sem os 28 jogos); classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]; os números somam as tabelas dos grupos (sem o mata-mata)
- 1995: 43ª edição, em Peshawar, de 18/11 a 3/12 (lista de campeões da RSSSF)
- 1997-1: 44ª edição, em Sahiwal, de 30/3 a 13/4 (lista de campeões da RSSSF); 24 clubes em 8 grupos de 3 e o mata-mata, em Sahiwal; da fase de grupos a RSSSF só tem um resultado ("Known data of league stage: 24 matches, 3 drawn, 92 goals scored"); classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, fases comuns (isento, D-292)]; sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): a RSSSF dá "Topscorer: Zahid Niaz (PIA) 7" (paki97); a Wikipédia não tem o artigo da edição
- 1997-2: 45ª edição, em Faisalabad, de 4/12 a 21/12 (lista de campeões da RSSSF); 24 clubes em 8 grupos de 3 e o mata-mata, em Faisalabad (a página paki98 da RSSSF); da fase de grupos não há os jogos; a final foi decidida nos pênaltis sem prorrogação ("no extra time"); classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]
- 1999: 46ª edição, em Lahore, de 7/5 a 1/6 (lista de campeões da RSSSF); 24 clubes em 8 grupos de 3, depois o mata-mata de 16; nenhum jogo tem a data (nem a RSSSF nem a Wikipédia a dão); fase de grupos, grupo f: a ordem do grupo é a da RSSSF (NWFP, WAPDA, Pakistan Automobile Corporation); a tabela da Wikipédia dá WAPDA, NWFP, Pakistan Automobile Corporation; fase de grupos, grupo g: a ordem do grupo é a da RSSSF (Habib Bank, Balochistan B, Pakistan Police); a tabela da Wikipédia dá Habib Bank, Pakistan Police, Balochistan B; classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]; os números somam as tabelas dos grupos (sem o mata-mata)
- 2000: 47ª edição, em Karachi, de 22/7 a 13/8 (lista de campeões da RSSSF); 24 clubes (16 de departamento e 8 seleções de província) em 8 grupos de 3, depois o mata-mata de 16; grupo A: a tabela da RSSSF (e a da Wikipédia, que a copia) dá 3-4 de gols ao Police e 3-9 ao Punjab Reds; os três jogos do grupo (ABL 6-1 Police, ABL 2-0 Punjab Reds, Police 3-2 Punjab Reds) dão 4-8 e 2-5, e a linha do ABL (8-1) fecha com eles: ficam os jogos; semifinais: Pakistan Navy x Habib Bank sem placar na Wikipédia ("awd"): não entra; fase de grupos, grupo d: a ordem do grupo é a da RSSSF (PTCL, PIA, NWFP B); a tabela da Wikipédia dá PIA, PTCL, NWFP B; classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha]; os números somam as tabelas dos grupos (sem o mata-mata); 5 gol(s) com o nome curto da ficha da Wikipédia trocado pelo do link do jogador (D-313: Zaman -> Gohar Zaman)
- 2001: 48ª edição, em Quetta, de 29/7 a 19/8 (lista de campeões da RSSSF); 24 clubes em 8 grupos de 3 (o KMC desistiu: o grupo F ficou com 2), depois o mata-mata de 16; os jogos de exibição antes da fase de grupos ("demonstration matches?") não entram; fase de grupos, grupo f: Karachi Metropolitan Corporation desistiu e não jogou (a linha zerada da tabela fica fora); fase de grupos, grupo c: a ordem do grupo é a da RSSSF (Punjab, National Bank of Pakistan, Pakistan Navy); a tabela da Wikipédia dá Pakistan Navy, National Bank of Pakistan, Punjab; classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, campanha por jogo]; os números somam as tabelas dos grupos (sem o mata-mata); sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): a Wikipédia dá Allah Nawaz (KRL) e Gohar Zaman (Allied Bank), 6 cada; a RSSSF não tem a lista, e os autores dela (31 dos 37 jogos) dão 2 ao Gohar Zaman; a soma dos autores do pacote (106 dos 106 gols) também dá 6 aos dois, mas vem das fichas do mesmo artigo da Wikipédia: uma fonte só (D-324); 6 gol(s) com o nome curto da ficha da Wikipédia trocado pelo do link do jogador (D-313: Zaman -> Gohar Zaman)
- 2003: 49ª edição, em Bannu, de 25/4 a 18/5 (lista de campeões da RSSSF); 25 clubes em 8 grupos (o grupo E com 4: Army, Punjab Red, FATA e CDGK; os outros com 3), depois o mata-mata de 16, em Bannu; o CDGK (o antigo KMC) anunciou a desistência mas jogou; classificação: o campeão e o vice da lista; depois as fases, da última para a primeira (no mata-mata, os eliminados; nos grupos, os que não passaram); a disputa do 3º lugar decide o 3º; entre os eliminados na mesma fase, pela campanha toda (as tabelas dos grupos e os jogos do mata-mata até a fase deles; por jogo só com grupos de tamanhos diferentes, D-263; D-295), depois o saldo e os gols pró (a ordem da tabela do grupo só quando a campanha empata em tudo); com isento, pela última fase de grupos que todos jogaram (D-268), e o empate nos pontos por vitórias e saldo nela (D-321) [critério usado: campanha, campanha por jogo]; os números somam as tabelas dos grupos (sem o mata-mata); 5 gol(s) com o nome curto da ficha da Wikipédia trocado pelo do link do jogador (D-313: Hussain -> Imran Hussain); 2 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Khuda Bukhsh -> Khuda Bakhsh)
- 2004: a primeira liga nacional (National A Division Football League), com 16 clubes em turno e returno; o Allied Bank dissolveu o time em junho e voltou depois (RSSSF: "[*1] ABL disbanded their team in June ...; they meanwhile restored their team and returned playing"); o Naka Muhammadan desistiu antes do jogo de 14/7 e voltou depois; a RSSSF tem 189 dos 240 jogos; os 51 que faltam vêm da matriz de resultados da Wikipédia, sem a data (2 deles, o Pakistan Army 6-0 Afghan Club e o Mardan FC 2-5 Naka Muhammadan, com o dia 7/9/2004 pelo Dawn). A tabela da RSSSF não fecha em quatro clubes, por 1 gol ou 1 resultado: o Pakistan Navy 2-0 KPT de 17/9 (a RSSSF dá os dois autores do Navy, Nomi Martin e Abdul Khalid; a matriz da Wikipédia dá 1-1, que fecharia a tabela: Navy 14-11-5, 62-28; KPT 18-7-5, 68-34) e os gols do Naka Muhammadan x Mardan FC (a tabela dá um gol a mais ao Naka, 32-154, e um sofrido a mais ao Mardan, 20-116; a RSSSF dá 2-1 em 6/8 com os três autores, e a matriz dá 3-1 nesse jogo e 2-5 no outro, que a RSSSF não tem): ficam os placares da RSSSF, com os autores; a matriz da Wikipédia também erra o Wohaib 1-0 Panther Club de 6/6 (dá 5-0, e a tabela fecha com 1-0); KRL x Pakistan Army (2004-06-08): a lista da RSSSF dá KRL 0-1 Army em 8/6, sem autores; a matriz de resultados da Wikipédia dá 1-0 para o KRL, e com 1-0 a tabela da própria RSSSF fecha nas linhas dos dois clubes (KRL 23-4-3, 98-24; Army 23-5-2, 98-16; com 0-1 seriam 22-4-4 e 24-5-1); PTCL x Young Eleven (2004-08-12): a lista da RSSSF dá PTCL 4-1 Young XI DIK em 12/8, sem autores; a matriz da Wikipédia dá 4-2, e com 4-2 a tabela da RSSSF fecha nas linhas dos dois clubes (PTCL 63-29, Young XI 38-90; com 4-1 seriam 63-28 e 37-90); Wohaib x Pakistan Navy (2004-09-26): mando trocado (a matriz de resultados da Wikipédia dá Wohaib 0-2 Pakistan Navy; na lista da RSSSF os dois jogos têm o Pakistan Navy na frente); Panther Club x Pakistan Navy (2004-10-02): mando trocado (a matriz de resultados da Wikipédia dá Panther Club 1-4 Pakistan Navy; na lista da RSSSF os dois jogos têm o Pakistan Navy na frente); Allied Bank x KRL (2004-10-02): mando trocado (a matriz de resultados da Wikipédia dá Allied Bank 1-5 KRL; na lista da RSSSF os dois jogos têm o KRL na frente); Wohaib x PTCL (2004-10-01): mando trocado (a matriz de resultados da Wikipédia dá Wohaib 1-4 PTCL; na lista da RSSSF os dois jogos têm o PTCL na frente); Pakistan Navy x Afghan Chaman (2004-09-09): mando trocado (a matriz de resultados da Wikipédia dá Pakistan Navy 1-0 Afghan Chaman; na lista da RSSSF os dois jogos têm o Afghan Chaman na frente); Allied Bank x PTCL (2004-10-13): mando trocado (a matriz de resultados da Wikipédia dá Allied Bank 0-5 PTCL; na lista da RSSSF os dois jogos têm o PTCL na frente); WAPDA x PTCL (2004-10-10): mando trocado (a matriz de resultados da Wikipédia dá WAPDA 1-0 PTCL; na lista da RSSSF os dois jogos têm o PTCL na frente); 51 jogo(s) que a RSSSF não tem, pela matriz de resultados da Wikipédia (sem a data); Karachi Port Trust: -1 ponto(s) na tabela (RSSSF; punição ou bônus); sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): a Wikipédia dá Arif Mehmood (WAPDA), 20 gols; a RSSSF só dá "Eventual topscorer: Arif Mehmood (WAPDA)", sem o número (a lista dela é do começo de setembro: "Topscorers (early Sep)", Imran Hussain 20); 18 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Aamir Khan -> Amir Khan; Arif Mahmood -> Arif Mehmood; Khuda Bakpsh -> Khuda Bakhsh; Khuda Bukhsh -> Khuda Bakhsh; Khuda Buksh -> Khuda Bakhsh; Lal Buksh -> Lal Bukhsh); 6 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246)
- 2005: a RSSSF tem os 132 jogos (o segundo PTCL x WAPDA, de 13/10, entrou em 30/12/2026: a sigla "wAPDA" em minúscula impedia a leitura; com ele a tabela da RSSSF fecha com os jogos); o Afghan Club x Panther Club ("bt", "missing goals of 1 match") entra só com o vencedor; a tabela da Wikipédia dá 24-26 de gols ao Habib Bank (a RSSSF 24-36); correção na página da RSSSF: o WAPDA 1-2 PTCL de 13/10/2005 vem com a sigla em minúscula ("wAPDA") e não era lido: é o segundo PTCL x WAPDA, que faltava (com ele a lista tem os 132 jogos e a tabela da RSSSF fecha nas linhas dos dois clubes); o mando é o da lista (os dois jogos do par com o WAPDA na frente; nenhuma outra fonte tem o jogo); 13 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Abdul Qayyam -> Abdul Qayyum; Arif Mahmood -> Arif Mehmood; Basjir Ahmed -> Bashir Ahmed; Khuda Bukhsh -> Khuda Bakhsh; Khuda Buksh -> Khuda Bakhsh; Mohammad Amin -> Muhammad Amin; Mohammad Ashraf -> Muhammad Ashraf; Mohammad Essa -> Muhammad Essa; Mohammad Ijaz -> Muhammad Ejaz; Mohammad Jan -> Muhammad Jan; Muhammad Ijaz -> Muhammad Ejaz; Qurvan Ali -> Qurban Ali)
- 2006/07: sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): só a Wikipédia (Arif Mehmood, WAPDA, 14 gols); a RSSSF não tem a lista; 1 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Sitraj Uddin -> Siraj Uddin)
- 2007/08: a tabela da Wikipédia dá ao Pakistan Railways 4-7-15, 22-51 (a RSSSF 5-6-15, 23-49, que fecha com os jogos); correção na página da RSSSF: o fim da nota do Afghan x NBP de 28/1/2008 ("not played due to heavy snowfall; awarded 0-0") vem na coluna da direita da linha de baixo, a do WAPDA 2-1 Army: a nota volta para o jogo dela; 12 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Haroon Yousuf -> Haroon Yousof; Jaded Khan -> Jadeed Khan; Mahmood Khan -> Mehmood Khan; Michael Nasih -> Michael Masih; Naimatullah -> Naimat Ullah; Naseer Ahmad -> Naseer Ahmed; Nasr ullah Khan -> Nasr Ullah Khan; Nasrullah Khan -> Nasr Ullah Khan; Nomi Martin Gil -> Nomi Martin Gill; Qader Ahmed -> Qadeer Ahmed; Sajjad Ahmad -> Sajjad Ahmed; Sana ullah -> Sana Ullah)
- 2008: 23 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Amer Hamza -> Amir Hamza; Asmat ullah -> Asmat Ullah; Haji Ahmad Shah -> Haji Ahmed Shah; Haroon Yousuf -> Haroon Yousof; Haroon Yusuf -> Haroon Yousof; Hayat ullah -> Hayat Ullah; Hayatuallah -> Hayat Ullah; Khayyal Muhammad -> Khayal Muhammad; Mahmood Khan -> Mehmood Khan; Mohammad Akmal -> Muhammad Akmal; Mohammad Bakhsh -> Muhammad Bakhsh; Mohammad Essa -> Muhammad Essa; Muhammad Shazad -> Muhammad Shahzad; Muhammasd Ishtiaq -> Muhammad Ishtiaq; Muneer Ahmad -> Muneer Ahmed; Muzammal Hussain -> Muzammil Hussain; Shakir Laskari -> Shakir Lashari; Tanveer Ul Hassnain -> Tanveerul Hassnain; Tanveer ul Hassnain -> Tanveerul Hassnain; Tanveer-ul Hassnain -> Tanveerul Hassnain)
- 2009: a matriz de resultados da Wikipédia difere da RSSSF em 5 placares; em três deles dá 0-3 (Baloch Nushki x Habib Bank, Baloch Nushki x Pak Elektron, Afghan x PMC Athletico), onde a RSSSF dá o placar de campo (0-0, 1-0 e 2-1); a tabela da RSSSF fecha com os jogos da RSSSF, que ficam; 12 gol(s) com a grafia do jogador unificada no clube (D-313, código comum (d): Akhter Mamil -> Akhtar Mamil; Ansar Abbass -> Ansar Abbas; Asif Mahmood -> Asif Mehmood; Asmatullah -> Asmat Ullah; Haroon Yousuf -> Haroon Yousof; Mohammad Essa -> Muhammad Essa; Muhammad Aadil -> Muhammad Adil; Muhammad bin Younos -> Muhammad bin Younus; Nasr ullah Khan -> Nasr Ullah Khan; Shirjeel Vicky -> Sharjeel Vicky)
- 2010: a matriz da Wikipédia difere da RSSSF em 3 placares e a tabela da Wikipédia dá 20-36 de gols ao Sui Southern Gas (a RSSSF 36-72); a tabela da RSSSF fecha com os jogos da RSSSF, que ficam
- 2011: a RSSSF só tem a tabela final; os 240 jogos são do Soccerway (pendência de fonte, 30/12/2026), com a data, e fecham a tabela da RSSSF clube a clube; os 25 jogos do KRL de 6/7 a 29/11 batem no dia, no mando e no placar com a página da RSSSF da série invicta do KRL ("KRL's series of 32 matches unbeaten in the Pakistani League", miscellaneous/unb-krl-32.html); a RSSSF só tem a tabela; a da Wikipédia difere em 6 clubes por 1 ou 2 gols (KRL 56-10 x 54-9, WAPDA 41-25 x 40-23...); fica a da RSSSF; sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): só a Wikipédia (Jadeed Khan, Afghan Chaman, 22 gols); a RSSSF só tem a tabela final
- 2012/13: a tabela da Wikipédia dá 22-29 de gols ao Zarai Taraqiati (a RSSSF 22-39, que fecha com os jogos)
- 2013/14: a tabela da Wikipédia difere da RSSSF em 11 clubes (1 a 3 gols ou um resultado); a da RSSSF fecha com os 240 jogos da RSSSF e fica; sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): só a Wikipédia (Muhammad Bin Younus, Karachi Port Trust, 27 gols); a RSSSF não tem a lista
- 2014/15: a matriz de resultados da Wikipédia difere da RSSSF em 12 placares e a tabela da Wikipédia dá 29-28 ao KPT e 13-25 ao Pakistan Railways (a RSSSF 29-38 e 13-45); a tabela da RSSSF fecha com os 132 jogos da RSSSF, que ficam; sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): só a Wikipédia (Muhammad Rasool, 22 gols); a RSSSF não tem a lista
- 2018/19: a liga foi organizada pela PFF de Faisal Saleh Hayat, numa época de duas federações rivais; a RSSSF e a Wikipédia dão o título ao KRL (51 pontos, saldo +28; o PAF também fez 51, com +27), e a FIFA e a AFC teriam deixado de reconhecê-la; fica oficial (decisão do Guilherme de 23/12/2026); o Ashraf Sugar Mills desistiu depois de 10 jogos e todos os resultados dele foram anulados (RSSSF: "withdrew; all results annulled"): fica fora da tabela e dos jogos; o PIA desistiu antes do começo (os jogos dele, "n/p", não entram); título no saldo de gols (KRL 51 pontos e +28, PAF 51 e +27); a matriz de resultados da Wikipédia difere da RSSSF em 6 placares: em três pares (KRL x Navy, NBP x Afghan e Army x Baloch Nushki, em 16/11/2018 e em 1 e 2/1/2019) a RSSSF e o ogol dão os dois jogos com o mesmo mandante, e a matriz põe um deles no outro mando; nos outros três a matriz erra (a tabela da RSSSF e o ogol fecham com a RSSSF); sem artilheiro (D-75: só com duas fontes que se conferem no nome e nos gols): só a Wikipédia (Ansar Abbas, 15 gols, com a tabela "updated 13 January 2019"); a RSSSF não tem a lista
- 2021/22: o KESC (K-Electric), o NBP e o Afghan FC desistiram antes do começo; a liga parou em novembro de 2021 e foi anulada; o Pakistan Army x Pakistan Navy de 30/8 (o "abd" da RSSSF) foi abandonado com 1 a 1 por falta de luz e não entra (a tabela do abandono não o conta); sem campeão: a liga foi abandonada em novembro de 2021 e anulada (RSSSF: "abandoned"; "league apparently abandoned"); a classificação é a tabela no momento do abandono

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- PIA: 9
- Punjab: 8
- WAPDA: 8
- Karachi: 6
- KRL: 5
- Pakistan Army: 4
- Balochistan: 3
- Allied Bank: 3
- Sindh: 2
- Dacca Division: 2
- Pakistan Railways: 2
- Crescent Textile Mills: 2
- East Pakistan: 1
- Peshawar Division: 1
- Chittagong Division: 1
- Habib Bank: 1
- Quetta Division: 1
- Pakistan Air Force: 1
- K-Electric: 1
- Sem campeão: 2021/22

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1948 | Sindh | Sindh B |
| 1950 | Balochistan | Sindh |
| 1952 | Punjab | NWFP |
| 1953 | Punjab | NWFP |
| 1954 | Punjab | Pakistan Railways |
| 1955 | Punjab | NWFP |
| 1956 | Balochistan | Pakistan Railways |
| 1957 | Punjab | East Pakistan |
| 1958 | Punjab | Pakistan Railways |
| 1959 | Balochistan | East Pakistan |
| 1960 | East Pakistan | Karachi |
| 1961/62 | Dacca Division | Karachi |
| 1962 | Dacca Division | Karachi |
| 1963 | Karachi | Pakistan Railways |
| 1964/65 | Karachi | Pakistan Railways |
| 1966 | Karachi | Pakistan Railways |
| 1968 | Peshawar Division | Lahore Division |
| 1969 | Pakistan Railways | Karachi |
| 1969/70 | Chittagong Division | Peshawar Division |
| 1971 | PIA | Karachi |
| 1972 | PIA | Peshawar Division |
| 1973 | Karachi | Rawalpindi Division |
| 1975-1 | PIA | Punjab |
| 1975-2 | Sindh | Balochistan |
| 1976 | PIA | Pakistan Railways |
| 1978 | PIA | Sindh |
| 1979 | Karachi | PIA |
| 1980 | Karachi | Pakistan Army |
| 1981 | PIA | Pakistan Air Force |
| 1982 | Habib Bank | Pakistan Railways |
| 1983 | WAPDA | Habib Bank |
| 1984 | Pakistan Railways | WAPDA |
| 1985 | Quetta Division | PIA |
| 1986 | Pakistan Air Force | PIA |
| 1987 | Crescent Textile Mills | Karachi Port Trust |
| 1989-1 | Punjab | Pakistan Railways |
| 1989-2 | PIA | Sindh Government Press |
| 1990 | Punjab | PIA |
| 1991 | WAPDA | Habib Bank |
| 1992/93 | PIA | Pakistan Army |
| 1993/94 | Pakistan Army | WAPDA |
| 1994 | Crescent Textile Mills | WAPDA |
| 1995 | Pakistan Army | Allied Bank |
| 1997-1 | Allied Bank | PIA |
| 1997-2 | PIA | Allied Bank |
| 1999 | Allied Bank | Pakistan Navy |
| 2000 | Allied Bank | Habib Bank |
| 2001 | WAPDA | KRL |
| 2003 | WAPDA | Pakistan Army |
| 2004 | WAPDA | Pakistan Army |
| 2005 | Pakistan Army | WAPDA |
| 2006/07 | Pakistan Army | WAPDA |
| 2007/08 | WAPDA | Pakistan Army |
| 2008 | WAPDA | Pakistan Army |
| 2009 | KRL | Pakistan Army |
| 2010 | WAPDA | KRL |
| 2011 | KRL | Afghan Chaman |
| 2012/13 | KRL | K-Electric |
| 2013/14 | KRL | K-Electric |
| 2014/15 | K-Electric | Pakistan Army |
| 2018/19 | KRL | Pakistan Air Force |
| 2021/22 | — | — |

**Rebaixados marcados na classificação:** 30 em 10 edições (só onde a tabela publicada marca a queda); quem mais caiu: Panther Club (2), Baloch Quetta (2), Pakistan Railways (2), Wohaib (2), Baloch Nushki (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2004: Karachi Port Trust -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/pak-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **2007/08 · 1:** «Afghan          awd NBP                      [not played due to heavy
WAPDA           2-1 Army                      snowfall; awarded 0-0]» → «Afghan          awd NBP                      [not played due to heavy snowfall; awarded 0-0]
WAPDA           2-1 Army»: o fim da nota do Afghan x NBP de 28/1/2008 ("not played due to heavy snowfall; awarded 0-0") vem na coluna da direita da linha de baixo, a do WAPDA 2-1 Army: a nota volta para o jogo dela
- **2005 · 1:** «[Oct 13]
wAPDA                   1-2 PTCL» → «[Oct 13]
WAPDA                   1-2 PTCL»: o WAPDA 1-2 PTCL de 13/10/2005 vem com a sigla em minúscula ("wAPDA") e não era lido: é o segundo PTCL x WAPDA, que faltava (com ele a lista tem os 132 jogos e a tabela da RSSSF fecha nas linhas dos dois clubes); o mando é o da lista (os dois jogos do par com o WAPDA na frente; nenhuma outra fonte tem o jogo)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 12)

- **2004:** a RSSSF tem 189 dos 240 jogos; os 51 que faltam vêm da matriz de resultados da Wikipédia, sem a data (2 deles, o Pakistan Army 6-0 Afghan Club e o Mardan FC 2-5 Naka Muhammadan, com o dia 7/9/2004 pelo Dawn). A tabela da RSSSF não fecha em quatro clubes, por 1 gol ou 1 resultado: o Pakistan Navy 2-0 KPT de 17/9 (a RSSSF dá os dois autores do Navy, Nomi Martin e Abdul Khalid; a matriz da Wikipédia dá 1-1, que fecharia a tabela: Navy 14-11-5, 62-28; KPT 18-7-5, 68-34) e os gols do Naka Muhammadan x Mardan FC (a tabela dá um gol a mais ao Naka, 32-154, e um sofrido a mais ao Mardan, 20-116; a RSSSF dá 2-1 em 6/8 com os três autores, e a matriz dá 3-1 nesse jogo e 2-5 no outro, que a RSSSF não tem): ficam os placares da RSSSF, com os autores; a matriz da Wikipédia também erra o Wohaib 1-0 Panther Club de 6/6 (dá 5-0, e a tabela fecha com 1-0)
- **2005:** a RSSSF tem os 132 jogos (o segundo PTCL x WAPDA, de 13/10, entrou em 30/12/2026: a sigla "wAPDA" em minúscula impedia a leitura; com ele a tabela da RSSSF fecha com os jogos); o Afghan Club x Panther Club ("bt", "missing goals of 1 match") entra só com o vencedor; a tabela da Wikipédia dá 24-26 de gols ao Habib Bank (a RSSSF 24-36)
- **2007/08:** a tabela da Wikipédia dá ao Pakistan Railways 4-7-15, 22-51 (a RSSSF 5-6-15, 23-49, que fecha com os jogos)
- **2009:** a matriz de resultados da Wikipédia difere da RSSSF em 5 placares; em três deles dá 0-3 (Baloch Nushki x Habib Bank, Baloch Nushki x Pak Elektron, Afghan x PMC Athletico), onde a RSSSF dá o placar de campo (0-0, 1-0 e 2-1); a tabela da RSSSF fecha com os jogos da RSSSF, que ficam
- **2010:** a matriz da Wikipédia difere da RSSSF em 3 placares e a tabela da Wikipédia dá 20-36 de gols ao Sui Southern Gas (a RSSSF 36-72); a tabela da RSSSF fecha com os jogos da RSSSF, que ficam
- **2011:** a RSSSF só tem a tabela; a da Wikipédia difere em 6 clubes por 1 ou 2 gols (KRL 56-10 x 54-9, WAPDA 41-25 x 40-23...); fica a da RSSSF
- **2012/13:** a tabela da Wikipédia dá 22-29 de gols ao Zarai Taraqiati (a RSSSF 22-39, que fecha com os jogos)
- **2013/14:** a tabela da Wikipédia difere da RSSSF em 11 clubes (1 a 3 gols ou um resultado); a da RSSSF fecha com os 240 jogos da RSSSF e fica
- **2014/15:** a matriz de resultados da Wikipédia difere da RSSSF em 12 placares e a tabela da Wikipédia dá 29-28 ao KPT e 13-25 ao Pakistan Railways (a RSSSF 29-38 e 13-45); a tabela da RSSSF fecha com os 132 jogos da RSSSF, que ficam
- **2018/19:** a matriz de resultados da Wikipédia difere da RSSSF em 6 placares: em três pares (KRL x Navy, NBP x Afghan e Army x Baloch Nushki, em 16/11/2018 e em 1 e 2/1/2019) a RSSSF e o ogol dão os dois jogos com o mesmo mandante, e a matriz põe um deles no outro mando; nos outros três a matriz erra (a tabela da RSSSF e o ogol fecham com a RSSSF)
- **1960:** grupo 1: a tabela da Wikipédia dá ao Punjab 2 vitórias, 0 empate e 1 derrota, 10-8; as fichas do grupo dão 1-1-1 e 10-9 (Punjab 5-1 NWFP, Karachi 5-2 Punjab e Punjab 3-3 Balochistan), e as linhas dos outros três clubes fecham com as fichas: a linha do Punjab da tabela está errada (os 3-3 com o Balochistan viram 3-2 na linha dele, mas não na do Balochistan); ficam as fichas
- **2000:** grupo A: a tabela da RSSSF (e a da Wikipédia, que a copia) dá 3-4 de gols ao Police e 3-9 ao Punjab Reds; os três jogos do grupo (ABL 6-1 Police, ABL 2-0 Punjab Reds, Police 3-2 Punjab Reds) dão 4-8 e 2-5, e a linha do ABL (8-1) fecha com eles: ficam os jogos

### Identidade dos clubes

Regras em `coleta/pak-1/clubes_pak.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão do Paquistão: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de
campeões) aponta para um clube.

Quem jogava. O campeonato nacional (1948 a 2003) juntava seleções de província (Punjab, Sindh, Balochistan, NWFP, East
Pakistan), seleções de divisão (Karachi, Peshawar, Quetta, Dacca, Chittagong...) e times de departamento (as Forças
Armadas, as ferrovias, os bancos, as estatais). A liga (2004 a 2021/22) só tinha clubes, quase todos de departamento.
Decisão do Guilherme (23/12/2026): as seleções entram como clubes.

Nome de exibição: o nome atual do clube, sem "FC" e sem patrocinador, na grafia do artigo da Wikipédia em inglês
(data/coleta/pak-1/wikipedia/clubes/, consulta de 23/12/2026); a sigla quando é ela o nome usado (WAPDA, PIA, KRL,
PTCL). Os nomes que já existem no banco ou em outros pacotes levam "Pakistan" na frente, como no próprio nome do time
(Pakistan Army, Pakistan Navy, Pakistan Air Force, Pakistan Railways, Pakistan Police: "Army", "Navy", "Air Force",
"Police" e "Railways" existem em Gana, na Tailândia, na Nova Zelândia e em outros países). As seleções de divisão levam
"Division" (Quetta Division, Peshawar Division...), como nos artigos da Wikipédia; a de Karachi fica "Karachi" (o artigo
"Karachi football team"). Nenhum nome se repete no banco nem nos outros pacotes (conferido em 23/12/2026).
Karachi (o time do Federal Capital Territory, até 1960) e Karachi Division (desde 1961) são um clube só, "Karachi" (D-317,
02/01/2027, PAK1-D1/PAK1-004: a separação vem de uma fonte só, a Wikipédia en, com os artigos "Karachi football team",
"effectively dissolved" em 1961, e "Karachi Division football team", "founded 1961"; a RSSSF chama os dois de "Karachi";
a mesma cidade, a mesma associação de base e os mesmos jogadores, como Turab Ali, Ismail Roshu e Mirdad, nos Karachi
Whites de 1960 e no Karachi Division de 1964/65: D-29 a, troca de nome).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelas
notas da RSSSF (lista de campeões pakichamp.html e as páginas das temporadas) e pelos artigos dos clubes na Wikipédia,
conferidas casando a tabela da RSSSF com os jogos e com a tabela da Wikipédia pelos números:
- As cores das seleções (decisão do Guilherme, como a RSSSF: "all finalists listed above can nevertheless be regarded as
  the 'first' team of the respective clubs"): Punjab Blue, Punjab Red e Punjab A = Punjab; Karachi Red, Yellow, Blue e
  White = Karachi; Sindh Red = Sindh; Balochistan Red e Baluchistan Blue = Balochistan; NWFP Blue e NWFP Red = NWFP;
  East Pakistan White = East Pakistan; Peshawar White = Peshawar Division; Railway White = Pakistan Railways.
- O segundo time da mesma seleção no mesmo ano é outro clube, "<seleção> B" (a RSSSF chama o vice de 1948, o Sindh Blue,
  de "Sindh 'B'"; decisão do Guilherme: o Sindh Blue de 1948 à parte). O agente estendeu a regra aos anos em que a mesma
  seleção mandou dois times (a mesma prova: os dois jogam o mesmo torneio e não podem ser o mesmo clube):
  - de 1997 a 2003 (as edições com 8 seleções, "8 provincial teams"), a "Red" é o primeiro time e a "Green" o segundo
    (Punjab B, Sindh B, Balochistan B, NWFP B); a escolha segue o Punjab Red, campeão de 1989-1 e 1990;
  - 1957: East Pakistan White (o vice) e East Pakistan Green (East Pakistan B);
  - 1960: Karachi Whites (o vice) e Karachi Greens (Karachi B); Punjab Blues (o "Punjab" da tabela da Wikipédia, que
    chegou à fase de grupos) e Punjab Reds (Punjab B);
  - 1961/62: Karachi Blues (o vice) e Karachi Whites (Karachi B);
  - 1984: Karachi Blues e Karachi Greens (Karachi B): nenhum dos dois foi finalista, e a escolha segue a de 1961/62 (a
    confirmar).
- Bahawalpur State (1957) = Bahawalpur Division (1960, 1961/62): o antigo estado virou divisão em 1955 (One Unit).
- East Pakistan, Dacca Division, Chittagong Division, Rajshahi Division e Khulna Division: hoje em Bangladesh, com o país
  BAN (decisão do Guilherme).
- K-Electric = KESC (Karachi Electric Supply Corporation; o artigo: "previously known as KESC"; a RSSSF de 2014/15: "KESC
  apparently changed their official abbreviation to K. Electric").
- WAPDA = WAPDA Lahore = Pakistan WAPDA = Water and Power Development Authority.
- PIA = Pakistan International Airlines = Pakistan Airlines.
- Pakistan Army = Army = Pak Army; Pakistan Navy = Navy; Pakistan Air Force = PAF; Pakistan Railways = Railways; Pakistan
  Police = Police.
- Afghan Chaman = Afghan Club = Afghan FC = Afghan (de Chaman; o artigo: "founded in 1960 as Afghan Agency Chaman"); o
  "Afghan Club" vice de 2011 na lista.
- Muslim FC = Muslim Club (Chaman).
- Wohaib = Wohaib Club = Wohaib FC (o "Hafiz Wohaib Butt Memorial Football Club", de Lahore).
- Baloch Nushki = Nushki Baloch = Baloch Club (Nushki), de 2009 em diante; Baloch Quetta = Baloch FC (Quetta), em 2004 e
  2014/15: dois clubes (a RSSSF dá a cidade de cada um; a lista da 2ª divisão tem os dois, "Baloch (Nushki)" e
  "Baloch (Quetta)").
- Karachi Metropolitan Corporation = KMC = CDGK (2003; a RSSSF: "CDGK (Karachi City District Government, formerly known
  as KMC)"; o órgão mudou de nome, o time é o mesmo).
- Higher Education Commission = University Grants Commission = UGC (o artigo: "previously known as University Grants
  Commission").
- PMC Athletico = Punjab Medical College = PMC Club Athletico Faisalabad (o artigo: o mesmo clube, renomeado) = Athletico
  Faisalabad (Soccerway, 2011: os números do clube nos jogos são os da linha do PMC na tabela da RSSSF).
- Lyallpur FC (Faisalabad; o artigo: "previously known as University Football Club").
- Zarai Taraqiati Bank = ZTBL; Pak Afghan Clearing = PACA; Civil Aviation Authority = PCAA = CAA; Sui Southern Gas = SSGC;
  Sui Northern Gas = SNGPL; Pak Elektron = PEL; Pakistan Television = PTV; Pakistan Public Works Department = PWD;
  Pakistan Automobile Corporation = PACO; Sindh Government Press = SGP; Crescent Textile Mills = CTM (de Faisalabad);
  Young Eleven = Young XI Dera Ismail Khan = Young XI DIK.
```

## 8. O que não deu para coletar

- **Fora do pacote:** as copas (National Challenge Cup, PFF Cup, President's Cup), a 2ª divisão (PFF League, B-Division), as ligas de cidade (Karachi, Lahore), os National Games, a Super Football League de 2007 (franquias), o campeonato regional da North-West India (1937) e o anúncio de uma liga nova em 2026.
- **Edições sem jogos:** 30 (1948, 1950, 1952, 1953, 1954, 1955, 1956, 1958, 1959, 1962, 1963, 1964/65, 1966, 1968, 1969, 1969/70, 1971, 1972, 1973, 1976, 1978, 1979, 1980, 1986, 1987, 1989-1, 1989-2, 1990, 1992/93, 1993/94).
- **Edições sem jogos** (30): 1948, 1950, 1952, 1953, 1954, 1955, 1956, 1958, 1959, 1962, 1963, 1964/65, 1966, 1968, 1969, 1969/70, 1971, 1972, 1973, 1976, 1978, 1979, 1980, 1986, 1987, 1989-1, 1989-2, 1990, 1992/93, 1993/94.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/pak-1.md`):

- RC5-674 (baixa) B ordem (D-295: desempate no mesmo grupo) — 1999: a D-295 manda a campanha toda (pontos, depois saldo e gols pró) e o RC5-597 dizia "a ordem da tabela do grupo só desempata"; aqui a campanha desempata antes: WAPDA 0 x NWFP -3 (nas oitavas, Sindh 5-1 NWFP e Allied Bank 3
- RC5-676 (baixa) B rebaixados fora da tabela (posição inventada) — 2018/19: a RSSSF (paki2018) dá os dois com "-." (sem posição): " -.Ashraf Sugar Mills FC (Bahawalpur) withdrew; all results annulled" e " -.Pakistan International Airlines withdrew before start season"; como a AS32-N03 | SUGESTÃO

## 10. Arquivos e comandos

Código em `coleta/pak-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol a liga do Paquistão ("liga-paquistao", id 703) para data/coleta/pak-1/ogol/: a página da competição, |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Paquistão para data/coleta/pak-1/rsssf/: a lista de campeões (pakichamp.html) |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/pak-1/wikipedia/: |
| `campeoes.py` | Campeão e vice de cada edição da 1ª divisão do Paquistão pela lista da RSSSF (data/coleta/pak-1/rsssf/pakichamp.html, |
| `clubes_pak.py` | Identidade dos clubes da 1ª divisão do Paquistão: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de |
| `explicacoes.py` | Correções e casos especiais da 1ª divisão do Paquistão, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da 1ª divisão do Paquistão, já com o nome de exibição dos clubes (clubes_pak.py). A |
| `importar.py` | Monta o pacote do Campeonato Paquistanês (pak-1) em data/coleta/pak-1/pacote/. Cópia adaptada do |
| `ler_rsssf.py` | Lê as páginas da RSSSF do Paquistão (data/coleta/pak-1/rsssf/, pasta tablesp/ da RSSSF). Cópia adaptada do |
| `parte2.py` | PARTE 2 da coleta: o National Football Championship (1948 a 2003) nas edições em fases, com grupos e mata-mata. |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/pak-1.md) a partir do pacote e de data/coleta/pak-1/conferencia_detalhe.json. |
| `soccerway.py` | Soccerway (pendências de fonte, 30/12/2026): os jogos da liga de 2011 (2011/12), que a RSSSF só tem com a tabela final. |
| `wiki.py` | Os artigos de temporada da Wikipédia em inglês (data/coleta/pak-1/wikipedia/temporadas/): a liga ("2004.txt", |

- Fontes baixadas: `data/coleta/pak-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-pak-1/`.
- Pacote: `data/coleta/pak-1/pacote/`; relatório: `docs/coleta/pak-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/pak-1/baixar_ogol.py
python coleta/pak-1/baixar_rsssf.py
python coleta/pak-1/baixar_wikipedia.py
python coleta/pak-1/importar.py
python coleta/pak-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py pak-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

