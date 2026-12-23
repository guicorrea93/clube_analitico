# Campeonato Malauiano (`mwi-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/mwi-1/pacote/`, do código `coleta/mwi-1/` e do relatório `docs/coleta/mwi-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 42, de 1983 a 2025; 15 sem jogos.
- **Jogos:** 4898 (4845 com placar); **gols:** 11611; **gols com autor:** 451 (4%); **cartões:** 0.
- **Clubes:** 65; **artilheiros:** 5 edições com artilheiro (5 linhas, com empates).
- **Classificação final:** 42 edições; **tabelas publicadas guardadas para conferência:** 389 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional do Malawi (National Playoff de 1983 a 1985, Super League desde 1986) de 1983 a 2025, como a contagem "since 1983" da lista de campeões da RSSSF: 42 campeões. A era colonial (1948 a 1963/64), os regionais de Blantyre, a National Football League de 1967/68 e 1968/69 e a liga da Rodésia e Niassalândia de 1961 ficam de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Malawi (mwi-1): de 1983 a 2025, como a contagem "since 1983" da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o National Playoff (1983 a 1985, entre os 2 primeiros das ligas de Blantyre e de
Lilongwe; em 1985 também o Norte) e a Super League (desde 1986), como a lista da RSSSF (tablesm/malawchamp.html, "Number
of Titles (since 1983) (42)"): 42 edições, todas com campeão.
Decisões do Guilherme (23/12, opção A em todas):
- a série começa em 1983, com o National Playoff (as Wikipédias começam em 1986);
- a National Football League de 1967/68 e 1968/69 (Yamaha Wanderers), a era colonial (NFA/Royle League de 1948 a
  1963/64, Shire Highlands), os regionais de Blantyre (1964/65 a 1966/67 e 1970 a 1982) e a liga da Rodésia e
  Niassalândia de 1961 ficam de fora;
- 1987: o CIVO United campeão, como a lista e as três Wikipédias, sem a tabela da página (a do jornal Notícias de
  9/10/1987, só com os pontos, põe o Wanderers em 1º e a própria RSSSF a põe em dúvida);
- as edições só com o campeão (1983, 1984, 1987 a 1991, 1993 a 1995, 1995/96, 1996/97) entram; a tabela entra quando
  existe, marcada como parcial (1985, 1992, 1997/98, 2004); os jogos parciais (1986, 1998/99 a 2006) entram como estão;
- os rótulos são os das páginas da RSSSF, mesmo mistos (a "2005/06" é a temporada de 2005; a "2013/14" vem antes da
  2014, e a 2015 é a página malaw2015a);
- Berec Power Pack (campeão de 1983) e MDC United são o mesmo clube ("Berec Power Pack were renamed MDC United", 1986).
Ficam de fora a 2026 (em andamento), as copas, as ligas regionais (a 2ª divisão) e os play-offs de acesso.

Temporadas: ano civil de 1983 a 1995; duas metades de 1995/96 a 2002/03; 2004, 2005/06 (fevereiro a dezembro de 2005),
2006, 2007, 2008; duas metades de 2009/10 a 2013/14; ano civil de 2014 a 2019; 2020/21 (novembro de 2020 a outubro de
2021); ano civil de 2022 a 2025.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (malaw83 ... malaw87, malaw92, malaw96 ... malaw99,
malaw00 ... malaw09, malaw2011 ... malaw2025, malaw2015a). trechos: [(página, linha inicial, linha final)]; linha inicial
0: logo depois do título da Super League; linha final None: a copa ou outra competição (FIM_PADRAO, ler_rsssf.FIM_SEMPRE).
O ogol ("Liga do Maláui") tem os jogos de 2017 a 2025 (sem 2022): 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 42, de 1983 a 2025, como a contagem da lista de campeões da RSSSF (`malawchamp.html`, "Number of Titles (since 1983) (42)"): o National Playoff de 1983 a 1985 e a Super League de 1986 a 2025, todas com campeão. Temporadas como as páginas da RSSSF: ano civil de 1983 a 1995; duas metades de 1995/96 a 2002/03; 2004, 2005/06 (a temporada de 2005), 2006, 2007, 2008; duas metades de 2009/10 a 2013/14; ano civil de 2014 a 2019; 2020/21; ano civil de 2022 a 2025. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1983 a 1997/98 só o campeão, os participantes ou uma tabela incompleta; de 1998/99 a 2006 a tabela final e parte dos jogos; a temporada inteira de 2007 em diante); ogol (Liga do Maláui: os jogos de 2017 a 2025, sem 2022, para conferir data e placar); Wikipédia em inglês (a lista de campeões e vices, 2ª fonte do campeão; a de artilheiros; as tabelas dos artigos de temporada, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome (quase sempre por patrocínio) são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/mwi-1/clubes_mwi.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 3 pontos por vitória). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 18.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (24): 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2001/02, 2002/03, 2004, 2005/06, 2006.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 7 | 1 | 100% | 0% | 100% | 0% | 0% | 0% | 100% | 0.0 |
| 1990s | 11 | 164 | 45% | 0% | 19% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 9 | 1305 | 99% | 0% | 26% | 0% | 0% | 0% | 14% | 0.0 |
| 2010s | 10 | 2227 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 1201 | 100% | 0% | 68% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1983 a 1984: 1 clubes
- 1985: 2 clubes
- 1986: 8 clubes
- 1987 a 1991: 1 clubes
- 1992: 12 clubes
- 1993 a 1996/97: 1 clubes
- 1997/98: 16 clubes
- 1998/99: 14 clubes
- 1999/00: 13 clubes
- 2000/01: 15 clubes
- 2001/02: 13 clubes
- 2002/03: 16 clubes
- 2004: 8 clubes
- 2005/06: 14 clubes
- 2006 a 2015: 15 clubes
- 2016 a 2025: 16 clubes

