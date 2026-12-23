# Campeonato Barbadiano (`brb-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/brb-1/pacote/`, do código `coleta/brb-1/` e do relatório `docs/coleta/brb-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 67, de 1937/38 a 2026; 38 sem jogos.
- **Jogos:** 2250 (2228 com placar); **gols:** 7662; **gols com autor:** 1752 (23%); **cartões:** 0.
- **Clubes:** 51; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 67 edições; **tabelas publicadas guardadas para conferência:** 292 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d25.
- **Observação da competição:** 1ª divisão de Barbados (Premier League / Premier Division) de 1937/38 a 2026, uma edição por título da lista de campeões da RSSSF (66 títulos), e 2020, abandonado sem campeão. Até 1997 quase só o campeão; de 1998 em diante os jogos das páginas da RSSSF.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Barbados (brb-1), uma por título, como na lista de campeões da RSSSF (tablesb/barbchamp.html,
66 títulos de 1937/38 a 2026). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A):

- os 66 títulos e 2020 (abandonado, sem campeão), com os jogos das páginas que existem;
- até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela da página); "not known" sem
  edição;
- de cada página só a 1ª divisão (Premier League / Premier Division); as copas, as divisões de baixo, o Super 8 e as
  repescagens ficam de fora; a liga da Challenge Cup de antes de 1937 (na lista das copas) também.
