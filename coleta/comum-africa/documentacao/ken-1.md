# Campeonato Queniano (`ken-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/ken-1/pacote/`, do código `coleta/ken-1/` e do relatório `docs/coleta/ken-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 65, de 1961 a 2025/26; 19 sem jogos.
- **Jogos:** 8790 (8551 com placar); **gols:** 18410; **gols com autor:** 2293 (12%); **cartões:** 0.
- **Clubes:** 131; **artilheiros:** 1 edições com artilheiro (1 linhas, com empates).
- **Classificação final:** 63 edições; **tabelas publicadas guardadas para conferência:** 832 linhas.
- **No banco:** ainda não; **último commit do pacote:** 541ed9fe4.
- **Observação da competição:** Campeonato nacional do Quênia de 1961 a 2025/26, como a lista de campeões da RSSSF (Kenyan National Football League, Super League, Premier League): 62 campeões, e 1961 e 1971 (abandonados) e 2021/22 (anulada) sem campeão. 1962 não teve campeonato. De 2002/03 a 2006/07 houve ligas paralelas; em 2003/04, a liga oficial e o torneio de 8 clubes que deu o título ao Ulinzi Stars.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Quênia (ken-1): de 1961 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional (Kenyan National Football League, Super League, Premier League), como a lista da RSSSF
(tablesk/kenyachamp.html): 62 títulos, de 1963 a 2025/26. Decisões do Guilherme (16/12, opção A nas duas):
- 1961 e 1971 ("abandoned") e 2021/22 ("declared null and void" em 09/11/2023, com o Tusker FC em 1º; a Wikipédia dá o
  Tusker campeão) entram sem campeão, como no Senegal: 65 edições;
- 2003/04: entram a liga oficial (KFF/STC, "apparently won by Coast Stars", sem proclamação) e o torneio de 8 clubes que
  deu o título ao Ulinzi Stars (a RSSSF o conta); a liga rebelde (Kenya National Football League do ICCG/KPFG, ganha pelo
  Utalii) fica de fora.
1962 ("not held") não é edição. Pela RSSSF: 1969 Nakuru All Stars ("other sources: scrapped"; a Wikipédia: "not held");
2002/03 Ulinzi Stars (o título do Nzoia Sugar foi cassado e a final refeita). Ficam de fora a 2026/27 (em andamento), as
copas e as divisões de baixo.

Temporadas como as páginas da RSSSF (ano civil ou duas metades); a lista usa o ano do fim: o "1970" é a 1970/71, o
"2003" a 2002/03 ... o "2007" a 2006/07, o "2019" a 2018/19 ... o "2026" a 2025/26 (ROTULO_LISTA).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão
  ("Premier League", "Kenya Premier League 2010", "Kenya National Soccer League 1963"); linha final None: a copa ou outra
  divisão (FIM_PADRAO).
