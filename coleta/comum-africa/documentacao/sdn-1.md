# Campeonato Sudanês (`sdn-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/sdn-1/pacote/`, do código `coleta/sdn-1/` e do relatório `docs/coleta/sdn-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 61, de 1962 a 2026; 35 sem jogos.
- **Jogos:** 4497 (4490 com placar); **gols:** 10162; **gols com autor:** 21 (0%); **cartões:** 0.
- **Clubes:** 54; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 61 edições; **tabelas publicadas guardadas para conferência:** 461 linhas.
- **No banco:** ainda não; **último commit do pacote:** c473fc96.
- **Observação da competição:** Aviso: a contagem de títulos usada no Sudão (as Wikipédias en, fr e ar e a imprensa) difere da lista da RSSSF nos anos 1960 e 1970 e em 1988; aqui vale a RSSSF, a única com o vice de cada ano (decisão D-44). Campeonato nacional do Sudão de 1962 a 2026, como a lista de campeões da RSSSF: o playoff entre os campeões provinciais (o "Shield") até o início dos anos 1990 e a liga nacional depois. Dois campeonatos em 1974; 2022/23 abandonado, sem campeão; sem a "Super league" de 2024 (não oficial). Pontos 3-1-0 em todas as tabelas (desde 1994).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Sudão (sdn-1): de 1962 a 2026, como a lista de campeões da RSSSF.

Escopo (pesquisa de 02/12/2026, aprovada pelo Guilherme; registrada em coleta/comum-africa/COMECE-AQUI.md): o campeonato
nacional desde 1962, como a lista da RSSSF e o ogol: até o início dos anos 1990, um playoff entre os campeões provinciais
(o "Shield"); depois, a liga nacional (Sudan Premier League, "Sudani Football Champion League" de 2009 a 2017). 1963,
1976, 1979 e 1980 não tiveram campeonato; 1974 teve dois (duas edições); 2022/23 foi abandonado (sem campeão). Ficam de
fora a "Super league" de 2024 (3 clubes e 2 jogos em Dar es Salaam, não oficial), a liga de Cartum e o jogo de 1934, a
copa e as divisões de baixo.

Temporadas como nas páginas da RSSSF: ano civil, menos 2018/19, 2019/20, 2020/21 e 2022/23 (a lista as chama de 2019,
2020, 2021 e 2023).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do cabeçalho; linha final None:
  a copa ou outra divisão (FIM_PADRAO).
- tabelas, parcial: anos em que a página só tem a tabela ou os primeiros colocados.
- ogol: o calendário do ogol (liga-sudao), quando a RSSSF não tem os jogos.
Pontos: como as tabelas da RSSSF contam (Edicao.pontos).
```

**Edições:** 61, de 1962 a 2026, como a lista de campeões da RSSSF (`soedchamp.html`): até o início dos anos 1990, o playoff entre os campeões provinciais (o "Shield"); depois, a liga nacional. 1963, 1976, 1979 e 1980 sem campeonato; dois campeonatos em 1974; 2022/23 abandonado (sem campeão). Pesquisa de 02/12/2026, aprovada pelo Guilherme.

**Fontes:** RSSSF (lista de campeões, com o vice; páginas por ano: os primeiros colocados de 1992 a 1994 e de 1998, a tabela de 2001, os jogos de 1999 em diante); ogol (conferência, rodada e data); Wikipédia em inglês (tabela das temporadas que têm artigo). A ESPN não tem a liga.

**Clubes:** nomes árabes com hífen; "Al-Merreikh" é o de Omdurman, e os outros Hilal, Merreikh e Ahli levam a cidade ("Al-Hilal de Omdurman": o "Al-Hilal" puro já é o saudita). Regras em `coleta/sdn-1/clubes_sdn.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Pontos 3-1-0 em todas as tabelas.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 24.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (37): 1962, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974 (1), 1974 (2), 1975, 1977, 1978, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 2001, 2002, 2003.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 90 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 966 | 97% | 0% | 100% | 0% | 0% | 0% | 1% | 0.0 |
| 2010s | 11 | 2464 | 100% | 0% | 69% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 977 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1962: 1 clubes
- 1964 a 1965: 2 clubes
- 1966: 1 clubes
- 1967 a 1969: 2 clubes
- 1970: 1 clubes
- 1971 a 1972: 2 clubes
- 1973 a 1974 (1): 1 clubes
- 1974 (2): 2 clubes
- 1975: 1 clubes
- 1977: 2 clubes
- 1978: 1 clubes
- 1981 a 1988: 2 clubes
- 1989: 1 clubes
- 1990 a 1992: 2 clubes
- 1993 a 1994: 3 clubes
- 1995 a 1997: 2 clubes
- 1998: 3 clubes
- 1999 a 2002: 14 clubes
- 2003 a 2008: 12 clubes
- 2009: 13 clubes
- 2010 a 2014: 14 clubes
- 2015: 15 clubes
- 2016 a 2018: 18 clubes
- 2018/19: 16 clubes
- 2019/20: 17 clubes
- 2020/21 a 2022: 16 clubes
- 2022/23: 18 clubes
- 2025: 23 clubes
- 2026: 26 clubes

