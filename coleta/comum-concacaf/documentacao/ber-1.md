# Campeonato Bermudense (`ber-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/ber-1/pacote/`, do código `coleta/ber-1/` e do relatório `docs/coleta/ber-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 63, de 1963/64 a 2025/26; 29 sem jogos.
- **Jogos:** 2337 (2310 com placar); **gols:** 8257; **gols com autor:** 1008 (12%); **cartões:** 0.
- **Clubes:** 32; **artilheiros:** 8 edições com artilheiro (11 linhas, com empates).
- **Classificação final:** 63 edições; **tabelas publicadas guardadas para conferência:** 370 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d253.
- **Observação da competição:** Liga unificada de Bermudas (Bermuda Football Union, depois Premier Division) de 1963/64 a 2025/26, uma edição por título da lista de campeões da RSSSF (62 títulos, com o vice), e 2020/21, abandonado sem campeão. As ligas separadas de antes de 1963 (B.F.A., B.F.C., B.F.L.) ficam de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Bermudas (ber-1), uma por título da liga unificada (Bermuda Football Union, depois Premier
Division), como na lista de campeões da RSSSF (tablesb/bermchamp.html, 62 títulos de 1963/64 a 2025/26, com o vice).
Escopo aprovado pelo Guilherme em 16/12/2026 (opção A; coleta em 22/12):

- os 62 títulos e 2020/21 (abandonado, sem campeão), com os jogos das páginas que existem (1963/64 a 1976/77 em parte, 1995/96
  em diante); 1977/78 a 1994/95 só o campeão e o vice da lista;
- de cada página só a 1ª divisão; as copas, as divisões de baixo, a liga profissional (ISL League) e as repescagens ficam
  de fora; as ligas separadas de antes de 1963 (B.F.A., B.F.C., B.F.L.) ficam para depois, como competições próprias; 2026/27,
  em andamento, também.