- o ogol (Kenya Premier League) tem os jogos de 2009 a 2025/26: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 65, de 1961 a 2025/26, como a lista de campeões da RSSSF (`kenyachamp.html`): 62 campeões, e 1961, 1971 e 2021/22 sem campeão. Temporadas como as páginas (ano civil até 2018, duas metades de 2018/19 em diante, e 1970/71 e 2002/03 a 2006/07); a lista usa o ano do fim nesses anos. Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Fontes:** RSSSF (lista de campeões, sem vice; páginas de quase todos os anos: até 1999 jogos e tabelas incompletos, a temporada inteira de 1998 em diante); ogol (Kenya Premier League: os jogos de 2009 a 2025/26, para conferir data e placar); Wikipédia em inglês (lista de campeões, que copia a da RSSSF) e as tabelas dos artigos de temporada em inglês e em francês (3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/ken-1/clubes_ken.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 21.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 2001, 2020/21.
- **Edições sem tabela para conferir** (42): 1961, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970/71, 1971, 1972, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2002, 2003/04, 2004/05, 2005/06.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 8 | 2 | 50% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 149 | 93% | 0% | 5% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 657 | 75% | 0% | 0% | 0% | 0% | 0% | 65% | 0.0 |
| 1990s | 10 | 826 | 55% | 0% | 51% | 0% | 0% | 0% | 24% | 0.0 |
| 2000s | 10 | 2530 | 74% | 0% | 39% | 0% | 0% | 0% | 8% | 0.0 |
| 2010s | 11 | 2805 | 100% | 0% | 100% | 0% | 0% | 0% | 5% | 0.0 |
| 2020s | 6 | 1821 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1961: 0 clubes
- 1963: 10 clubes
- 1964 a 1965: 12 clubes
- 1966: 1 clubes
- 1967: 12 clubes
- 1968 a 1969: 1 clubes
- 1970/71: 3 clubes
- 1971: 0 clubes
- 1972: 1 clubes
- 1973: 3 clubes
- 1974: 16 clubes
- 1975: 14 clubes
- 1976: 12 clubes
- 1977: 13 clubes
- 1978 a 1979: 3 clubes
- 1980: 13 clubes
- 1981 a 1982: 18 clubes
- 1983: 20 clubes
- 1984 a 1985: 18 clubes
- 1986: 20 clubes
- 1987: 19 clubes
- 1988 a 1993: 1 clubes
- 1994: 21 clubes
- 1995: 1 clubes
- 1996: 18 clubes
- 1997: 17 clubes
- 1998: 19 clubes
- 1999: 21 clubes
- 2000: 24 clubes
- 2001: 20 clubes
- 2002: 22 clubes
- 2002/03: 24 clubes
- 2003/04: 17 clubes
- 2004/05: 24 clubes
- 2005/06 a 2006/07: 20 clubes
- 2008 a 2016: 16 clubes
- 2017 a 2025/26: 18 clubes

**Pontos por vitória:**

- 1961 a 2025/26: 3

**Nome oficial:**

- 1961 a 1972: Kenyan National Football League
- 1973: Kenyan Super League
- 1974 a 1996: Kenyan National Football League
- 1997: Kenyan Super League
- 1998 a 2025/26: Kenyan Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1961: temporada não terminada
- 1963 a 1964: sem jogos (só a tabela final)
- 1965: sem jogos (só a classificação incompleta)
- 1966: sem jogos (só o campeão)
- 1967 a 1968: jogos incompletos (só os resultados que a página traz)
- 1969: sem jogos (só o campeão)
- 1970/71: jogos incompletos (só os resultados que a página traz)
- 1971: temporada não terminada
- 1972: sem jogos (só o campeão)
- 1973: pontos corridos
- 1974: sem jogos (só a tabela final)
- 1975: jogos incompletos (só os resultados que a página traz)
- 1976: sem jogos (só a classificação incompleta)
- 1977 a 1980: jogos incompletos (só os resultados que a página traz)
- 1981: sem jogos (só a classificação incompleta)
- 1982: sem jogos (só a tabela final)
- 1983 a 1985: jogos incompletos (só os resultados que a página traz)
- 1986: sem jogos (só a tabela final)
- 1987: jogos incompletos (só os resultados que a página traz)
- 1988 a 1991: sem jogos (só o campeão)
- 1992 a 1993: jogos incompletos (só os resultados que a página traz)
- 1994: sem jogos (só a tabela final)
- 1995: jogos incompletos (só os resultados que a página traz)
- 1996: sem jogos (só a tabela final)
- 1997 a 2000: jogos incompletos (só os resultados que a página traz)
- 2001: pontos corridos
- 2002: jogos incompletos (só os resultados que a página traz)
- 2002/03: 2 grupos + jogos de classificação + mata-mata
- 2003/04 a 2005/06: jogos incompletos (só os resultados que a página traz)
- 2006/07 a 2020/21: pontos corridos
- 2021/22: temporada não terminada
- 2022/23 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2000: Primeira fase (grupos, 2 grupos); Eliminatórias (mata_mata, ida_volta); Fase final (liga)
- 2002: Primeira fase (grupos, 2 grupos); Jogos de classificação (liga); Fase final (liga)
- 2002/03: Primeira fase (grupos, 2 grupos); Jogos de classificação (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2003/04: Primeira fase (liga); Jogos de classificação (liga); Fase final (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2004/05: Primeira fase (grupos, 2 grupos); Jogos de classificação (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 52 edições
- lista de campeões da RSSSF: 11 edições

**Observações das edições:**

- 1961: campeonato abandonado ("abandoned"), sem campeão
- 1963: a RSSSF só traz a tabela final
- 1964: a RSSSF só traz uma tabela "reportada" (faltam quatro jogos, sem resultado)
- 1965: a RSSSF só traz a tabela final "reportada", com os números completos só do campeão
- 1966: a RSSSF só traz o campeão
- 1968: a RSSSF só traz os jogos do Gor Mahia (o mando não é certo) e os participantes
- 1969: a RSSSF só traz o campeão (Nakuru All Stars; "other sources: scrapped", a Wikipédia en: "not held"): vale a RSSSF
- 1970/71: temporada de 1970, terminada em março de 1971; a RSSSF só traz o topo da tabela e alguns jogos
- 1971: campeonato abandonado ("abandoned"), sem campeão
- 1972: a RSSSF só traz o campeão
- 1974: a RSSSF só traz a tabela final
- 1976: a RSSSF só traz a tabela final "reportada" (uma linha sem as vitórias, empates e derrotas)
- 1977: a classificação é a tabela final "reportada", que a própria RSSSF chama de "patently absurd"; os jogos são só os resultados conhecidos
- 1981: a RSSSF só traz a tabela final (os gols do Kenya Textile Mills e do Re-Union estão errados na fonte da página)
- 1982: a RSSSF só traz a tabela final
- 1985: a classificação é a tabela de pouco antes do fim da temporada (falta a última rodada)
- 1986: a RSSSF só traz a tabela final
- 1987: a classificação é a tabela final, só com os pontos; a página traz uma tabela de agosto e parte dos jogos
- 1988: a RSSSF só traz o campeão
- 1989: a RSSSF só traz o campeão
- 1990: a RSSSF só traz o campeão
- 1991: a RSSSF só traz o campeão
- 1994: a RSSSF só traz a tabela final
- 1996: a RSSSF só traz a tabela final
- 1999: a classificação é a tabela final "reportada" ("Reported Standings"), só com os jogos e os pontos
- 2003/04: duas ligas: a oficial (KFF/STC; "apparently won by Coast Stars", sem proclamação) e a dos clubes rebeldes (KNFL, ganha pelo Utalii, fora do pacote); o título foi para o Ulinzi Stars, vencedor do torneio de 8 clubes (4 de cada liga; final Ulinzi 2-2 Tusker, 4-3 nos pênaltis), que a RSSSF conta (decisão do Guilherme, 16/12/2026)
- 2021/22: temporada anulada pela federação ("declared null and void" em 09/11/2023), sem campeão; o Tusker FC terminou em 1º (a Wikipédia o dá como campeão; decisão do Guilherme, 16/12/2026: vale a RSSSF)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Gor Mahia: 22
- AFC Leopards: 12
- Tusker FC: 12
- Ulinzi Stars: 4
- Nakuru All Stars: 2
- Luo Union: 2
- Oserian: 2
- Feisal FC: 1
- Utalii FC: 1
- Sony Sugar: 1
- Mathare United: 1
- Sofapaka: 1
- Kenya Police: 1
- Sem campeão: 1961, 1971, 2021/22

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1961 | — | — |
| 1963 | Nakuru All Stars | Feisal FC |
| 1964 | Luo Union | Mwenge |
| 1965 | Feisal FC | Luo Union |
| 1966 | AFC Leopards | — |
| 1967 | AFC Leopards | Kisumu All Stars |
| 1968 | Gor Mahia | — |
| 1969 | Nakuru All Stars | — |
| 1970/71 | AFC Leopards | Tusker FC |
| 1971 | — | — |
| 1972 | Tusker FC | — |
| 1973 | AFC Leopards | Nakuru Wanderers |
| 1974 | Gor Mahia | Luo Union |
| 1975 | Luo Union | Gor Mahia |
| 1976 | Gor Mahia | Luo Union |
| 1977 | Tusker FC | Gor Mahia |
| 1978 | Tusker FC | Gor Mahia |
| 1979 | Gor Mahia | Re-Union |
| 1980 | AFC Leopards | Gor Mahia |
| 1981 | AFC Leopards | Gor Mahia |
| 1982 | AFC Leopards | Gor Mahia |
| 1983 | Gor Mahia | Scarlet |
| 1984 | Gor Mahia | AFC Leopards |
| 1985 | Gor Mahia | AFC Leopards |
| 1986 | AFC Leopards | Gor Mahia |
| 1987 | Gor Mahia | AFC Leopards |
| 1988 | AFC Leopards | — |
| 1989 | AFC Leopards | — |
| 1990 | Gor Mahia | — |
| 1991 | Gor Mahia | — |
| 1992 | AFC Leopards | — |
| 1993 | Gor Mahia | — |
| 1994 | Tusker FC | Gor Mahia |
| 1995 | Gor Mahia | — |
| 1996 | Tusker FC | AFC Leopards |
| 1997 | Utalii FC | Gor Mahia |
| 1998 | AFC Leopards | Mumias Sugar |
| 1999 | Tusker FC | Mumias Sugar |
| 2000 | Tusker FC | Oserian |
| 2001 | Oserian | Mathare United |
| 2002 | Oserian | Nzoia Sugar |
| 2002/03 | Ulinzi Stars | Coast Stars |
| 2003/04 | Ulinzi Stars | Tusker FC |
| 2004/05 | Ulinzi Stars | Tusker FC |
| 2005/06 | Sony Sugar | Tusker FC |
| 2006/07 | Tusker FC | Mathare United |
| 2008 | Mathare United | Sony Sugar |
| 2009 | Sofapaka | Mathare United |
| 2010 | Ulinzi Stars | Gor Mahia |
| 2011 | Tusker FC | Ulinzi Stars |
| 2012 | Tusker FC | Gor Mahia |
| 2013 | Gor Mahia | AFC Leopards |
| 2014 | Gor Mahia | Sofapaka |
| 2015 | Gor Mahia | Ulinzi Stars |
| 2016 | Tusker FC | Gor Mahia |
| 2017 | Gor Mahia | Sofapaka |
| 2018 | Gor Mahia | Bandari de Mombasa |
| 2018/19 | Gor Mahia | Bandari de Mombasa |
| 2019/20 | Gor Mahia | Kakamega Homeboyz |
| 2020/21 | Tusker FC | KCB |
| 2021/22 | — | — |
| 2022/23 | Gor Mahia | Tusker FC |
| 2023/24 | Gor Mahia | Tusker FC |
| 2024/25 | Kenya Police | Gor Mahia |
| 2025/26 | Gor Mahia | AFC Leopards |

**Rebaixados marcados na classificação:** 92 em 31 edições (só onde a tabela publicada marca a queda); quem mais caiu: Pan Paper (5), Kisumu Telkom (3), Bandari de Mombasa (3), Re-Union (3), Nairobi City Stars (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1963: Nakuru All Stars -8
- 1963: Feisal FC -7
- 1963: Mwenge -6
- 1963: Imara FC -6
- 1963: Luo Union -5
- 1963: Kakamega FC -4
- 1963: Nairobi Heroes -2
- 1963: Samia Union -2
- 1963: Marama -1
- 1964: Luo Union -9
- 1964: Mwenge -7
- 1964: Feisal FC -7
- 1964: Kisumu (1964) -5
- 1964: Nakuru All Stars -5
- 1964: Juventus FC -5
- 1964: Caledonians de Nairobi -4
- 1964: Imara FC -3
- 1964: AFC Leopards -2
- 1964: Black Stars (1964) -2
- 1964: Kakamega FC -3
- 1964: Nairobi Heroes -1
- 1965: Feisal FC -7
- 1965: Nairobi Wanderers -3
- 1965: Kakamega FC -3
- 1965: Brazil (1965) -2
- 1965: Eldoret (1965) -2
- 1965: Black Stars (1964) -2
- 1967: AFC Leopards -18
- 1967: Kisumu All Stars -15
- 1967: Luo Sports Club -11
- 1967: Harambee Maseno -11
- 1967: Feisal FC -11
- 1967: Imara FC -9
- 1967: Lake Warriors -9
- 1967: Nakuru All Stars -7
- 1967: Mwenge -8
- 1967: FC Kitale -6
- 1967: Nairobi Wanderers -2
- 1967: Homa Bay Silver Stars -2
- 1970/71: AFC Leopards -17
- 1973: AFC Leopards -2
- 1973: Nakuru Wanderers -1
- 1974: Gor Mahia -24
- 1974: Luo Union -22
- 1974: Tusker FC -18
- 1974: Mwenge -18
- 1974: Kenya Prisons -18
- 1974: Champion FC -16
- 1974: Bata Bullets -11
- 1974: Black Mamba -8
- 1974: Nakuru Wanderers -6
- 1974: Benham -10
- 1974: Kenya Farmers Association -11
- 1974: Hakati Sportif -9
- 1974: Lake Warriors -7
- 1974: Kisumu All Stars -7
- 1974: Digo United -5
- 1974: Feisal FC -3
- 1975: Luo Union -20
- 1975: Gor Mahia -19
- 1975: AFC Leopards -13
- 1975: Mwenge -15
- 1975: Tusker FC -14
- 1975: Imara FC -9
- 1975: Bata Bullets -10
- 1975: Kenya Police -7
- 1975: Champion FC -4
- 1975: Black Mamba -4
- 1975: Kisumu All Stars -3
- 1976: Gor Mahia -17
- 1976: Luo Union -13
- 1976: Tusker FC -12
- 1976: Mwenge -11
- 1976: AFC Leopards -8
- 1976: Imara FC -9
- 1976: Nakuru Wanderers -9
- 1976: Kenya Prisons -7
- 1976: Kenya Police -6
- 1976: MoW Kakamega -4
- 1976: Champion FC -1
- 1977: Tusker FC -12
- 1977: Gor Mahia -11
- 1977: AFC Leopards -10
- 1977: Kenya Farmers Association -10
- 1977: Luo Union -8
- 1977: Mwenge -4
- 1977: Kisumu Black Mamba -3
- 1977: Imara FC -4
- 1977: Nakuru Wanderers -4
- 1977: Western Stars -3
- 1977: Kenya Prisons -4
- 1977: Black Mamba -2
- 1977: Black Stars (1964) -4
- 1980: AFC Leopards -17
- 1980: Gor Mahia -13
- 1980: MoW Kakamega -13
- 1980: Kenya Farmers Association -14
- 1980: Tusker FC -12
- 1980: Hakati Sportif -7
- 1980: Re-Union -9
- 1980: Lake Warriors -9
- 1980: Nakuru Wanderers -8
- 1980: Kahawa Cannons -7
- 1980: Imara FC -6
- 1980: Kisumu All Stars -4
- 1980: Benham -2
- 1981: AFC Leopards -26
- 1981: Gor Mahia -21
- 1981: Kenya Textile Mills -16
- 1981: Tusker FC -15
- 1981: MoW Kakamega -16
- 1981: Lake Warriors -16
- 1981: Re-Union -13
- 1981: Nzoia Sugar -13
- 1981: Bata Bullets -14
- 1981: Feisal FC -11
- 1981: Hakati Sportif -13
- 1981: Scarlet -9
- 1981: Nakuru Wanderers -13
- 1981: Kenya Farmers Association -10
- 1981: Kisumu Telkom -9
- 1981: Kenya Police -8
- 1981: Kahawa Cannons -5
- 1981: Mwangaza -3
- 1982: AFC Leopards -24
- 1982: Gor Mahia -20
- 1982: Tusker FC -19
- 1982: Scarlet -20
- 1982: Bata Bullets -16
- 1982: Kenya Textile Mills -17
- 1982: MoW Kakamega -14
- 1982: Kenatco -12
- 1982: Transcom -12
- 1982: Re-Union -11
- 1982: Nzoia Sugar -11
- 1982: Kahawa United -10
- 1982: Lake Warriors -9
- 1982: Hakati Sportif -8
- 1982: Busia United -7
- 1982: Kisumu All Stars -6
- 1982: Feisal FC -7
- 1982: Stony Athi -5
- 1983: Gor Mahia -27
- 1983: Scarlet -26
- 1983: AFC Leopards -21
- 1983: Tusker FC -15
- 1983: Bata Bullets -19
- 1983: Motcom -19
- 1983: Kisumu Telkom -19
- 1983: Kenya Textile Mills -18
- 1983: Transcom -15
- 1983: Nzoia Sugar -10
- 1983: Kahawa United -10
- 1983: Eldoret FC -13
- 1983: Re-Union -12
- 1983: Cargo -12
- 1983: Nakuru Wanderers -10
- 1983: Benham -6
- 1983: Imara FC -8
- 1983: Kenatco -7
- 1983: Blue Triangle -2
- 1983: Pan Paper -3
- 1984: Gor Mahia -24
- 1984: AFC Leopards -22
- 1984: Scarlet -22
- 1984: Tusker FC -16
- 1984: Bata Bullets -14
- 1984: Motcom -13
- 1984: Nzoia Sugar -11
- 1984: Eldoret FC -13
- 1984: Kenya Textile Mills -12
- 1984: Transcom -11
- 1984: Kisumu Telkom -12
- 1984: Re-Union -11
- 1984: Kisumu All Stars -11
- 1984: Cargo -8
- 1984: Kahawa United -8
- 1984: Kahawa Cannons -8
- 1984: Benham -4
- 1984: Mombasa Wanderers -1
- 1985: Gor Mahia -24
- 1985: AFC Leopards -23
- 1985: Tusker FC -19
- 1985: Scarlet -17
- 1985: Bata Bullets -13
- 1985: Kisumu Telkom -13
- 1985: Motcom -12
- 1985: Transcom -14
- 1985: Re-Union -10
- 1985: Shabana -10
- 1985: Nzoia Sugar -9
- 1985: Kenya Textile Mills -8
- 1985: Nakuru Police -11
- 1985: Baruti -8
- 1985: FC Kitale -8
- 1985: Maziwa -7
- 1985: Eldoret FC -5
- 1985: Mombasa Wanderers -3
- 1986: AFC Leopards -33
- 1986: Gor Mahia -26
- 1986: Scarlet -16
- 1986: Tusker FC -15
- 1986: Kahawa United -16
- 1986: Shabana -18
- 1986: Motcom -14
- 1986: Bata Bullets -16
- 1986: Kenya Textile Mills -17
- 1986: Re-Union -13
- 1986: Kisumu Telkom -13
- 1986: Nzoia Sugar -10
- 1986: Mumias Sugar -10
- 1986: Transcom -11
- 1986: Mombasa Wanderers -10
- 1986: FC Kitale -6
- 1986: Black Mamba -6
- 1986: Blue Triangle -7
- 1986: Nakuru Police -6
- 1986: Posta Eldoret -4
- 1994: Tusker FC -26
- 1994: Gor Mahia -23
- 1994: Utalii FC -18
- 1994: Eldoret FC -17
- 1994: AFC Leopards -19
- 1994: Mumias Sugar -17
- 1994: Eldoret KCC -13
- 1994: Kisumu Telkom -15
- 1994: Alaskan FC -19
- 1994: Nzoia Sugar -16
- 1994: Bandari de Mombasa -14
- 1994: Waterworks -13
- 1994: Re-Union -9
- 1994: Shabana -13
- 1994: Scarlet -11
- 1994: Sony Sugar -11
- 1994: Transcom -8
- 1994: Kenya Prisons -8
- 1994: Barclays -8
- 1994: AFC Kamili -9
- 1994: Muhoroni -4
- 1997: AFC Leopards -1
- 2002: Kenya Pipeline -2
- 2002: Mombasa Heroes +3
- 2005/06: Securicor -3
- 2005/06: Gor Mahia -3
- 2016: Gor Mahia -3
- 2016: AFC Leopards -3
- 2020/21: AFC Leopards -3
- 2020/21: Gor Mahia -3
- 2022/23: AFC Leopards -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ken-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 11)

- **2014 · kenya2014:400:** [oficial = (2, 0)] vale o 2-0 dado pela KPL ao Tusker ("awarded 2-0 by KPL"); o 2-0 ao Muhoroni dado pela FKF foi anulado pela KPL ("declared void by the KPL"); com isso o Tusker e o Muhoroni fecham com a tabela da RSSSF e a da Wikipédia (pesquisa de 25/12, A1)
- **2006/07 · kenya07:403:** [descartado] linha repetida: o Coast Stars 2-3 Red Berets de 15/04/2007 já está na linha 400; a tabela conta um jogo só (pesquisa de 25/12, A3)
- **2006/07 · kenya07:455:** [oficial = None, obs = o tribunal da KFF (IDAT) deu o jogo ao Coast Stars em 23/01/2008, mas a FIFA derrubou a decisão em 28/02/2008 ("KCB therefore remain at the top level"): vale o placar de campo, como na tabela da página] fica o 2-0 de campo do Sony: o tribunal da KFF (IDAT) deu o jogo ao Coast Stars em 23/01/2008, mas a FIFA derrubou a decisão em 28/02/2008 ("KCB therefore remain at the top level"): vale o placar de campo, como na tabela da página (pesquisa de 25/12, A3)
- **2006/07 · kenya07:617:** [oficial = None, obs = o tribunal da KFF (IDAT) deu o jogo ao Coast Stars em 23/01/2008, mas a FIFA derrubou a decisão em 28/02/2008 ("KCB therefore remain at the top level"): vale o placar de campo, como na tabela da página] fica o 1-1 de campo: o tribunal da KFF (IDAT) deu o jogo ao Coast Stars em 23/01/2008, mas a FIFA derrubou a decisão em 28/02/2008 ("KCB therefore remain at the top level"): vale o placar de campo, como na tabela da página (pesquisa de 25/12, A3)
- **2002 · kenya02:328:** [inverte = True, obs = mando pelo Daily Nation de 24/06/2002 ("defeat hosts Kisima Bombers 2-1 in Meru"); a página da RSSSF põe o Nzoia como mandante] mando invertido na página: o Kisima Bombers era o dono da casa, em Meru (Daily Nation de 24/06/2002, "defeat hosts Kisima Bombers 2-1 in Meru"; pesquisa de 25/12, B5)
- **2003/04 · kenya04:679:** [data = 2004-09-11] o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)
- **2003/04 · kenya04:681:** [data = 2004-09-13] o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)
- **2003/04 · kenya04:684:** [data = 2004-09-15] o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)
- **2003/04 · kenya04:694:** [data = 2004-09-12] o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)
- **2003/04 · kenya04:697:** [data = 2004-09-14] o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)
- **2003/04 · kenya04:700:** [data = 2004-09-16] o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 2)