**Pontos por vitória:**

- 1962 a 1991: 2
- 1992 a 2026: 3

**Nome oficial:**

- 1962 a 1991: Campeonato Sudanês (Shield)
- 1992 a 2026: Sudan Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1962: sem jogos (só o campeão)
- 1964 a 1965: sem jogos (só o campeão e o vice)
- 1966: sem jogos (só o campeão)
- 1967 a 1969: sem jogos (só o campeão e o vice)
- 1970: sem jogos (só o campeão)
- 1971 a 1972: sem jogos (só o campeão e o vice)
- 1973 a 1974 (1): sem jogos (só o campeão)
- 1974 (2): sem jogos (só o campeão e o vice)
- 1975: sem jogos (só o campeão)
- 1977: sem jogos (só o campeão e o vice)
- 1978: sem jogos (só o campeão)
- 1981 a 1988: sem jogos (só o campeão e o vice)
- 1989: sem jogos (só o campeão)
- 1990 a 1991: sem jogos (só o campeão e o vice)
- 1992 a 1994: sem jogos (só a classificação incompleta)
- 1995 a 1997: sem jogos (só o campeão e o vice)
- 1998: sem jogos (só a classificação incompleta)
- 1999: 2 grupos + fase final
- 2000: pontos corridos
- 2001: sem jogos (só a tabela final)
- 2002: jogos incompletos (só os resultados conhecidos)
- 2003: jogos incompletos (só os jogos do Al-Hilal)
- 2004: pontos corridos
- 2005: pontos corridos + desempate
- 2006 a 2007: pontos corridos
- 2008 a 2009: pontos corridos + desempate
- 2010 a 2017: pontos corridos
- 2018 a 2018/19: 2 grupos + grupos do título e do rebaixamento
- 2019/20 a 2022: pontos corridos
- 2022/23: temporada não terminada
- 2025 a 2026: 4 grupos + fase final

**Fases e grupos de cada edição com mais de uma fase:**