**Pontos por vitória:**

- 1983 a 2025: 3

**Nome oficial:**

- 1983 a 1985: National Playoff
- 1986 a 2025: Super League of Malawi

**Formato** (fases na ordem, do edicoes.csv):

- 1983 a 1984: sem jogos (só o campeão)
- 1985: sem jogos (só a classificação incompleta)
- 1986: jogos incompletos (a página só traz um jogo da 1ª rodada)
- 1987 a 1991: sem jogos (só o campeão)
- 1992: sem jogos (só a classificação incompleta)
- 1993 a 1996/97: sem jogos (só o campeão)
- 1997/98: sem jogos (só a classificação incompleta)
- 1998/99: jogos incompletos (só parte do 2º turno, pela matriz da página)
- 1999/00 a 2006: jogos incompletos (só os resultados que a página traz)
- 2007 a 2014: pontos corridos
- 2015: pontos corridos + grupo do rebaixamento
- 2016 a 2025: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2015: Primeira fase (liga); Grupo do rebaixamento (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 30 edições
- lista de campeões da RSSSF: 12 edições

**Observações das edições:**

- 1983: a página só traz os participantes (Berec Power Pack e Limbe Leaf Wanderers, de Blantyre; Civil Service United e CDCC, de Lilongwe) e o campeão (Berec Power Pack, "won all four matches")
- 1984: a página só traz os participantes (Bata Bullets e Limbe Leaf Wanderers, de Blantyre; Civil Service United e Silver Strikers, de Lilongwe; "double round robin") e o campeão (Limbe Leaf Wanderers)
- 1985: a página só traz os seis participantes (dois de Blantyre, dois de Lilongwe e dois do Norte) e os dois primeiros (Silver Strikers e Limbe Leaf Wanderers)
- 1986: a classificação é a "Reported Final Table" da página (8 clubes, 21 jogos cada); o Red Lions não apareceu nos últimos dez jogos ("all awarded 0-2 against them")
- 1987: só o campeão (CIVO United, pela lista da RSSSF e pelas Wikipédias): a tabela da página (do jornal Notícias de 9/10/1987, só com os pontos) põe o Wanderers em 1º (26 pontos, contra 23 do CIVO) e diz "other sources claim Civo won the championship?!"; fica de fora (decisão do Guilherme, 23/12)
- 1988: a RSSSF não tem página da temporada: só o campeão da lista
- 1989: a RSSSF não tem página da temporada: só o campeão da lista
- 1990: a RSSSF não tem página da temporada: só o campeão da lista
- 1991: a RSSSF não tem página da temporada: só o campeão da lista
- 1992: a classificação é a tabela da página, de 11 jogos (o 1º turno), só com os pontos: "it is not known whether a second round of 11 matches was played. Bata Bullets won the championship"
- 1993: a RSSSF não tem página da temporada: só o campeão da lista
- 1994: a RSSSF não tem página da temporada: só o campeão da lista
- 1995: a RSSSF não tem página da temporada: só o campeão da lista
- 1995/96: a página só traz os 12 participantes (o Spearhead rebaixado) e o campeão (Silver Strikers)
- 1996/97: a página só traz os 12 participantes e o campeão ("Limbe Leaf Wanderers"; a lista: Telecom Wanderers, o mesmo clube)
- 1997/98: a tabela da página está incompleta (25 a 30 jogos por clube) e põe o Bata Bullets em 1º (66 pontos em 29 jogos, contra 65 do Telecom Wanderers em 26); a página diz "Champions: Wanderers", como a lista e a Wikipédia: o Wanderers fica em 1º
- 1998/99: a página só traz a tabela final e parte dos jogos do 2º turno (uma matriz com células em branco)
- 1999/00: a liga tinha 13 clubes (24 jogos cada); a página só traz os jogos conhecidos ("Known scores") e a tabela final; o play-off do rebaixamento (ADMARC Tigers e ACT Stars) fica de fora
- 2000/01: o play-off do rebaixamento (o CIVO United, 13º, "saved themselves in the playoffs") fica de fora
- 2001/02: o play-off dos três últimos com os regionais não decidiu nada: a liga passou a 16 clubes e ninguém caiu ("no teams were relegated")
- 2004: a página não tem a tabela final completa, só o "Top of Final Table" (a ordem de 8 dos 14 clubes, sem os números); caíram o MZADD Rangers (saiu da liga no meio da temporada) e o Illovo; o Super ESCOM e o DWASCO ficaram com a saída do MDC United e a renúncia do Eagles Beaks
- 2005/06: é a temporada de fevereiro a dezembro de 2005 (o rótulo da página é "2005/06"); a "final" CIVO United x Big Bullets de 18/12 não foi jogada e foi dada como derrota para os dois

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Nyasa Big Bullets: 17
- Silver Strikers: 10
- Mighty Wanderers: 8
- MDC United: 2
- ESCOM United: 2
- CIVO United: 1
- Mighty Tigers: 1
- Kamuzu Barracks: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1983 | MDC United | — |
| 1984 | Mighty Wanderers | — |
| 1985 | Silver Strikers | Mighty Wanderers |
| 1986 | Nyasa Big Bullets | Mighty Tigers |
| 1987 | CIVO United | — |
| 1988 | MDC United | — |
| 1989 | Mighty Tigers | — |
| 1990 | Mighty Wanderers | — |
| 1991 | Nyasa Big Bullets | — |
| 1992 | Nyasa Big Bullets | Mighty Tigers |
| 1993 | Silver Strikers | — |
| 1994 | Silver Strikers | — |
| 1995 | Mighty Wanderers | — |
| 1995/96 | Silver Strikers | — |
| 1996/97 | Mighty Wanderers | — |
| 1997/98 | Mighty Wanderers | Nyasa Big Bullets |
| 1998/99 | Nyasa Big Bullets | Mighty Wanderers |
| 1999/00 | Nyasa Big Bullets | MDC United |
| 2000/01 | Nyasa Big Bullets | Mighty Wanderers |
| 2001/02 | Nyasa Big Bullets | Silver Strikers |
| 2002/03 | Nyasa Big Bullets | Mighty Wanderers |
| 2004 | Nyasa Big Bullets | Mighty Wanderers |
| 2005/06 | Nyasa Big Bullets | Mighty Wanderers |
| 2006 | Mighty Wanderers | Silver Strikers |
| 2007 | ESCOM United | Mighty Wanderers |
| 2008 | Silver Strikers | Nyasa Big Bullets |
| 2009/10 | Silver Strikers | ESCOM United |
| 2010/11 | ESCOM United | Silver Strikers |
| 2011/12 | Silver Strikers | ESCOM United |
| 2012/13 | Silver Strikers | Nyasa Big Bullets |
| 2013/14 | Silver Strikers | Moyale Barracks |
| 2014 | Nyasa Big Bullets | Moyale Barracks |
| 2015 | Nyasa Big Bullets | MAFCO |
| 2016 | Kamuzu Barracks | Nyasa Big Bullets |
| 2017 | Mighty Wanderers | Nyasa Big Bullets |
| 2018 | Nyasa Big Bullets | Mighty Wanderers |
| 2019 | Nyasa Big Bullets | Mighty Wanderers |
| 2020/21 | Nyasa Big Bullets | Silver Strikers |
| 2022 | Nyasa Big Bullets | Blue Eagles de Lilongwe |
| 2023 | Nyasa Big Bullets | Silver Strikers |
| 2024 | Silver Strikers | Mighty Wanderers |
| 2025 | Mighty Wanderers | Nyasa Big Bullets |

**Rebaixados marcados na classificação:** 64 em 23 edições (só onde a tabela publicada marca a queda); quem mais caiu: MAFCO (3), Dwangwa United (3), Eagle Strikers (2), Blue Eagles de Lilongwe (2), University FC de Blantyre (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1997/98: ESCOM United +1
- 2014: Silver Strikers -9
- 2014: Mighty Wanderers -6
- 2018: Nchalo United -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mwi-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **malaw04 · 371:** «18 points behind» → «[18 points behind]»: "18 points behind" é a distância para o campeão, não os pontos do clube

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2005/06 · malaw05:370:** [decidido fora de campo] não jogado e dado como derrota para os dois ("SULOM eventually declared the match forfeited for both"; a tabela tem 2 derrotas a mais que vitórias)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 10)

- **1983:** O campeão da lista é o "Berec Power Pack (Blantyre)", o mesmo clube do MDC United ("Berec Power Pack were renamed MDC United", página de 1986; a Wikipédia en: "Berec Power Pack who, through a new sponsorship agreement, changed to MDC United"). A contagem da lista da RSSSF separa os dois (decisão do Guilherme, 23/12: um clube só).
- **2004:** O MTL Wanderers fica em 2º sem pontos: "18 points behind" é a distância para o campeão (ver CONSERTA_TEXTO).
- **2008:** Silver Strikers x CIVO United e ESCOM United x Eagle Strikers, marcados para 25/05 e não jogados ("n/p"), foram jogados depois (0-0 e 4-0, que a página também traz): as linhas de 25/05 ficam como não jogadas.
- **2013/14:** Mighty Wanderers x Silver Strikers de 28/12 (abandonado com 0-1 aos 61', tumulto com uma morte) foi repetido em 18/02 (1-2), que vale; as duas datas da repetição que não se cumpriram (05/01 e 26/01, "n/p") ficam como não jogadas. As punições viraram pontos tirados na temporada seguinte (ver 2014).
- **2014:** A tabela da página já tira 9 pontos do Silver Strikers e 6 do Mighty Wanderers ("because of scandal surrounding their final league match last season"): fica como ajuste de pontos.
- **2015:** O play-off do rebaixamento (os três últimos pela vaga a mais da liga de 16, em março de 2016) entra como grupo do rebaixamento: FISD Wizards 2-1 Airborne Rangers; os outros dois jogos não foram jogados (o Dedza Young Soccer se recusou a jogar). O FISD Wizards ficou; o Airborne Rangers e o Dedza Young Soccer caíram (SITUACAO_FIXA).
- **2023:** O ogol dá "Mighty Wanderers 1-0 Karonga United" em 04/11, onde a RSSSF tem o Mighty Tigers (o ogol já tem os dois jogos do Wanderers com o Karonga, em 04/06 e 20/09): erro de nome do ogol, fica a RSSSF. Os 4 placares diferentes no ogol ficam com a RSSSF (a tabela da página fecha com os jogos dela).
- **2024:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Silver Strikers x Civil Service United, 0-0, em 27/10); fica o mando da RSSSF.
- **2024:** Bangwe All Stars 1-0 Moyale Barracks (03/11): o ogol dá Moyale Barracks 1-0 Bangwe All Stars (o mando e o vencedor trocados); fica a RSSSF (a tabela da página fecha com os jogos dela).
- **2024:** O ogol dá 0-0 em 12 jogos em que a RSSSF tem outro placar (e outros 2 placares diferentes) e outra data em 8 jogos adiados (a RSSSF os põe na rodada, com a data em que foram jogados): fica a RSSSF, cuja tabela fecha com os jogos dela. O ogol não tem ficha do FOMO e do Creck Sporting (código "999999"), mas dá os nomes: os jogos casam pelo nome.

### Identidade dos clubes

Regras em `coleta/mwi-1/clubes_mwi.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Malawi: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Nyasa Big Bullets", "Mighty Wanderers", "Mighty
  Tigers"). Os nomes mudam muito por patrocínio; os que mudaram de nome são um só, pela lista de títulos da RSSSF
  (malawchamp.html: "Bullets [includes Bata/Total Big/Bakili/Nyasa Big Bullets]", "Mighty Wanderers [includes Limbe
  Leaf/Telecom/MTL/Be Forward Wanderers]") e pelas notas das páginas ("renamed", "become", "formerly", "aka"):
  Nyasa Big Bullets = Bata Bullets = Total Big Bullets = Bakili Bullets = Big Bullets = Bullets FC; Mighty Wanderers =
  Limbe Leaf Wanderers = Telecom Wanderers = MTL Wanderers ("Telecom Wanderers become MTL Wanderers", 2000/01; "MTL
  Wanderers were renamed Mighty Wanderers", 2011/12) = Be Forward Wanderers = Mighty Mukuru Wanderers (2022); MDC United
  = Berec Power Pack ("Berec Power Pack were renamed MDC United", 1986; decisão do Guilherme, 23/12: um clube só);
  Michiru Castles = ACT Stars ("ACT Stars were renamed Michiru Castles for 2001/02"); Dwangwa United = DWASCO ("DWASCO
  were renamed Dwangwa United FC", 2005); Nchalo United = Illovo ("Nchalo United [formerly Illovo]", 2005); Eagle
  Strikers = Nkhata Bay Police (2007); Blackpool = Isaac Bullets (2008); Blantyre United = ESCOM Reserves (2010);
  Civil Service United = EPAC United = Pakeeza ("Pakeeza changed name to EPAC United", 2009; "EPAC United were renamed
  Civil Service United in an apparent attempt to reestablish relegated CIVO United", 2017); Mzuzu United = Super Eagles
  (2013/14); FISD Wizards = Surestream Academy (2015) = Wizards; Mzuzu University = Mzuni ("[aka Mzuni]", 2002/03) =
  Mzuzu Warriors (2020/21); Mlatho Mponela = Mponela United ("last played top level 2013/14 as Mponela United");
  Mzuzu City Hammers = Ekwendeni Hammers (2024); Creck Sporting = Kawinga FC (2024).
- Sem nota da RSSSF, pela 2ª fonte: Mighty Tigers = ADMARC Tigers = Tigers FC = Azam Tigers (a Wikipédia en liga o
  campeão de 1989, "ADMARC Tigers", ao artigo "Tigers FC (Blantyre)", e o artigo de 1986 liga o ADMARC Tigers ao "Mighty
  Tigers FC"); ESCOM United = Super ESCOM = Escom (a lista da RSSSF conta dois títulos do "ESCOM United"; "(Super) ESCOM
  = Electricity Supply Corporation of Malawi Limited"); Michiru Castles = Hardware Stars (o artigo da Wikipédia en de
  1986 liga o Hardware Stars ao "Michiru Castles FC"; a RSSSF de 2007: "Michiru Castles had previously played at the
  top level from 1992 to 2003 without interruption", o Hardware Stars até 1996/97 e o ACT Stars de 1997/98 em diante).
- Nomes com a cidade (nome genérico ou que já existe em outro país): Blackpool de Lunzu (eng-1, skn-1, zim-1), Red
  Lions de Zomba (lbr-1: "Red Lions FC"), Blue Eagles de Lilongwe, University FC de Blantyre (cmr-1), Civil Service
  United de Lilongwe.
- Separados: o CIVO United (1986 a 2016, caiu em 2016) e o Civil Service United (o EPAC United renomeado em 2017); o
  Blantyre United (o ESCOM Reserves) e o ESCOM United; o Max Bullets (2016) e o Nyasa Big Bullets; o Ekwendeni Medicals
  (2008) e o Mzuzu City Hammers (ex-Ekwendeni Hammers); o Mzuzu Central Hospital (2006) e o Mzuzu United; o University
  FC (Blantyre) e o Mzuzu University.
- Nomes do ogol: "Civil Sporting Club" (o Civil Service United), "Ekwendi Hammers", "Masters Security", "Big Bullets",
  "Tigers FC" (2017 a 2024: o Azam Tigers e o Mighty Tigers), "TN Stars FC", "DWASCO" (2018 e 2019: o Dwangwa United),
  "Creck".
- Nomes curtos e abreviações das páginas de 1999/00 a 2006 ("Bata B.", "Telecom W.", "Tel. Wanderers", "ADMARC T.",
  "Silver Str", "Strikers", "Gola U.", "Sammy's U.", "Moyale B."); "Bullets" é sempre o Nyasa Big Bullets e
  "Wanderers" o Mighty Wanderers; "Strikers" sozinho (1999/00) é o Silver Strikers.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial (1948 a 1963/64), os regionais de Blantyre (1964/65 a 1966/67 e 1970 a 1982), a National Football League de 1967/68 e 1968/69, a liga de 1961, a 2026 (em andamento), os play-offs do rebaixamento contra os clubes das ligas regionais (1999/00, 2000/01, 2001/02), as copas e as ligas regionais (a 2ª divisão).
- **Edições sem jogos** (15): 1983, 1984, 1985, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1995/96, 1996/97, 1997/98.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1983 a 1997/98 pela página de cada temporada da RSSSF. Só o campeão em 1983, 1984, 1987, 1995/96 e 1996/97 (as páginas trazem os participantes) e de 1988 a 1991 e de 1993 a 1995 (sem página). Só os dois primeiros em 1985; a tabela do 1º turno, só com os pontos, em 1992; a tabela incompleta (25 a 30 jogos por clube) em 1997/98; a tabela final e um jogo só em 1986. De 1998/99 a 2006, a tabela final e parte dos jogos (2004 só com o "Top of Final Table"). Fonte que resolveria: o arquivo da FAM ou da SULOM, ou o The Nation e o Daily Times.
- Decisões do Guilherme (23/12, opção A em todas): a série começa em 1983, com o National Playoff. Ficam fora a era colonial (NFA/Royle League de 1948 a 1963/64, Shire Highlands), os regionais de Blantyre (1964/65 a 1966/67 e 1970 a 1982), a National Football League de 1967/68 e 1968/69, a liga de 1961 e a 2026. 1987 entra com o CIVO United, sem a tabela do Notícias que põe o Wanderers em 1º. As tabelas incompletas entram como parciais. Os rótulos são os das páginas da RSSSF, e o Berec Power Pack e o MDC United são um clube só. Fora também os play-offs do rebaixamento contra os clubes das ligas regionais (1999/00, 2000/01 e 2001/02).
- Tabelas conferidas com a soma dos jogos em 19 anos (2007 a 2025), todas fechando. Em 2015 entra o play-off do rebaixamento de março de 2016 (os três últimos pela vaga a mais); em 2014, a tabela já tira 9 pontos do Silver Strikers e 6 do Mighty Wanderers. O ogol (2017 a 2025, sem 2022) casa 1.677 jogos. Em 2024 o ogol dá 0-0 em 12 jogos em que a RSSSF tem outro placar, dá outra data a 8 jogos adiados, troca o mando de 1 jogo e o mando e o vencedor de outro. Em 2023 o ogol troca o Mighty Tigers pelo Mighty Wanderers num jogo.
- Artilheiros com duas fontes em 5 anos (2001/02, 2002/03, 2004, 2007 e 2008; COD1-009). 2005/06 e 2006 divergem, e de 2009/10 em diante a RSSSF não dá artilheiro. Autores dos gols em 451 de 11.611 gols (sobretudo 2005/06 e 2007); cartões, nenhum.
- Identidade a conferir. Nyasa Big Bullets = Bata, Total Big, Bakili e Big Bullets. Mighty Wanderers = Limbe Leaf, Telecom, MTL, Be Forward e Mighty Mukuru Wanderers. MDC United = Berec Power Pack. Sem nota da RSSSF, pela Wikipédia: Mighty Tigers = ADMARC Tigers = Tigers FC = Azam Tigers; ESCOM United = Super ESCOM; Michiru Castles = ACT Stars = Hardware Stars. Civil Service United de Lilongwe = EPAC United = Pakeeza, separado do CIVO United (1986 a 2016). Também: Dwangwa United = DWASCO; Nchalo United = Illovo; Mzuzu University = Mzuni = Mzuzu Warriors; Mzuzu City Hammers = Ekwendeni Hammers; Mzuzu United = Super Eagles; FISD Wizards = Surestream Academy; Mlatho Mponela = Mponela United; Creck Sporting = Kawinga FC. O Eagle Strikers de 1997/98 está junto com o de 2007 (ex-Nkhata Bay Police). Nomes com a cidade: Red Lions de Zomba (lbr-1: "Red Lions FC"), Blue Eagles de Lilongwe, Blackpool de Lunzu, University FC de Blantyre, Civil Service United de Lilongwe.

## 10. Arquivos e comandos

Código em `coleta/mwi-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga do Malawi no ogol ("Liga do Maláui") para data/coleta/mwi-1/ogol/<id>.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Malawi para data/coleta/mwi-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Malawi, em inglês ("Super League of Malawi"), em |
| `clubes_mwi.py` | Identidade dos clubes do Malawi: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato do Malawi: nomes reconhecidos e soma dos jogos x tabelas publicadas pela |
| `edicoes.py` | Edições do campeonato nacional do Malawi (mwi-1): de 1983 a 2025, como a contagem "since 1983" da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato do Malawi, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Malawi e grava o pacote em data/coleta/mwi-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato do Malawi: trechos das páginas da RSSSF (data/coleta/mwi-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol no campeonato do Malawi (copiado de coleta/moz-1/outras_fontes.py; sem a ESPN). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/mwi-1/wikipedia/en_<temporada>.txt: 1986 |

- Fontes baixadas: `data/coleta/mwi-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-mwi-1/`.
- Pacote: `data/coleta/mwi-1/pacote/`; relatório: `docs/coleta/mwi-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/mwi-1/baixar_ogol.py
python coleta/mwi-1/baixar_rsssf.py
python coleta/mwi-1/baixar_wikipedia.py
python coleta/mwi-1/importar.py
python coleta/mwi-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py mwi-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