```

**Edições:** 67, uma por título, como a lista de campeões da RSSSF (`barbchamp.html`, 66 títulos de 1937/38 a 2026; os anos "not known" e "not held" sem edição), e 2020, abandonado sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): de cada página só a 1ª divisão; as copas, as divisões de baixo e o Super 8 ficam de fora; a liga da Challenge Cup de antes de 1937 (na lista das copas) também.

**Clubes:** nomes e identidades no começo de `coleta/brb-1/clubes_brb.py` (Weymouth Wales = New South Wales = Pan-Am Wales, como a RSSSF conta; BDF = Barbados Defence Force).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 19.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2019.
- **Edições sem tabela para conferir** (47): 1937/38, 1938/39, 1947/48, 1949, 1950, 1951, 1952, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1981, 1982, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1992, 1993, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2004, 2020.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2008 (115 de 110), 2011 (91 de 90), 2026 (91 de 90).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1930s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1940s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 4 | 75 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 8 | 18 | 72% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 766 | 94% | 0% | 88% | 0% | 0% | 0% | 53% | 0.0 |
| 2010s | 10 | 946 | 100% | 0% | 99% | 0% | 0% | 0% | 14% | 0.0 |
| 2020s | 5 | 445 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1937/38 a 1949: 0 clubes
- 1950: 6 clubes
- 1951: 5 clubes
- 1952: 6 clubes
- 1959 a 1960: 0 clubes
- 1961: 11 clubes
- 1962 a 1965: 0 clubes
- 1966 a 1967: 10 clubes
- 1968 a 1998: 0 clubes
- 1999: 9 clubes
- 2000: 8 clubes
- 2001 a 2002: 9 clubes
- 2003 a 2004: 12 clubes
- 2005 a 2007: 10 clubes
- 2008 a 2009: 11 clubes
- 2010 a 2017: 10 clubes
- 2018 a 2023: 12 clubes
- 2024 a 2026: 10 clubes

**Pontos por vitória:**

- 1937/38 a 1989: 2
- 1990 a 2026: 3

**Nome oficial:**

- 1937/38 a 2026: Campeonato de Barbados <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1937/38 a 1949: sem jogos (só a tabela final)
- 1950 a 1952: jogos incompletos; pontos corridos
- 1959 a 1960: sem jogos (só a tabela final)
- 1961: jogos incompletos; mata-mata
- 1962 a 1963: sem jogos (só a tabela final)
- 1964: jogos incompletos; mata-mata
- 1965: sem jogos (só a tabela final)
- 1966 a 1967: jogos incompletos; mata-mata
- 1968 a 1997: sem jogos (só a tabela final)
- 1998: jogos incompletos; mata-mata
- 1999 a 2002: jogos incompletos; pontos corridos
- 2003: 2 grupos + mata-mata
- 2004: jogos incompletos; pontos corridos
- 2005 a 2017: pontos corridos
- 2018 a 2019: pontos corridos + mata-mata
- 2020 a 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2003: Primeira fase (grupos, 2 grupos); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018: Primeira fase (liga); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Primeira fase (liga); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 36 edições
- RSSSF: 30 edições
- calculada: 1 edições

**Observações das edições:**

- 1937/38: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1938/39: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1947/48: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1949: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1950: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1951: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1952: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1959: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1960: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1961: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1962: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1963: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1964: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1965: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1966: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1967: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1968: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1969: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1970: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1971: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1972: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1973: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1974: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1975: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1976: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1978: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1981: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1982: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1984: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1985: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1986: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1987: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1988: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1989: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1990: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1992: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1993: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1995: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1996: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1997: só o campeão (lista da RSSSF, barbchamp.html): a RSSSF não tem os jogos desta temporada
- 1998: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 1999: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 2000: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 2001: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 2002: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 2004: jogos incompletos: a página da RSSSF tem só parte dos jogos (ou só a tabela)
- 2020: campeonato abandonado (pandemia de covid-19; lista da RSSSF: "abandoned"), sem título; a classificação é a tabela da página no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Weymouth Wales: 22
- Notre Dame SC: 10
- Barbados Defence Force: 6
- Spartan: 5
- Everton (Barbados): 5
- Paradise (Barbados): 4
- Pinelands: 3
- Empire (Barbados): 2
- Pride of Gall Hill: 2
- Brittons Hill: 2
- Youth Milan: 2
- Rovers (Barbados): 1
- Beverley Hills: 1
- University of the West Indies: 1
- Sem campeão: 2020

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1937/38 | Rovers (Barbados) | — |
| 1938/39 | Spartan | — |
| 1947/48 | Spartan | — |
| 1949 | Spartan | — |
| 1950 | Spartan | Empire (Barbados) |
| 1951 | Spartan | Carlton (Barbados) |
| 1952 | Empire (Barbados) | Notre Dame SC |
| 1959 | Empire (Barbados) | — |
| 1960 | Everton (Barbados) | — |
| 1961 | Everton (Barbados) | Notre Dame SC |
| 1962 | Everton (Barbados) | — |
| 1963 | Weymouth Wales | — |
| 1964 | Notre Dame SC | — |
| 1965 | Weymouth Wales | — |
| 1966 | Everton (Barbados) | Weymouth Wales |
| 1967 | Weymouth Wales | Beverley Hills |
| 1968 | Beverley Hills | — |
| 1969 | Weymouth Wales | — |
| 1970 | Weymouth Wales | — |
| 1971 | Weymouth Wales | — |
| 1972 | Weymouth Wales | — |
| 1973 | Weymouth Wales | — |
| 1974 | Weymouth Wales | — |
| 1975 | Weymouth Wales | — |
| 1976 | Weymouth Wales | — |
| 1978 | Weymouth Wales | — |
| 1981 | Weymouth Wales | — |
| 1982 | Pinelands | — |
| 1984 | Weymouth Wales | — |
| 1985 | Pinelands | — |
| 1986 | Weymouth Wales | — |
| 1987 | Everton (Barbados) | — |
| 1988 | Pride of Gall Hill | — |
| 1989 | Paradise (Barbados) | — |
| 1990 | Brittons Hill | — |
| 1992 | Pinelands | — |
| 1993 | Pride of Gall Hill | — |
| 1995 | Barbados Defence Force | — |
| 1996 | Paradise (Barbados) | — |
| 1997 | Notre Dame SC | — |
| 1998 | Notre Dame SC | — |
| 1999 | Notre Dame SC | Pride of Gall Hill |
| 2000 | Notre Dame SC | Paradise (Barbados) |
| 2001 | Paradise (Barbados) | — |
| 2002 | Notre Dame SC | Paradise (Barbados) |
| 2003 | Paradise (Barbados) | Barbados Defence Force |
| 2004 | Notre Dame SC | Beverley Hills |
| 2005 | Notre Dame SC | Barbados Defence Force |
| 2006 | Youth Milan | Notre Dame SC |
| 2007 | Barbados Defence Force | Pride of Gall Hill |
| 2008 | Notre Dame SC | Brittons Hill |
| 2009 | Brittons Hill | Barbados Defence Force |
| 2010 | Notre Dame SC | Brittons Hill |
| 2011 | Youth Milan | Notre Dame SC |
| 2012 | Weymouth Wales | Brittons Hill |
| 2013 | Barbados Defence Force | Brittons Hill |
| 2014 | Barbados Defence Force | Brittons Hill |
| 2015 | Barbados Defence Force | Rendezvous |
| 2016 | University of the West Indies | Barbados Defence Force |
| 2017 | Weymouth Wales | Barbados Defence Force |
| 2018 | Weymouth Wales | Barbados Defence Force |
| 2019 | Barbados Defence Force | Weymouth Wales |
| 2020 | — | — |
| 2023 | Weymouth Wales | Ellerton |
| 2024 | Weymouth Wales | University of the West Indies |
| 2025 | Weymouth Wales | Brittons Hill |
| 2026 | Weymouth Wales | Kickstart Rush |

**Rebaixados marcados na classificação:** 52 em 26 edições (só onde a tabela publicada marca a queda); quem mais caiu: Silver Sands (5), Empire (Barbados) (3), St. John Sonnets (3), Pinelands (3), Ellerton (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1966: Weymouth Wales -1
- 1966: Beverley Hills +1
- 1966: Notre Dame SC -4
- 2003: Ivy Rovers -1
- 2005: Oxley United -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/brb-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **barb07 · 314:** «in a 1-1 draw with» → «in a 1 to 1 draw with»: nota lida como jogo
- **barb00 · 105:** «Postponed matches [May]» → «[date unknown]»: jogos sem data (maio de 2000)
- **barb04 · 105:** «Inferred Results [dates and home/away unknown; between Apr 10 and May 2]» → «[date unknown]»: jogos sem data nem mando (entre 10/04 e 02/05/2004)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 8)

- **1964:** só a ordem e os pontos da tabela da página ("reportedly")
- **1998:** a página só conta as duas fases (sem os jogos) e dá o topo da 2ª fase
- **2001:** a seleção sub-21 do país jogou a 1ª divisão ("Under 21"; em 2002 "Barbados U-21")
- **2000:** os jogos adiados para maio ("Postponed matches [May]") ficam sem data
- **2004:** os "Inferred Results" (entre 10/04 e 02/05/2004) ficam sem data e com o mando da página, que não é certo
- **2004:** dois jogos com o adversário em dúvida na página ("Ellerton (or Eden Stars?)", "Eden Stars (or Ellerton?)"): fica o nome que a página dá primeiro
- **2019:** Weymouth Wales x Empire de 07/05/2019 (1-1) é um jogo a mais na página: a tabela da zona não o conta e diverge dos dois em um empate
- **2020:** campeonato abandonado (pandemia de covid-19), sem campeão; a classificação é a tabela da parada

### Identidade dos clubes

Regras em `coleta/brb-1/clubes_brb.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Barbados: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesb/barbchamp.html, em data/coleta/brb-1/rsssf/) e as páginas das temporadas (a cidade vem delas e da lista; sem cidade,
fica vazia). Os nomes de patrocinador saem ("Bayer", "Budg-Buy", "PCW", "Spice", "World of Nature", "CBC"):
- como a RSSSF conta: Weymouth Wales = New South Wales (até 1972) = Pan-Am Wales (1973 a 1976) = Wales ("New South Wales
  renamed Pan-Am Wales 1973 and Weymouth Wales 1977");
- pelas páginas: Barbados Defence Force = BDF (Paragon); Pride of Gall Hill = Gall Hill; Brittons Hill = Brittons Hill United
  = Budg-Buy (Brittons Hill, 1999); Youth Milan = Milan; University of the West Indies = UWI = UWI Blackbirds (Cave Hill);
  Ellerton = Ellerton United; Haynesville United; Ivy Rovers = Ivy (separado do Benfica, também de Ivy: em 2002 "Benfica are
  not relegated while Ivy Rovers ... are promoted"); St. John Sonnets = Sonnets; St. Andrew Lions; Barbados Soccer Academy;
  Oxley United; Beverley Hills = Beverly Hills = Beverley; Deacons FC; Harrison College = "College" (1966); Lodge School =
  Lodge;
- a seleção sub-21 do país jogou a 1ª divisão em 2001 e 2002 ("Under 21", "Barbados U-21"): "Barbados U-21";
- homônimo de clube do banco leva o país: Benfica, Paradise, Empire, Everton, Rangers, Cosmos e Carlton (Barbados).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (33) e com parte dos jogos (13):** até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela); 1998 a 2002 e 2004 com parte dos jogos.
- **Edições sem jogos** (38): 1937/38, 1938/39, 1947/48, 1949, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1981, 1982, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1992, 1993, 1995, 1996, 1997, 1998.
- **Décadas com menos da metade dos gols com autor:** 1950s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1950s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela da página); 1998 a 2002 e 2004 com parte dos jogos. Fonte que resolveria: a BFA (Barbados Football Association) ou o Barbados Advocate / Nation da época (a RSSSF usa o Advocate).
- 2019: um jogo a mais na página (Weymouth Wales x Empire, 07/05), explicado. 2020: abandonado, sem campeão.
- Identidades: Weymouth Wales = New South Wales = Pan-Am Wales (como a RSSSF conta); BDF = Barbados Defence Force; a seleção sub-21 jogou em 2001 e 2002 ("Barbados U-21").
- Fora a liga da Challenge Cup de antes de 1937. A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-brb-1/).

## 10. Arquivos e comandos

Código em `coleta/brb-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Barbados para data/coleta/brb-1/rsssf/: a lista de campeões |
| `clubes_brb.py` | Identidade dos clubes da 1ª divisão de Barbados: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Barbados (brb-1), uma por título, como na lista de campeões da RSSSF (tablesb/barbchamp.html, |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Barbados, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Barbados e grava o pacote em data/coleta/brb-1/pacote/ e o relatório em docs/coleta/brb-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Barbados nas páginas da RSSSF (data/coleta/brb-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Antígua e Barbuda não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/brb-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-brb-1/`.
- Pacote: `data/coleta/brb-1/pacote/`; relatório: `docs/coleta/brb-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/brb-1/baixar_rsssf.py
python coleta/brb-1/importar.py
python coleta/brb-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py brb-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