- **1999:** Gor Mahia 1-0 Brooke Bond (, rsssf:kenya99:512 nation:181099/Sports/Sports10.html) resultado do Daily Nation de 18/10/1999 (nationaudio.com, 181099/Sports/Sports10.html): City Stadium, Nairóbi, gol de Odidi (12'); a página da RSSSF traz o jogo sem placar
- **1999:** Eldoret KCC 1-1 Ulinzi Stars (, rsssf:kenya99:510 nation:181099/Sports/Sports10.html) resultado do Daily Nation de 18/10/1999 (nationaudio.com, 181099/Sports/Sports10.html): estádio Kipchoge Keino, Eldoret, gols de Nyangweso (46') e Kilibwa (68'); rodada de 16 a 18/10/1999; a página da RSSSF traz o jogo sem placar

### Divergências entre fontes já explicadas (`EXPLICACOES`, 11)

- **1999:** a tabela final "reportada" (os 21 clubes com 40 jogos) entra no lugar da tabela do African Soccer do meio da temporada, que vinha partida em duas, sem o KCB e o Kisumu All Stars (pesquisa de 25/12, D1); o título é do Tusker FC, como na lista da RSSSF (o Mumias, com os mesmos 73 pontos e na frente pelo saldo, foi punido pelo 10-0 armado contra o Kisumu All Stars: "the title is awarded to Tusker"), e o Mumias segue em 2º
- **1999:** "Eldoret FC" é o Rivatex renomeado ("Rivatex changed name to Eldoret FC during the season"; Daily Nation de 17/05 e 19/07/1999), não o Eldoret KCC: o Eldoret KCC 1-2 Eldoret FC de 30/10 era lido como KCC x KCC (pesquisa de 25/12, B1)
- **1999:** dois jogos da rodada 34 que a página traz sem placar entram com o resultado do Daily Nation de 18/10/1999 (pesquisa de 25/12, B2)
- **2000:** "Eldoret FC" (o Rivatex renomeado em 1999) é um clube, e o Eldoret KCC é outro: os 9 jogos e a linha do grupo B do Eldoret FC iam para o Eldoret KCC (pesquisa de 25/12, B1)
- **2000:** grupo de cada jogo pelas tabelas dos dois grupos (as rodadas da página misturam os grupos sem dizer qual é qual; o título "Group B" da tabela do topo marcava todos os jogos como do grupo B; pesquisa de 25/12, B9)
- **2001:** a tabela da página é a da RSSSF "based on known results" (os números entre colchetes são os da fonte da página, que não fecham): ela conta os dois jogos abandonados do Coast Stars (3-0 contra o Shabana, "result apparently stood"; 0-2 contra o Mathare United, "apparently awarded 0-2") e não conta o Coast Stars 3-2 Sony Sugar e o AFC Leopards 1-0 Ulinzi Stars de 13-14/10 (linhas 445 e 446); por isso o Coast Stars, o Shabana, o Mathare, o Sony, o AFC Leopards e o Ulinzi não fecham, e os gols somam 731 na tabela e 733 nos jogos. Os dois abandonados seguem sem valer (decisão do Guilherme, 26/12; pesquisa de 25/12, A4)
- **2002:** o Brooke Bond x Utalii (16/06) e o Shabana x Utalii (15/06), adiados na página ("ppd"), não foram jogados (Daily Nation de 17/06/2002): são dois dos jogos que faltam na tabela ("missing Brooke Bond vs Utalii, Shabana vs Utalii"; pesquisa de 25/12, B6)
- **2002:** grupo de cada jogo pelas tabelas dos dois grupos (as rodadas da página misturam os grupos: o título "Group B" da 1ª rodada marcava 201 jogos como do grupo B; pesquisa de 25/12, B9)
- **2003/04:** o torneio de 8 clubes ("African Competitions Qualifying Playoff", setembro de 2004) é a fase final, com os dois grupos de 3, o 3º lugar e a final; os jogos dos grupos iam para a 1ª fase da liga oficial, com o ano de 2003, e davam grupo a jogos da liga (Sony x Chemelil, Coast Stars x Ulinzi; pesquisa de 25/12, B8)
- **2004/05:** o Mumias Sugar x Kangemi United aparece três vezes no grupo A (11/10/2004 3-1 para o Mumias fora, 16/01/2005 3-1 em casa, 05/03/2005 1-0 em casa); dois são iguais com o mando trocado, sem fonte para dizer qual sobra: ficam os três, com nota (pesquisa de 25/12, B7)
- **2020/21:** o AFC Leopards e o Gor Mahia perderam 3 pontos e 2 gols marcados cada um pelo jogo entre eles a que nenhum dos dois foi ("both deducted 3 points and 2 goals scored"): por isso os dois têm 2 gols a menos na tabela que nos jogos (pesquisa de 25/12, A2)

### Identidade dos clubes

Regras em `coleta/ken-1/clubes_ken.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Quênia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome de hoje ou o mais usado pela RSSSF recente ("Gor Mahia", "AFC Leopards", "Tusker FC");
- as páginas abreviam os nomes nas rodadas ("Mathare U", "Kisima B", "Sher A", "Nzoia S", "Adm. Police"): cada grafia
  na regra do clube; os nomes curtos que mudam de clube com o tempo vão por ano ("Police": Nakuru Police até 2001, Kenya
  Police de 2002 em diante; "Eldoret": o Eldoret de 1965, o Eldoret KCC nos anos 1990; "Kisumu": o de 1964, o Kisumu
  Telkom nos anos 1990);
- o mesmo clube com outro nome é um só (decisão D-29 a), pela lista de títulos e pelas notas das páginas da RSSSF:
  AFC Leopards = Abaluhya FC ("Abaluhya FC were renamed AFC Leopards SC on November 16, 1980"); Tusker FC = Kenya
  Breweries ("Kenya Breweries changed name to Tusker FC before the season", 1999); Imara FC = Maragoli United; Re-Union =
  Luo United; Nakuru Wanderers = Abeingo; Lake Warriors = Ramogi FC (a página de 1980: "Renamed ... the following
  season"); Benham = Gema ("Gema FC became Benham FC"); Mwenge = Liverpool de Mombasa ("Liverpool were later renamed
  Mwenge"); Kisumu Telkom = Kisumu Posta ("Kisumu Telekomms [formerly Posta]"); Eldoret FC = Rivatex ("Rivatex changed
  name to Eldoret FC", 1999); Kisima Bombers = Meru Bombers (1999 e 2002/03); Mombasa Heroes = P&O Nedlloyd = Cook'N Lite;
  AC Nakuru (2002/03) = Oserian Fastac ("renamed and relocated as AC Nakuru"); Nairobi City Stars = World Hope =
  Kawangware ("World Hope FC are a new name for Kawangware FC", "World Hope were renamed Nairobi City Stars"); Karuturi
  Sports = Sher Karuturi = Sher Agencies; Ushuru FC = KRA; Mount Kenya United = Nakumatt; Kisumu All Stars = Kisumu
  Hotstars ("Kisumu Hotstars aka Kisumu All Stars"); Administration Police = Utawala ("aka Admin. Police"); Thika United =
  Medisca Thika United; Wazito FC = Muhoroni Youth de 2023/24 ("Wazito were relocated to Muhoroni and renamed Muhoroni
  Youth": outro clube que o Muhoroni Youth de 2012 a 2022); Mathare Youth = MYSA Youth;
- ficaram separados (sem fonte que os junte): Luo Union (que "merged into current club Re-Union": fusão = clube novo) e
  Re-Union; Gor Mahia e Luo Sports Club / Luo United de 1967 (fusão); Kahawa Cannons e Kahawa United (os dois em 1984);
  Nakuru All Stars (anos 1960) e Top Fry AllStars (2014, renomeado Nakuru AllStars); Mathare United e Mathare Youth;
  Kenya Police e Nakuru Police; Eldoret KCC e Eldoret FC (em 1999 e 2000 o "Eldoret FC" com o "FC" é o Rivatex: COM_FC);
  Muhoroni Youth e Wazito FC; Mafuko Bombers e Meru Bombers;
- confirmados pela Wikipédia en (pesquisa de 25/12/2026): Tusker FC = Kenya Breweries; AFC Leopards = Abaluhya; Ushuru
  = KRA; Karuturi Sports = Sher Agencies = Vegpro; Wazito FC = Muhoroni Youth de 2023/24; Mount Kenya United =
  Nakumatt; Nairobi City Stars = World Hope = Kawangware; Re-Union = Luo United (a Wikipédia junta também o Luo Union;
  decisão do Guilherme, 26/12: o Re-Union é só o Luo United, e o Luo Union fica separado, com os títulos de 1964 e
  1975). Kisumu Telkom = Kisumu Posta segue sem confirmação (a pesquisa achou pouco);
- nomes que já existiam no banco levam a cidade, ou o ano sem a cidade: "Bandari de Mombasa" (o da Tanzânia está na
  tan-1), "Caledonians de Nairobi" (arg-1), "Black Stars (1964)" e "Brazil (1965)" (jam-1).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1962 (sem campeonato), a liga rebelde de 2003/04, a 2026/27 (em andamento), as copas e as divisões de baixo.
- **Edições sem jogos** (19): 1961, 1963, 1964, 1965, 1966, 1969, 1971, 1972, 1974, 1976, 1981, 1982, 1986, 1988, 1989, 1990, 1991, 1994, 1996.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1963 a 1999: jogos incompletos ou só a tabela (a RSSSF não tem página de 1966, 1969, 1972 e 1988 a 1991); 1965, 1970/71, 1975, 1976, 1978, 1979, 1981 e 1987 com a classificação incompleta; 1968, 1992, 1993 e 1995 só com o campeão. Fonte que resolveria: o arquivo da FKF ou o East African Standard e o Nation.
- Jogos que faltam na página de 1998 a 2005/06 (as tabelas contam mais jogos); 1977 com a tabela que a RSSSF chama de patently absurd. Divergências pequenas (sem terceira fonte) em 2001, 2006/07, 2014 e 2020/21.
- Decisões do Guilherme (16/12, opção A nas duas): 1961, 1971 (abandonados) e 2021/22 (anulada; o Tusker em 1º) sem campeão; 2003/04 com a liga oficial (KFF/STC) e o torneio de 8 clubes (Ulinzi Stars campeão), sem a liga rebelde. Pela RSSSF: 1969 (Nakuru All Stars) e 2002/03 (Ulinzi, depois do título cassado do Nzoia).
- A lista de campeões da Wikipédia en copia a da RSSSF (diverge em 1969 e 2021/22). Artilheiros só em 2008 (duas fontes, COD1-009); autores dos gols em parte dos jogos; cartões, nenhum.
- Identidades confirmadas pela Wikipédia en (25/12): AFC Leopards = Abaluhya; Tusker FC = Kenya Breweries; Ushuru = KRA; Karuturi Sports = Sher Agencies = Vegpro; Wazito FC = o Muhoroni Youth de 2023/24 (o de 2012 a 2022 separado); Mount Kenya United = Nakumatt; Nairobi City Stars = World Hope = Kawangware; Eldoret FC = Rivatex. Re-Union = Luo United, e o Luo Union fica separado, com 1964 e 1975 (decisão do Guilherme, 26/12). Ainda a conferir: Kisumu Telkom = Kisumu Posta; o Eldorado de agosto de 1987 = Eldoret KCC. Nomes com a cidade ou o ano: Bandari de Mombasa, Caledonians de Nairobi, Black Stars (1964), Brazil (1965).
- Pesquisa de 25/12 aplicada (A1, A3, B1, B2, B5, B8, B9, D1; A2, A4, B3, B4, B6, B7 como nota). Seguem abertos: 2005/06, onde Sony e Tusker não fecham e não há fonte; jogos que faltam de 1998 a 2000 e em 2002; 2001 com 8 linhas que não fecham (a tabela "based on known results" conta os 2 abandonados, que seguem sem valer). Dúvidas sem 3ª fonte: Coast Stars x Rivatex de 1999 (abandonado ou 2-1), Re-Union x Coast Stars de 2002 (1-2 ou 0-2), Mumias x Kangemi três vezes em 2004/05. 2006/07: os jogos de set. a nov. de 2007 saem com o ano de 2006 (falta ajuste por linha). 1999: Red Berets e Kisumu All Stars rebaixados pela página, ainda sem a situação.

## 10. Arquivos e comandos

Código em `coleta/ken-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição da 1ª divisão do Quênia no ogol ("Kenya Premier League") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Quênia para data/coleta/ken-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Quênia, em inglês ("Kenyan Premier League") e em |
| `clubes_ken.py` | Identidade dos clubes do Quênia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Quênia (ken-1): de 1961 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão do Quênia, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Quênia e grava o pacote em data/coleta/ken-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/ken-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/ken-1/wikipedia/en_<temporada>.txt; sem ele, o |

- Fontes baixadas: `data/coleta/ken-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/ken-1/pacote/`; relatório: `docs/coleta/ken-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ken-1/baixar_ogol.py
python coleta/ken-1/baixar_rsssf.py
python coleta/ken-1/baixar_wikipedia.py
python coleta/ken-1/importar.py
python coleta/ken-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py ken-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