- 1999: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2005: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2008: Primeira fase (liga); Desempate do rebaixamento (mata_mata, ida_volta)
- 2009: Primeira fase (liga); Desempate do rebaixamento (mata_mata, ida_volta)
- 2018: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 2018/19: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 2025: Primeira fase (grupos, 4 grupos); Fase final (liga)
- 2026: Primeira fase (grupos, 4 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 31 edições
- lista de campeões da RSSSF: 30 edições

**Observações das edições:**

- 1962: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1964: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1965: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1966: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1967: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1968: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1969: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1970: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1971: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1972: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1973: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1974 (1): a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1974 (2): a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1975: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1977: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1978: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1981: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1982: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1983: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1984: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1985: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1986: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1987: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1988: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1989: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1990: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1991: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1992: a RSSSF só traz os primeiros colocados
- 1993: a RSSSF só traz os primeiros colocados
- 1994: a RSSSF só traz os primeiros colocados
- 1995: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1996: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1997: a RSSSF só traz o campeão (e o vice, quando a lista o dá)
- 1998: a RSSSF só traz os primeiros colocados
- 2001: a RSSSF só traz a tabela final
- 2022/23: abandonado (guerra civil), sem campeão

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Hilal de Omdurman: 34
- Al-Merreikh: 23
- Al-Mawrada: 1
- Burri: 1
- Al-Hilal de Port Sudan: 1
- Sem campeão: 2022/23

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1962 | Al-Hilal de Omdurman | — |
| 1964 | Al-Hilal de Omdurman | Al-Merreikh |
| 1965 | Al-Hilal de Omdurman | Al-Shati de Atbara |
| 1966 | Al-Hilal de Omdurman | — |
| 1967 | Al-Hilal de Omdurman | Al-Merreikh |
| 1968 | Al-Mawrada | Al-Hilal de Omdurman |
| 1969 | Burri | Al-Merreikh |
| 1970 | Al-Merreikh | — |
| 1971 | Al-Merreikh | Al-Hilal de Omdurman |
| 1972 | Al-Merreikh | Al-Hilal de Omdurman |
| 1973 | Al-Merreikh | — |
| 1974 (1) | Al-Hilal de Omdurman | — |
| 1974 (2) | Al-Merreikh | Al-Hilal de Omdurman |
| 1975 | Al-Merreikh | — |
| 1977 | Al-Merreikh | Al-Hilal de Omdurman |
| 1978 | Al-Merreikh | — |
| 1981 | Al-Hilal de Omdurman | Hay Al-Arab |
| 1982 | Al-Merreikh | Al-Ahli de Wad Medani |
| 1983 | Al-Hilal de Omdurman | Al-Merreikh |
| 1984 | Al-Hilal de Omdurman | Al-Merreikh |
| 1985 | Al-Merreikh | Al-Merreikh de El Obeid |
| 1986 | Al-Hilal de Omdurman | Al-Merreikh |
| 1987 | Al-Hilal de Omdurman | Al-Mawrada |
| 1988 | Al-Hilal de Omdurman | Al-Merreikh |
| 1989 | Al-Hilal de Omdurman | — |
| 1990 | Al-Merreikh | Al-Mawrada |
| 1991 | Al-Hilal de Omdurman | Al-Merreikh |
| 1992 | Al-Hilal de Port Sudan | Al-Merreikh |
| 1993 | Al-Merreikh | Al-Mawrada |
| 1994 | Al-Hilal de Omdurman | Al-Merreikh |
| 1995 | Al-Hilal de Omdurman | Al-Mawrada |
| 1996 | Al-Hilal de Omdurman | Al-Mawrada |
| 1997 | Al-Merreikh | Al-Mawrada |
| 1998 | Al-Hilal de Omdurman | Al-Merreikh |
| 1999 | Al-Hilal de Omdurman | Hay Al-Arab |
| 2000 | Al-Merreikh | Al-Hilal de Omdurman |
| 2001 | Al-Merreikh | Al-Hilal de Omdurman |
| 2002 | Al-Merreikh | Al-Hilal de Omdurman |
| 2003 | Al-Hilal de Omdurman | Al-Merreikh |
| 2004 | Al-Hilal de Omdurman | Al-Merreikh |
| 2005 | Al-Hilal de Omdurman | Al-Merreikh |
| 2006 | Al-Hilal de Omdurman | Al-Merreikh |
| 2007 | Al-Hilal de Omdurman | Al-Merreikh |
| 2008 | Al-Merreikh | Al-Hilal de Omdurman |
| 2009 | Al-Hilal de Omdurman | Al-Merreikh |
| 2010 | Al-Hilal de Omdurman | Al-Merreikh |
| 2011 | Al-Merreikh | Al-Hilal de Omdurman |
| 2012 | Al-Hilal de Omdurman | Al-Merreikh |
| 2013 | Al-Merreikh | Al-Hilal de Omdurman |
| 2014 | Al-Hilal de Omdurman | Al-Merreikh |
| 2015 | Al-Merreikh | Al-Hilal de Omdurman |
| 2016 | Al-Hilal de Omdurman | Al-Merreikh |
| 2017 | Al-Hilal de Omdurman | Al-Merreikh |
| 2018 | Al-Merreikh | Al-Hilal de Omdurman |
| 2018/19 | Al-Merreikh | Al-Hilal de Omdurman |
| 2019/20 | Al-Merreikh | Al-Hilal de Omdurman |
| 2020/21 | Al-Hilal de Omdurman | Al-Merreikh |
| 2022 | Al-Hilal de Omdurman | Al-Merreikh |
| 2022/23 | — | — |
| 2025 | Al-Hilal de Omdurman | Al-Merreikh |
| 2026 | Al-Hilal de Omdurman | Al-Merreikh |

**Rebaixados marcados na classificação:** 54 em 24 edições (só onde a tabela publicada marca a queda); quem mais caiu: Al-Ahli de Wad Medani (4), Hay Al-Arab (3), Al-Ittihad de Wad Medani (3), Al-Ahli de Atbara (3), Al-Merghani (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2013: Al-Nsor -3
- 2018: Al-Hilal de Omdurman -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sdn-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 5)

- **soed2026 · 469:** «1.Al-Merreikh (Omdurman)          7   7  0  0  23- 3  21       Champions» → «1.Al-Hilal (Omdurman)             7   7  0  0  16- 1  21       Champions»: decisão de novembro do comitê de recursos: vale o 0-1 de campo no clássico de 10/06; título do Al-Hilal
- **soed2026 · 539:** «1.Al-Merreikh (Omdurman)          7   7  0  0  23- 3  21       Champions» → «1.Al-Hilal (Omdurman)             7   7  0  0  16- 1  21       Champions»: decisão de novembro do comitê de recursos: vale o 0-1 de campo no clássico de 10/06; título do Al-Hilal
- **soed2026 · 470:** «2.Al-Hilal (Omdurman)             7   6  0  1  15- 3  18» → «2.Al-Merreikh (Omdurman)          7   6  0  1  21- 4  18»: decisão de novembro do comitê de recursos: vale o 0-1 de campo no clássico de 10/06; título do Al-Hilal
- **soed2026 · 540:** «2.Al-Hilal (Omdurman)             7   6  0  1  15- 3  18» → «2.Al-Merreikh (Omdurman)          7   6  0  1  21- 4  18»: decisão de novembro do comitê de recursos: vale o 0-1 de campo no clássico de 10/06; título do Al-Hilal
- **soedchamp · 108:** «2026   Al-Merreikh (Omdurman)                  Al-Hilal (Omdurman)» → «2026   Al-Hilal (Omdurman)                     Al-Merreikh (Omdurman)»: decisão de novembro do comitê de recursos: vale o 0-1 de campo no clássico de 10/06; título do Al-Hilal

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 4)