```

**Edições:** 63, uma por título da liga unificada (Bermuda Football Union, de 1963/64; depois Premier Division), como a lista de campeões da RSSSF (`bermchamp.html`, 62 títulos com o vice), e 2020/21, abandonado sem campeão. Escopo aprovado pelo Guilherme (opção A, 16/12/2026; coleta em 22/12): de cada página só a 1ª divisão; as copas, as divisões de baixo, a liga profissional (ISL League) e as repescagens ficam de fora; as ligas separadas de antes de 1963 (B.F.A., B.F.C., B.F.L.) ficam para depois, como competições próprias.

**Clubes:** nomes e identidades no começo de `coleta/ber-1/clubes_ber.py` (PHC Zebras = Pembroke Hamilton Club; Somerset Trojans = Somerset Cricket Club; North Village = Red Devils = Rams...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 23.
- **Edições com alguma tabela divergente** (5; motivo no relatório, na edição): 1995/96, 1996/97, 2000/01, 2001/02, 2007/08.
- **Edições sem tabela para conferir** (35): 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1997/98, 1998/99, 1999/00.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 13): 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1970/71, 1972/73, 1973/74, 1974/75, 1976/77, 1997/98, 1998/99, 1999/00.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2000/01 (57 de 56), 2003/04 (57 de 56), 2014/15 (91 de 90), 2020/21 (46 de 44), 2025/26 (91 de 90).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 7 | 17 | 65% | 0% | 6% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 37 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 269 | 15% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 596 | 91% | 0% | 100% | 0% | 0% | 0% | 36% | 0.0 |
| 2010s | 10 | 901 | 99% | 0% | 100% | 0% | 0% | 0% | 9% | 0.0 |
| 2020s | 6 | 517 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1963/64 a 1966/67: 12 clubes
- 1967/68 a 1969/70: 0 clubes
- 1970/71: 8 clubes
- 1971/72: 0 clubes
- 1972/73 a 1974/75: 10 clubes
- 1975/76: 0 clubes
- 1976/77: 10 clubes
- 1977/78 a 1994/95: 0 clubes
- 1995/96 a 1999/00: 10 clubes
- 2000/01 a 2008/09: 8 clubes
- 2009/10 a 2019/20: 10 clubes
- 2020/21 a 2021/22: 11 clubes
- 2022/23 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1963/64 a 1989/90: 2
- 1990/91 a 2025/26: 3

**Nome oficial:**

- 1963/64 a 2025/26: Campeonato de Bermudas <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1963/64 a 1964/65: jogos incompletos; pontos corridos
- 1965/66 a 1967/68: jogos incompletos; pontos corridos (só a tabela)
- 1968/69 a 1969/70: só o campeão e o vice
- 1970/71: jogos incompletos; pontos corridos (só a tabela)
- 1971/72: só o campeão e o vice
- 1972/73: jogos incompletos; pontos corridos
- 1973/74: jogos incompletos; pontos corridos (só a tabela)
- 1974/75: jogos incompletos; pontos corridos
- 1975/76: só o campeão e o vice
- 1976/77: jogos incompletos; pontos corridos (só a tabela)
- 1977/78 a 1994/95: só o campeão e o vice
- 1995/96 a 1996/97: pontos corridos
- 1997/98: jogos incompletos; pontos corridos
- 1998/99: jogos incompletos; pontos corridos (só a tabela)
- 1999/00: jogos incompletos; pontos corridos
- 2000/01 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 39 edições
- lista de campeões da RSSSF: 24 edições

**Observações das edições:**

- 1963/64: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1964/65: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1965/66: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1966/67: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1967/68: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1968/69: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1969/70: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1970/71: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1971/72: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1972/73: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1973/74: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1974/75: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1975/76: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1976/77: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1977/78: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1978/79: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1979/80: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1980/81: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1981/82: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1982/83: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1983/84: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1984/85: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1985/86: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1986/87: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1987/88: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1988/89: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1989/90: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1990/91: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada; vice duvidoso na lista da RSSSF ("Hamilton International (?)") (BER1-020)
- 1991/92: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1992/93: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1993/94: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1994/95: só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada
- 1997/98: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1998/99: a tabela é parcial (16 e 17 jogos): a ordem final do 8º ao 10º não é conhecida; rebaixados Devonshire Cougars (na 2ª divisão em 1999/00) e Hamilton Parish (BER1-002); jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1999/00: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2020/21: campeonato abandonado (pandemia de covid-19; lista da RSSSF: "abandoned"), sem título; a classificação é a tabela da página no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- PHC Zebras: 13
- Somerset Trojans: 10
- North Village Community Club: 10
- Dandy Town Hornets: 10
- Devonshire Cougars: 4
- Young Men's Social Club: 3
- Devonshire Colts: 3
- Vasco da Gama (Bermudas): 3
- Hotels International: 2
- Boulevard Blazers: 2
- Southampton Rangers: 1
- Robin Hood FC: 1
- Sem campeão: 2020/21

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1963/64 | Young Men's Social Club | PHC Zebras |
| 1964/65 | Young Men's Social Club | Dock Hill Rangers |
| 1965/66 | Young Men's Social Club | Casuals SC |
| 1966/67 | Somerset Trojans | PHC Zebras |
| 1967/68 | Somerset Trojans | Devonshire Colts |
| 1968/69 | Somerset Trojans | Devonshire Colts |
| 1969/70 | Somerset Trojans | St. George's Colts |
| 1970/71 | PHC Zebras | Somerset Trojans |
| 1971/72 | Devonshire Colts | PHC Zebras |
| 1972/73 | Devonshire Colts | North Village Community Club |
| 1973/74 | North Village Community Club | Devonshire Colts |
| 1974/75 | Hotels International | Somerset Trojans |
| 1975/76 | North Village Community Club | Young Men's Social Club |
| 1976/77 | PHC Zebras | Somerset Trojans |
| 1977/78 | North Village Community Club | Somerset Trojans |
| 1978/79 | North Village Community Club | Devonshire Cougars |
| 1979/80 | Hotels International | Somerset Trojans |
| 1980/81 | Southampton Rangers | Somerset Trojans |
| 1981/82 | Somerset Trojans | North Village Community Club |
| 1982/83 | Somerset Trojans | PHC Zebras |
| 1983/84 | Somerset Trojans | North Village Community Club |
| 1984/85 | PHC Zebras | Somerset Trojans |
| 1985/86 | PHC Zebras | Somerset Trojans |
| 1986/87 | Somerset Trojans | Dandy Town Hornets |
| 1987/88 | Dandy Town Hornets | Hotels International |
| 1988/89 | PHC Zebras | Dandy Town Hornets |
| 1989/90 | PHC Zebras | Dandy Town Hornets |
| 1990/91 | Boulevard Blazers | Hamilton International |
| 1991/92 | PHC Zebras | Boulevard Blazers |
| 1992/93 | Somerset Trojans | Devonshire Colts |
| 1993/94 | Dandy Town Hornets | North Village Community Club |
| 1994/95 | Boulevard Blazers | Dandy Town Hornets |
| 1995/96 | Vasco da Gama (Bermudas) | North Village Community Club |
| 1996/97 | Devonshire Colts | Vasco da Gama (Bermudas) |
| 1997/98 | Vasco da Gama (Bermudas) | Dandy Town Hornets |
| 1998/99 | Vasco da Gama (Bermudas) | Dandy Town Hornets |
| 1999/00 | PHC Zebras | North Village Community Club |
| 2000/01 | Dandy Town Hornets | North Village Community Club |
| 2001/02 | North Village Community Club | Dandy Town Hornets |
| 2002/03 | North Village Community Club | Devonshire Cougars |
| 2003/04 | Dandy Town Hornets | Devonshire Cougars |
| 2004/05 | Devonshire Cougars | Dandy Town Hornets |
| 2005/06 | North Village Community Club | Somerset Trojans |
| 2006/07 | Devonshire Cougars | North Village Community Club |
| 2007/08 | PHC Zebras | North Village Community Club |
| 2008/09 | Devonshire Cougars | Boulevard Blazers |
| 2009/10 | Dandy Town Hornets | North Village Community Club |
| 2010/11 | North Village Community Club | PHC Zebras |
| 2011/12 | Dandy Town Hornets | North Village Community Club |
| 2012/13 | Devonshire Cougars | PHC Zebras |
| 2013/14 | Dandy Town Hornets | North Village Community Club |
| 2014/15 | Somerset Trojans | Dandy Town Hornets |
| 2015/16 | Dandy Town Hornets | Robin Hood FC |
| 2016/17 | Robin Hood FC | PHC Zebras |
| 2017/18 | PHC Zebras | Robin Hood FC |
| 2018/19 | PHC Zebras | Robin Hood FC |
| 2019/20 | North Village Community Club | Dandy Town Hornets |
| 2020/21 | — | — |
| 2021/22 | Dandy Town Hornets | PHC Zebras |
| 2022/23 | PHC Zebras | Devonshire Cougars |
| 2023/24 | PHC Zebras | North Village Community Club |
| 2024/25 | North Village Community Club | PHC Zebras |
| 2025/26 | Dandy Town Hornets | Devonshire Colts |

**Rebaixados marcados na classificação:** 71 em 37 edições (só onde a tabela publicada marca a queda); quem mais caiu: Southampton Rangers (5), St. George's Colts (5), Somerset Trojans (5), Somerset Eagles (5), St. David's (5).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1966/67: Devonshire Colts -2
- 1966/67: Pembroke Juniors +2
- 1970/71: Young Men's Social Club +1
- 1973/74: North Village Community Club -1
- 1995/96: Boulevard Blazers +1
- 1998/99: Somerset Trojans -7

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ber-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 8)

- **berm75 · 18:** «18            39-25  24» → «18                   24»: linha da tabela só com os jogos e os pontos, como as outras (os números voltam por CLASSIF_CORRIGE)
- **berm75 · 19:** «18            43-30  24» → «18                   24»: linha da tabela só com os jogos e os pontos, como as outras (os números voltam por CLASSIF_CORRIGE)
- **berm75 · 23:** «18   8  3  7  30-28  19» → «18                   19»: linha da tabela só com os jogos e os pontos, como as outras (os números voltam por CLASSIF_CORRIGE)
- **berm75 · 24:** «18   5  8  5  32-22  18» → «18                   18»: linha da tabela só com os jogos e os pontos, como as outras (os números voltam por CLASSIF_CORRIGE)
- **berm75 · 27:** «18   0  0 18  11-67   0» → «18                    0»: linha da tabela só com os jogos e os pontos, como as outras (os números voltam por CLASSIF_CORRIGE)
- **berm01 · 64:** «[Dec 21?, replay]                      failure]» → «[date unknown]»: data com "?" e nota na mesma linha
- **berm2014 · 146:** «Round 31» → «Round 13»: erro de digitação da página (é a 13ª rodada)
- **berm2014 · 194:** «Roud 18» → «Round 18»: erro de digitação da página

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **1974/75 · berm75:46:** [descartado] repete os dois jogos PHC x YMSC da lista do PHC (l.34)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **1997/98 · berm98:14:** tabela depois da 9ª rodada: não é a classificação (a lista dá o campeão e o vice)
- **1997/98 · berm98:91:** a mesma tabela da 9ª rodada, repetida no fim da seção: não é a classificação

### Divergências entre fontes já explicadas (`EXPLICACOES`, 15)

- **1963/64:** a página tem a tabela final e parte dos jogos (a tabela é a classificação)
- **1995/96:** os jogos vêm como "Southampton-Vasco 1-3" (os nomes ligados por hífen): lidos como jogo; a tabela diverge dos jogos em 4 clubes (placares da página que não fecham com ela)
- **1996/97:** a Dudley Eve Cup (os 4 primeiros depois de 9 rodadas), na mesma seção da página, fica de fora
- **2000/01:** jogos sem placar na página ("drw", "bt", "lt"): os empates sem placar ("drw") entram como empate sem placar conhecido (revisão de 24/12, BER1-011); a tabela diverge nos gols
- **2001/02:** placares que não fecham com a tabela (a página marca alguns com "?") e jogos que faltam: a tabela diverge nos gols de 8 clubes
- **2007/08:** PHC Zebras x North Village: a tabela dá uma vitória a mais ao PHC e um empate a mais ao North Village do que os jogos da página; os pontos publicados (30 e 29) são os dos jogos: na classificação, V-E-D dos jogos (PHC 9-3-2, North Village 8-5-1), sem ajuste de pontos (BER1-008)
- **1974/75:** "YMSC 1-1 1-1 PHC" repete os dois jogos PHC x YMSC da lista do PHC: sai (BER1-009); o YMSC x Devonshire Cougars aparece duas vezes e o YMSC x Devonshire Colts nenhuma (fica, com a observação)
- **1974/75:** a classificação com os números que a página dá (jogos e pontos de todos; campanha de YMSC, PHC e BAA e gols de Hotels, Trojans, YMSC, PHC e BAA) (BER1-010)
- **1997/98:** a página tem só a tabela da 9ª rodada e a nota do fim: 1 Vasco, 2 Dandy Town Hornets e 3 Boulevard Blazers pela nota; Hotels International e PHC Zebras rebaixados; os outros que jogaram entram no fim, sem posição (BER1-003)
- **1998/99:** a página tem a tabela e 4 jogos; a grade dos resultados conhecidos ("home/away not sure") fica de fora
- **1998/99:** a tabela é parcial (16 e 17 jogos): a ordem final do 8º ao 10º não é conhecida; rebaixados Devonshire Cougars (campeão da First Division de 1999/00, berm00) e Hamilton Parish (abaixo da linha de corte, na First Division de 1999/00); o Somerset Trojans (9º, 7 pontos tirados) fica na 1ª (BER1-002)
- **1999/00:** Southampton Rangers não rebaixado: ficou na 1ª divisão com a saída do Vasco ("Vasco later pulled out for 2000/01, giving Southampton Rangers a place in the league", berm00; berm01) (BER1-004)
- **2006/07:** o "9.PHC ... Relegated" do fim da página é da Commercial League (3º nível): o PHC Zebras da Premier fica sem a marca (BER1-001, FIM_REBAIXADOS do ler_rsssf.py)
- **2010/11:** a página tem os 90 jogos (os 9 do St. David's em casa, "Saint David's", entram desde a revisão de 24/12; BER1-005)
- **2020/21:** campeonato abandonado (pandemia de covid-19), sem campeão; a classificação é a tabela da parada ("Table at abandonment", conferida com os jogos; BER1-021)

### Identidade dos clubes

Regras em `coleta/ber-1/clubes_ber.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Bermudas: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesb/bermchamp.html, em data/coleta/ber-1/rsssf/: "Pembroke Hamilton Club (now called PHC Zebras)", "Dandy Town SC (aka
Dandy Town Hornets)", "North Village Community Club (aka North Village Rams; earlier North Village Red Devils)", "Somerset
Cricket Club (aka Somerset Trojans)", "Boulevard Community Club (now Boulevard Blazers)") e as páginas das temporadas (as
abreviações das rodadas: "PHC", "Zebras", "Hornets", "Dandy", "N Village", "NVill", "Red Devils", "Trojans", "Blazers",
"Boulevard", "Vasco", "Eagles", "Cougars", "Colts", "Rangers", "Hotels"):
- PHC Zebras = Pembroke Hamilton Club; Dandy Town Hornets = Dandy Town SC; North Village Community Club = North Village Rams =
  Red Devils = NVCC; Somerset Trojans = Somerset Cricket Club (Somerset CC); Boulevard Blazers = Boulevard Community Club;
  Vasco da Gama = Vasco Volcanoes; Young Men's Social Club = YMSC = YMSC Bluebirds; St. David's = St Davids Islanders = Saint
  David's Warriors; St. George's Colts = Saint George's Colts = St G Colts; Hotels International; Wolves SC; Warwick =
  Warwick Bombers = Bombers; Wellington Rovers = Rovers (1973/74) = "Wellington Rangers" (1963/64, a grafia de um jogo);
  National SC = Nationals; Casuals SC; Police RC; Pembroke Juniors SC; BAA = BAA Wanderers; St. George's Colts = "St George's
  Cricket Club" (o vice de 1969/70 na lista; BER1-006);