- **2009 · soed09:286:** [nota = a Wikipédia en (matriz de resultados de 2009) e o ogol dão 1-0; fica a RSSSF, que fecha com a tabela da página (SDN1-005)] placar diferente na Wikipédia e no ogol (nota)
- **2009 · soed09:98:** [nota = a Wikipédia en (matriz de resultados de 2009) dá 3-0; fica a RSSSF, que fecha com a tabela da página (SDN1-005)] placar diferente na Wikipédia (nota)
- **2022/23 · soed2023:484:** [descartado] nota ("Rounds ... not played") lida como jogo
- **2026 · soed2026:534:** [gm = 0, gv = 1, oficial = None, nota = dado 2-0 ao Al-Merreikh em 13/07 (o Al-Hilal escalou 8 estrangeiros; o limite é 5); em novembro o comitê de recursos da federação anulou a decisão e o 0-1 de campo voltou a valer; o Al-Merreikh recorreu ao CAS] a RSSSF parou na decisão de julho (2-0, título do Al-Merreikh); ogol, Wikipédia e as notícias de novembro (goal.com, panafricafootball.com) dão o 1-0 de campo e o título ao Al-Hilal; o recurso ao CAS segue pendente

### Divergências entre fontes já explicadas (`EXPLICACOES`, 11)

- **1967:** A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- **1968:** A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- **1969:** A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- **1971:** A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- **1973:** A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- **1975:** A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- **1978:** A lista de campeões da Wikipédia em inglês ("Championship history", sem vice) começa em 1965 e diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973 do Al-Hilal). Fica a RSSSF, que dá o campeão e o vice de cada ano (escopo aprovado).
- **1988:** As Wikipédias en, fr e ar dão o Al-Mawrada campeão; a RSSSF dá o Al-Hilal de Omdurman, com o Al-Merreikh vice. Fica a RSSSF (decisão D-44 do Guilherme, 09/12/2026), com esta nota.
- **2018/19:** Os jogos da fase final e do grupo do rebaixamento anteriores a 20/06 foram anulados ("all matches played prior to Jun 20 were annulled") e ficam fora do pacote.
- **2025:** Três clubes empataram com 14 pontos na fase final; a ordem é a do confronto direto (RSSSF). O ogol não tem o Al-Merreikh de El Obeid x Al-Merreikh dado 0-3 (jogador irregular) e põe o Al-Ahli de Wad Medani em 2º: o vice fica com a RSSSF, a única fonte que dá a ordem.
- **2026:** O clássico de 10/06 (Al-Merreikh 0-1 Al-Hilal) foi dado 2-0 ao Al-Merreikh em 13/07 (o Al-Hilal escalou 8 estrangeiros; o limite é 5), e a RSSSF dá o título ao Al-Merreikh. Em novembro de 2026 o comitê de recursos da federação anulou essa decisão: vale o 0-1 de campo, e o Al-Hilal é o campeão, como no ogol, na Wikipédia e nas notícias (goal.com, panafricafootball.com). O Al-Merreikh recorreu ao CAS; se o CAS mudar, a correção sai (explicacoes.py).

### Identidade dos clubes

Regras em `coleta/sdn-1/clubes_sdn.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes sudaneses: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- nomes árabes com hífen (combinado com o agente da Ásia); o nome puro fica com o clube mais conhecido no Brasil:
  "Al-Hilal" já é o saudita, então o de Omdurman é "Al-Hilal de Omdurman"; "Al-Merreikh" é o de Omdurman (o único
  conhecido); os outros Hilal, Merreikh e Ahli levam a cidade ("Al-Ahli de Cartum", "Al-Merreikh de Kosti");
- as páginas abreviam pela cidade ("Hilal O", "Hilal PS", "Merreikh Ko", "Ahli WM"): cada abreviação na regra do clube;
- o mesmo clube com outro nome, na mesma cidade, é um só, com o nome atual:
  - Al-Khartoum = Khartoum-3 (Cartum); Al-Hilal de Port Sudan = Al-Hilal Al-Sahel; Al-Merreikh de Port Sudan = Merreikh
    Al-Thagher; Al-Merreikh de El Obeid = Al-Merreikh Abyadh; Al-Nil de Hasahisa = Al-Nil de Wad Medani (o "El Neel"
    da Gezira); Al-Merghani = Al-Mirghani (Kassala);
- Hay Al-Arab: um clube só (Port Sudan); as tabelas de 2008 a 2011 o dão como "(Omdurman)" (a conferir);
- "Ahli" sozinho em 2006 é o de Atbara (o único na tabela);
- os times B de 2026 ("Al-Hilal II", "Al-Merreikh II") são clubes à parte.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a "Super league" de 2024 (3 clubes e 2 jogos em Dar es Salaam, não oficial), a liga de Cartum e o jogo de 1934, a copa e as divisões de baixo.
- **Edições sem jogos** (35): 1962, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974 (1), 1974 (2), 1975, 1977, 1978, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 2001.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 2026: título decidido fora de campo. A RSSSF dá o Al-Merreikh (clássico de 10/06 dado 2-0 em 13/07); o comitê de recursos anulou isso em novembro de 2026 e o pacote dá o Al-Hilal de Omdurman, com o 0-1 de campo. O Al-Merreikh recorreu ao CAS: quando sair a decisão, conferir e, se mudar, tirar a correção (explicacoes.py). Conferido em 10/12/2026: sem decisão do CAS (decisão D-28: fica o Al-Hilal; conferir de tempos em tempos).
- 1962 a 1998 (a era do "Shield", o playoff dos campeões provinciais, e os primeiros anos da liga): só o campeão e o vice da RSSSF, mais os primeiros colocados de 1992 a 1994 e de 1998; 2001 só com a tabela; 2002 e 2003 com jogos incompletos. Fonte que resolveria: jornais de Cartum (Al-Ayam, Al-Sahafa) ou o arquivo da federação.
- A lista de campeões da Wikipédia diverge da RSSSF nos anos 1960 e 1970 (um ano deslocada em 1967 a 1969; 1971, 1975 e 1978 cancelados; 1973) e em 1988 (Al-Mawrada); o vice de 1962 a 2006 e o de 2025 só têm a RSSSF.
- Autores dos gols só em 21 gols de 2009; artilheiros e cartões, nenhum. O ogol só tem jogos de 2008 a 2010, 2017 e 2018 em diante.
- Identidade a conferir: Hay Al-Arab "(Omdurman)" nas tabelas de 2008 a 2011 (tratado como o de Port Sudan); Al-Nil de Hasahisa = Al-Nil de Wad Medani; Al-Khartoum = Khartoum-3; "Ahli" sozinho em 2006 = Al-Ahli de Atbara.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/sdn-1.md`):