- D-211 A (24/12/2026): West End Rovers (1963/64) = Somerset Trojans (o Somerset Cricket Club nasceu em 1964 da fusão do West
  End Rovers com o Somerset Colts, da 2ª divisão, e ficou com a vaga e a história do Rovers: Wikipédia en, Somerset Trojans;
  RSSSF bermfound);
- D-212 A (24/12/2026): Devonshire Recreation Club = Devonshire RC = Devonshire Cougars (o clube social dos Cougars, antes
  Devonshire Lions: Wikipédia en, Devonshire Cougars, "full_name = Devonshire Recreation Club Inc"; Royal Gazette 15/03/2007,
  "Devonshire Recreation Club's Cougars"; RSSSF bermfound);
- separados: Devonshire Colts e Devonshire Cougars (a lista conta os dois); nas rodadas, "Colts" sozinho é o Devonshire Colts
  (o St. George's Colts aparece com o nome todo) e "Devonshire" (1995/96, o único da temporada) também; "Rangers" sozinho é
  o Southampton Rangers (1974/75 a 2004/05; o Ireland Rangers aparece com o nome todo).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (22) e com parte dos jogos (13):** 1977/78 a 1994/95 só o campeão e o vice; 1963/64 a 1976/77 e 1997/98 a 1999/00 com parte dos jogos (ou só a tabela).
- **Edições sem jogos** (29): 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1973/74, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1998/99.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1977/78 a 1994/95 só o campeão e o vice; 1963/64 a 1976/77 e 1997/98 a 1999/00 com parte dos jogos (ou só a tabela). A 2010/11 está completa desde 24/12 (os 9 jogos do Saint David's em casa; 90 jogos). Fonte que resolveria: a Royal Gazette e o Bermuda Sun da época (a RSSSF já usa o Royal Gazette pela Bermuda National Library).
- 1995/96, 1996/97, 2000/01, 2001/02 e 2007/08: tabelas que divergem dos jogos (placares da página que não fecham; em 2000/01, os gols dos jogos sem placar; os "drw" entram como empate sem placar conhecido), explicadas. 2007/08: na classificação, V-E-D dos jogos (CLASSIF_CORRIGE). 2020/21: abandonado, sem campeão; a classificação é a tabela da parada.
- Identidades pela lista: PHC Zebras = Pembroke Hamilton Club; Somerset Trojans = Somerset Cricket Club = West End Rovers de 1963/64 (D-211 A); North Village Community Club = Red Devils = Rams; Boulevard Blazers = Boulevard Community Club; Devonshire Cougars = Devonshire Recreation Club / Devonshire RC (D-212 A); St. George's Colts = o "St George's Cricket Club" vice de 1969/70; Devonshire Colts e Cougars separados.
- Artilheiros em 8 edições (11 linhas), onde a RSSSF e a Wikipédia en se conferem (D-75). Aberto: BER1-023 (banco e painel: país BER, bandeira e escudos). Na próxima carga, o West End Rovers e o Devonshire Recreation Club saem do banco.
- As ligas separadas de antes de 1963 (B.F.A., B.F.C., B.F.L.) ficam para depois, como competições próprias (as páginas já estão em data/coleta/ber-1/rsssf/). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-ber-1/).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/ber-1.md`):

- BER1-001 (alta) B rebaixados (rebaixado a mais, de outra divisão) — 2006/07: A tabela da Premier (berm07 l.15-24) marca 'Relegated' só no 7º Paget Lions e no 8º Saint David's. O '9.PHC 18 2 7 9 25-39 13 Relegated' (berm07 l.846) é da Commercial League (3º nível, campeão Dandy Town Roots; bermlowc
- BER1-002 (alta) B rebaixados (faltam: linha de corte sem a palavra) — 1995/96; 1998/99: 1995/96: berm96 l.22 tem a linha de corte '-----' acima do 9º e do 10º; os dois não jogam 1996/97, e berm97 l.23 diz 'Promoted: Hotels International and Somerset Trojans' (o Trojans jogou a 2ª em 1996/97). 1998/99: berm0
- BER1-003 (alta) B rebaixados e classificação (nota da página) — 1997/98: berm98 l.104-106: 'NB: league was won by Vasco Volcanoes ahead of Hornets and Blazers; relegated: Hotels International and PHC Zebras; promoted: Hamilton Parish and Wolves.' Confere com 1998/99: PHC campeão da 2ª ('Promo
- BER1-004 (media) B rebaixados (desfeito depois) — 1999/00: berm00 l.110 (dentro do trecho da edição): 'Vasco later pulled out for 2000/01, giving Southampton Rangers a place in the league.'; berm01 l.126: 'NB: Vasco pulled out of the league, which earned Southampton Rangers a pl
- BER1-005 (media) C jogos (linhas que somem sem aviso) — 2010/11: A página tem os 90 jogos. Faltam berm2011 l.51 "Saint David's 2-0 Southampton Rangers", l.60 0-3 Saint George's Colts, l.86 2-1 Devonshire Colts, l.111 2-1 Somerset Eagles, l.119 1-2 Dandy Town Hornets, l.148 2-4 Devonsh
- BER1-006 (media) A vice — 1969/70: bermchamp: "1969/70 Somerset Cricket Club  St George's Cricket Club". O St. George's Cricket Club é o St. George's Colts: Wikipédia en, infobox "full_name = St. George's Cricket Club/St. George's Colts"; a própria coleta
- BER1-007 (media) D artilheiros (D-75) — 1974/75; 1976/77; 2002/03; 2003/04; 2005/06; 2007/08; 2008/09; 2010/11: Duas fontes iguais (RSSSF e Wikipédia en, 'Top scorers' de Bermudian_Premier_Division): 1974/75 Darrell (Devonshire Colts) e Horton (Somerset Trojans) 10 (berm75 l.51); 1976/77 Ralph Bean (North Village) e Michael Willia
- BER1-008 (media) B ajuste de pontos (erro da página lido como punição) — 2007/08; 1966/67; 1970/71; 1973/74; 1995/96: 2007/08: os 56 jogos do pacote dão PHC 9-3-2 30 pts e North Village 8-5-1 29 pts, que são os pontos publicados (berm08 l.16-17); o erro está nas colunas V/E da tabela, não há punição. 1966/67 ('NB: 2 more losses than win
- BER1-009 (media) C jogos repetidos e clube trocado — 1974/75: berm75 l.32 'PHC 1-1 1-1 YMSC' e l.44 'YMSC 1-1 1-1 PHC' são os mesmos dois jogos (a página lista os resultados do PHC e depois os do YMSC). Na lista do YMSC (l.39-47) o 'Cougars' aparece duas vezes (l.40 e l.45) e o 'Co
- BER1-010 (baixa) B classificação (números apagados pelo conserto) — 1974/75: CONSERTA_TEXTO (explicacoes.py, berm75 l.18, 19, 23, 24, 27) apagou os números que a página dá: Hotels 39-25, Trojans 43-30, YMSC 8-3-7 30-28, PHC 5-8-5 32-22 e BAA 0-0-18 11-67. Os do PHC fecham com os 18 jogos dele no 
- BER1-011 (media) C jogos (empates 'drw' fora) — 1999/00; 2000/01; 2001/02: berm00 l.34; berm01 l.42, 88, 100, 101; berm02 l.43 e 78: 'drw' = empate, placar não conhecido. É o ATG1-006/VIN1-008 (ler_rsssf.py da ber-1: 'Os empates sem placar ("drw") ficam de fora'). A tabela de 2000/01 diverge em
- BER1-012 (media) E clubes (fusão; decisão BER1-D1) — 1963/64: Wikipédia en (Somerset Trojans): 'Trojans were formed in 1964 after a merger between West End Rovers and 2nd division Somerset Colts. Rovers were founded as West End SC in the 1930s.' RSSSF bermfound: '193? West End Rove
- BER1-013 (media) E clubes (mesmo clube com dois nomes; decisão BER1-D2) — 1964/65; 1978/79: Wikipédia en (Devonshire Cougars): 'full_name = Devonshire Recreation Club Inc', fundado em 1945, campo 'Devonshire Recreation Club'. Royal Gazette 15/03/2007: "Devonshire Recreation Club's Cougars". RSSSF bermfound: '19
- BER1-014 (baixa) C datas (cabeçalho com texto) — 2019/20: berm2020 l.195-203: 'NB: league suspended due to Covid-19 pandemic; on May 27 the last match day was cancelled, all matches round 18 awarded as 0-0 draw' e 'Round 18 [not played on Mar 22]'. A data é a de um dia em que o
- BER1-015 (baixa) C datas (intervalo que cruza o mês) — 1996/97: berm97: 'Round 14 [Feb 28-Mar 2]'. A regra do 56be6d25 (intervalo -> sem data) não pega intervalo com o nome do 2º mês: rsssf_concacaf.intervalo() e _DATA_INTERVALO só aceitam 'Nov 26-30' e 'Jan 31-2'. É o RC5-159 (já ab
- BER1-016 (baixa) C datas (nota do intervalo perdida) — 2001/02: berm02 l.67-71: 'Round 7 [Nov 24,25]' ... 'Dandy Town lt Cougars'. Os outros 3 jogos da rodada têm 'data entre 24/11/2001 e 25/11/2001'. No jogo bt/lt a observação do vencedor substitui a nota do intervalo. | SUGESTÃO: o
- BER1-017 (baixa) C rodadas (erro de digitação da página) — 2013/14: berm2014 l.146 'Round 31' (é a 13ª) e l.194 'Roud 18 [Mar 30]' (o leitor não reconhece 'Roud' e os jogos herdam a rodada 17). | SUGESTÃO: rodada 13 nos 5 jogos de 31/01-02/02/2014 e 18 nos 5 de 30/03/2014; fonte: https:/
- BER1-018 (baixa) C jogos (clube trocado na página) — 1995/96: berm96 l.124-125: 'Trojans-Eagles 1-3' e 'Eagles-N Village 1-4'; o St George's não joga a rodada. Provável erro da página (St Georges-N Village); a tabela de 1995/96 diverge dos jogos em 5 clubes (explicado pela coleta).
- BER1-019 (baixa) A formato das edições — 1965/66; 1966/67; 1967/68; 1970/71; 1973/74; 1976/77; 1998/99; e 22 edições só com a lista: As 7 são ligas com tabela (berm66, berm67, berm68, berm71, berm74, berm77, berm99). Causa: formato() em coleta/ber-1/importar.py l.509 devolve 'mata-mata' quando a lista de fases está vazia (all() de lista vazia é True).
- BER1-020 (baixa) A vice duvidoso e fonte do clube — 1990/91: bermchamp: '1990/91 Boulevard Community Club  Hamilton International (?)'. Os dois nomes vêm da lista da RSSSF, não da Wikipédia (que só dá campeões). | SUGESTÃO: observação da edição 'vice duvidoso na lista da RSSSF (Ha
- BER1-021 (baixa) B classificação (tabela não lida) — 2020/21: berm2021 l.20 e l.139: 'Table at abandonment:' com os 11 clubes; é igual à calculada (11 de 11 linhas), mas o leitor não reconhece o título (_TITULO_TABELA só aceita Final/Top Final/Reported/Aggregate Table). A D-31 está
- BER1-022 (baixa) D autores (lixo no nome) — 2003/04: O '?pen' é a marca da página de pênalti duvidoso. | SUGESTÃO: jogador 'Shannon Burgess', tipo penalti com nota de dúvida (ou normal); fonte: https://www.rsssf.org/tablesb/berm04.html; mexer em: coleta/ber-1/autores.py (t
- BER1-030 (baixa) C datas (herdada de cabeçalho só com o mês) — 2001/02: berm02 l.33 '[Oct]' antes do Dev. Colts x St. George Colts e l.118 '[Feb]' antes do PHC x Dandy Town: a página dá só o mês, e os dois jogos herdaram a data do cabeçalho de cima ('30/09' e '[Feb 18]'). O ler_rsssf.py da b
- BER1-031 (baixa) C notas (coluna da direita no jogo errado) — 1996/97; 2003/04; 2013/14; 2019/20; 2021/22: Nas páginas a nota continua na coluna da direita das linhas de jogo seguintes (ex.: berm2020 l.181-183). O conserto do 56be6d25 junta só linhas recuadas sem jogo; aqui a continuação está numa linha que também é jogo. É o

## 10. Arquivos e comandos

Código em `coleta/ber-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Bermudas para data/coleta/ber-1/rsssf/: a lista de campeões |
| `clubes_ber.py` | Identidade dos clubes da 1ª divisão de Bermudas: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Bermudas (ber-1), uma por título da liga unificada (Bermuda Football Union, depois Premier |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Bermudas, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Bermudas e grava o pacote em data/coleta/ber-1/pacote/ e o relatório em docs/coleta/ber-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Bermudas nas páginas da RSSSF (data/coleta/ber-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Antígua e Barbuda não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/ber-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-ber-1/`.
- Pacote: `data/coleta/ber-1/pacote/`; relatório: `docs/coleta/ber-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ber-1/baixar_rsssf.py
python coleta/ber-1/importar.py
python coleta/ber-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py ber-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