- SDN1-001 (alta) A campeão 2026 (CAS) — 2026: O comitê de recursos da federação anulou em 09-10/11/2026 a decisão de julho que dava o jogo (2-0) e o título ao Al-Merreikh; o Al-Merreikh anunciou recurso ao CAS (Africa Soccer, 11/11/2026). A RSSSF parou em julho (Al-
- SDN1-002 (media) A vice faltando — 1965: RSSSF soedchamp: '1965 Al-Hilal (Omdurman) | Al-Shati (Atbara)' | SUGESTÃO: vice 'Al-Shati de Atbara' (clube novo, Atbara); fonte: https://www.rsssf.org/tabless/soedchamp.html ; mexer em: coleta/sdn-1/clubes_sdn.py (CLUB
- SDN1-003 (alta) A campeões dos anos 1960-1970 e 1988 — 1962; 1964-1975; 1977; 1978; 1988: As Wikipédias en, fr e ar divergem da RSSSF e entre si: fr = Al-Hilal 1965, 1966, 1969, 1973; Mourada 1967 e 1988; Burri 1968; 1971, 1975, 1976 e 1978-1980 anulados; ar = Al-Hilal 1965, 1967, 1970; 1966 e 1975-1977 sem c
- SDN1-004 (media) C datas (ano errado; cabeçalho com texto) — 2000; 2020/21; 2025: RSSSF soed00 e soed2021 (rodadas em ordem; os jogos são do ano seguinte) e soed2025 | SUGESTÃO: jan-fev de 2000 -> 2001; set/2020 -> set/2021; 2025-07-13; fonte: https://www.rsssf.org/tabless/soed2021.html ; mexer em: o 
- SDN1-005 (media) C placar em dúvida — 2009: Wikipédia en (2009 Sudan Premier League, matriz) dá 1-0 e 3-0; o ogol também dá 1-0 no primeiro (relatório da coleta). A tabela da RSSSF fecha com os placares do pacote; os outros 115 dos 117 jogos da matriz batem | SUGE
- SDN1-006 (baixa) F nome da edição — 1962-1998: O Sudão usa árabe e inglês; a RSSSF fala em 'Shield' | SUGESTÃO: 'Sudan Championship (Shield)' ou 'Campeonato Sudanês (Shield)'; fonte: https://www.rsssf.org/tabless/soedchamp.html ; mexer em: coleta/sdn-1/edicoes.py (no

## 10. Arquivos e comandos

Código em `coleta/sdn-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição da 1ª divisão sudanesa no ogol para data/coleta/sdn-1/ogol/<id>.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Sudão para data/coleta/sdn-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês (wikitexto, pela API) o artigo da liga ("Sudan Premier League") e o de cada temporada |
| `clubes_sdn.py` | Identidade dos clubes sudaneses: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Sudão (sdn-1): de 1962 a 2026, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão sudanesa, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Sudão e grava o pacote em data/coleta/sdn-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/sdn-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/sdn-1/wikipedia/en_<temporada>.txt). A lista de campeões vem do artigo da liga (2ª fonte do campeão); a de artilheiros fica vazia. |

- Fontes baixadas: `data/coleta/sdn-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-sdn-1/`.
- Pacote: `data/coleta/sdn-1/pacote/`; relatório: `docs/coleta/sdn-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sdn-1/baixar_ogol.py
python coleta/sdn-1/baixar_rsssf.py
python coleta/sdn-1/baixar_wikipedia.py
python coleta/sdn-1/importar.py
python coleta/sdn-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py sdn-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

