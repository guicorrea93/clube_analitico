# Campeonato Burundiano (`bdi-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/bdi-1/pacote/`, do código `coleta/bdi-1/` e do relatório `docs/coleta/bdi-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 62, de 1963 a 2025/26; 35 sem jogos.
- **Jogos:** 3762 (3733 com placar); **gols:** 9023; **gols com autor:** 2 (0%); **cartões:** 0.
- **Clubes:** 65; **artilheiros:** 1 edições com artilheiro (1 linhas, com empates).
- **Classificação final:** 62 edições; **tabelas publicadas guardadas para conferência:** 262 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional do Burundi (Championnat National, Ligue A, Primus Ligue) de 1963 a 2025/26, como a lista de campeões da RSSSF: 62 edições, 61 campeões. 1973 e 1993 (sem campeonato) ficam de fora; 2003 (interrompido em agosto) entra sem campeão. De 1963 a 1996 só o campeão; de 2005 a 2007 só a fase nacional; em 2001 e 2004 a liga de Bujumbura.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Burundi (bdi-1): de 1963 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (1/7/1962), como a lista da RSSSF
(tablesb/buruchamp.html, "Number of Titles (61)"): 62 edições, 61 com campeão. Decisões do Guilherme (23/12, opção A):
- 1973 e 1993 ("no championship" na RSSSF) ficam de fora; 2003 (liga interrompida no fim de agosto por conflito entre a
  federação e os clubes, "abandoned") entra sem campeão, com os 7 jogos que a página traz;
- de 2005 a 2007 entra só a fase nacional (2005: a final; 2006: semifinais e final; 2007: grupos, semifinais e final),
  como no precedente de Cabo Verde; a liga de Bujumbura e a do Interior ficam na observação;
- em 2001 e 2004 a edição é a liga de Bujumbura (o vencedor dela é o campeão que a RSSSF conta); o "Championnat
  National pour équipes de l'Intérieur" de 2001 (Muyinga) fica de fora, como competição paralela;
- os rótulos seguem os títulos das páginas da RSSSF: ano civil de 1963 a 2010 e duas metades de 2010/11 a 2025/26 (o
  2010, de 24/12/2009 a junho de 2010, e o 2010/11 são edições distintas, como na RSSSF); a 2026/27 (em andamento) fica
  de fora;
- Maniema e Maniema Fantastique são um clube só (7 títulos), como a RSSSF; TP Bata (1971) é o Vital'ô e LLB Académic é
  o LLB S4A;
- o vice vem da RSSSF onde houver (tabelas de 2010 em diante, a nota [*2] da lista e os topos de tabela de antes), com
  uma fonte só antes de 2017/18 (nenhuma Wikipédia traz vice).
Ficam de fora a copa, a supercopa, a Ligue B e as divisões de baixo, os torneios de reconciliação e as copas de 2004.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (buru97 ... buru09, buru2010 ... buru2026; de 1963 a
1996 não há página: só o campeão). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do
título "Ligue A" (2010 em diante); linha final None: a Ligue B, a copa ou outra competição (FIM_SEMPRE). O ogol ("Liga do
Burundi") tem os jogos de 2017/18 em diante e 5 jogos de 1999: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 62, de 1963 a 2025/26, como a lista de campeões da RSSSF (`buruchamp.html`, "Number of Titles (61)"): 61 com campeão e 2003 sem (interrompido em agosto, "abandoned"). Temporadas: ano civil de 1963 a 2010 (sem 1973 e 1993) e duas metades de 2010/11 a 2025/26, como os títulos das páginas da RSSSF. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, com o vice só na nota [*2] do Vital'ô; as páginas de temporada: de 1997 a 2009 parte dos jogos e topos de tabela; a temporada inteira de 2010 em diante; de 1963 a 1996 não há página, só o campeão); ogol (Liga do Burundi: os jogos de 2017/18 a 2025/26 e 5 de 1999, para conferir data e placar); Wikipédia (a lista de campeões em inglês, e em francês em 2024/25 e 2025/26: 2ª fonte do campeão; as tabelas dos artigos de temporada em inglês ou francês: 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente, com a cidade nos nomes genéricos; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/bdi-1/clubes_bdi.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 3 pontos por vitória, como fecham as tabelas de 2001 em diante; 2 até 1994, sem tabela que confirme). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 16.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2014/15.
- **Edições sem tabela para conferir** (45): 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 9 | 14 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 152 | 89% | 0% | 92% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 11 | 2155 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1441 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1963 a 1969: 1 clubes
- 1970: 2 clubes
- 1971: 1 clubes
- 1972 a 1974: 2 clubes
- 1975 a 1977: 1 clubes
- 1978: 2 clubes
- 1979 a 1981: 1 clubes
- 1982: 2 clubes
- 1983 a 1988: 1 clubes
- 1989: 2 clubes
- 1990: 1 clubes
- 1991: 2 clubes
- 1992 a 1996: 1 clubes
- 1997: 12 clubes
- 1998: 3 clubes
- 1999: 4 clubes
- 2000: 10 clubes
- 2001: 9 clubes
- 2002: 1 clubes
- 2003: 12 clubes
- 2004: 4 clubes
- 2005: 8 clubes
- 2006: 4 clubes
- 2007: 8 clubes
- 2008: 16 clubes
- 2009: 14 clubes
- 2010 a 2012/13: 12 clubes
- 2013/14: 14 clubes
- 2014/15 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1963 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1963 a 2007: Championnat National
- 2008 a 2025/26: Ligue A

**Formato** (fases na ordem, do edicoes.csv):

- 1963 a 1969: sem jogos (só o campeão)
- 1970: sem jogos (só o campeão e o vice)
- 1971: sem jogos (só o campeão)
- 1972 a 1974: sem jogos (só o campeão e o vice)
- 1975 a 1977: sem jogos (só o campeão)
- 1978: sem jogos (só o campeão e o vice)
- 1979 a 1981: sem jogos (só o campeão)
- 1982: sem jogos (só o campeão e o vice)
- 1983 a 1988: sem jogos (só o campeão)
- 1989: sem jogos (só o campeão e o vice)
- 1990: sem jogos (só o campeão)
- 1991: sem jogos (só o campeão e o vice)
- 1992 a 1996: sem jogos (só o campeão)
- 1997 a 1999: jogos incompletos (só os resultados que a página traz)
- 2000 a 2001: sem jogos (só a classificação incompleta)
- 2002: sem jogos (só o campeão)
- 2003: temporada não terminada (jogos incompletos: só as rodadas 1 e 11, que a página traz)
- 2004 a 2009: jogos incompletos (só os resultados que a página traz)
- 2010 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1999: Semifinal (mata_mata, ida_volta); Jogos de classificação (liga); Final (mata_mata, jogo_unico)
- 2006: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 33 edições
- RSSSF: 23 edições
- calculada com os jogos que a página traz: 6 edições

**Observações das edições:**

- 1963: a RSSSF não tem página da temporada: só o campeão da lista
- 1964: a RSSSF não tem página da temporada: só o campeão da lista
- 1965: a RSSSF não tem página da temporada: só o campeão da lista
- 1966: a RSSSF não tem página da temporada: só o campeão da lista
- 1967: a RSSSF não tem página da temporada: só o campeão da lista
- 1968: a RSSSF não tem página da temporada: só o campeão da lista
- 1969: a RSSSF não tem página da temporada: só o campeão da lista
- 1970: a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")
- 1971: a RSSSF não tem página da temporada: só o campeão da lista
- 1972: a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")
- 1974: a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")
- 1975: a RSSSF não tem página da temporada: só o campeão da lista
- 1976: a RSSSF não tem página da temporada: só o campeão da lista
- 1977: a RSSSF não tem página da temporada: só o campeão da lista; o Vital'ô foi desclassificado ("Vital'ô were disqualified due to 'affaire Tchambala'")
- 1978: a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")
- 1979: a RSSSF não tem página da temporada: só o campeão da lista
- 1980: a RSSSF não tem página da temporada: só o campeão da lista
- 1981: a RSSSF não tem página da temporada: só o campeão da lista
- 1982: a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")
- 1983: a RSSSF não tem página da temporada: só o campeão da lista
- 1984: a RSSSF não tem página da temporada: só o campeão da lista
- 1985: a RSSSF não tem página da temporada: só o campeão da lista
- 1986: a RSSSF não tem página da temporada: só o campeão da lista
- 1987: a RSSSF não tem página da temporada: só o campeão da lista
- 1988: a RSSSF não tem página da temporada: só o campeão da lista
- 1989: a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")
- 1990: a RSSSF não tem página da temporada: só o campeão da lista
- 1991: a RSSSF não tem página da temporada: só o campeão da lista e o vice da nota [*2] ("Vital'ô finished second")
- 1992: a RSSSF não tem página da temporada: só o campeão da lista
- 1994: a RSSSF não tem página da temporada: só o campeão da lista
- 1995: a RSSSF não tem página da temporada: só o campeão da lista
- 1996: a RSSSF não tem página da temporada: só o campeão da lista
- 1997: a página só traz seis resultados de junho e o campeão (Maniema)
- 1998: a página só traz dois jogos de novembro ("possibly playoff section") e a ordem dos três primeiros (Vital'ô, Inter Star e Elite)
- 1999: a página só traz a fase final (semifinais em ida e volta e a final); o jogo do 3º lugar (Maniema x Inter Star) não foi jogado: o Inter Star não apareceu, em protesto contra a semifinal
- 2000: a página só traz os três primeiros (Vital'ô, Atlético Olympique e Arabica) e os outros participantes: Chanic, Inter Star, Elite, Etoile Filante, Maniema/Fantastique Express, Muzinga e Prince Louis
- 2001: a liga de Bujumbura (9 clubes, "apparently restricted to (environs of) Bujumbura"), da qual a página só traz os quatro primeiros, com os pontos; o "Championnat National pour équipes de l'Intérieur" (Muyinga FC campeão, 1-0 sobre o Delta Star na final) fica de fora, como competição paralela
- 2002: a página só traz o campeão ("Apparently Muzinga won the league title"): o campeonato foi adiado por um conflito entre a federação e 8 clubes, e "some sort of competition may have been carried out at the end of the year"
- 2003: liga interrompida no fim de agosto por um conflito entre a federação e os presidentes dos clubes ("league interrupted towards the end of August"), sem campeão ("abandoned"); liga de 12 clubes de Bujumbura; o campeonato do Interior (16 clubes) não está na página; a 2ª divisão repete o FC Touba 2-0 Lorenzia da 1ª rodada
- 2004: a liga de Bujumbura ("presumably identical to national championship"): a página só traz cinco jogos de abril e os quatro primeiros da classificação final (11/7); os "Reconciliation Matches" de março ficam de fora
- 2005: fase nacional entre os quatro primeiros da liga de Bujumbura e quatro clubes do Interior, da qual a página só traz a final; a liga de Bujumbura (Ligue A, 8 clubes, com alguns jogos e o líder em maio, Prince Louis) fica de fora
- 2006: fase nacional entre o campeão e o vice de Bujumbura (Vital'ô e Prince Louis) e das províncias (Freedom e Zèbres): a página traz as semifinais de ida e a final, e só o confronto das de volta; a liga de Bujumbura (Ligue A, com o Vital'ô em 1º, 26 pontos, em 29/10) fica de fora
- 2007: fase nacional entre os quatro primeiros do grupo de Bujumbura e do Interior (2 grupos de 4, semifinais e final); os grupos de Bujumbura (Vital'ô 1º, 34 pontos em 14 jogos) e do Interior (Wazee 1º, 25 pontos em 12 jogos) ficam de fora; as tabelas dos grupos da fase nacional não trazem os gols
- 2008: liga de 16 clubes e 30 rodadas: a página traz parte dos jogos, a tabela depois da 28ª rodada (só os pontos, do 4º em diante; Santos rebaixado) e os quatro primeiros da final (Inter Star 76 pontos, Vital'ô 75, Flamingo e Atlético Olympique)
- 2009: liga de 14 clubes e 26 rodadas: a página traz parte dos jogos até a 24ª rodada e o campeão (Vital'ô); a classificação é a tabela depois da 22ª rodada ("Reported Table (rd 22)"), a última da página
- 2013/14: um jogo não foi disputado ("remaining match not played"): Les Guêpiers du Lac (o Bujumbura City) x Inter Star, que fica no pacote como não jogado

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Vital'ô: 21
- Inter FC de Bujumbura: 9
- Maniema Fantastique: 7
- Inter Star: 4
- Le Messager de Ngozi: 3
- Aigle Noir de Makamba: 3
- Stella Matutina: 2
- Prince Louis: 2
- Athlético Olympique: 2
- LLB S4A: 2
- Espoir de Bujumbura: 1
- BS Dynamik: 1
- Muzinga: 1
- Flambeau de l'Est: 1
- Flambeau du Centre: 1
- Bumamuru: 1
- Sem campeão: 2003

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1963 | Stella Matutina | — |
| 1964 | Stella Matutina | — |
| 1965 | Maniema Fantastique | — |
| 1966 | Maniema Fantastique | — |
| 1967 | Maniema Fantastique | — |
| 1968 | Maniema Fantastique | — |
| 1969 | Espoir de Bujumbura | — |
| 1970 | Inter FC de Bujumbura | Vital'ô |
| 1971 | Vital'ô | — |
| 1972 | BS Dynamik | Vital'ô |
| 1974 | Inter FC de Bujumbura | Vital'ô |
| 1975 | Inter FC de Bujumbura | — |
| 1976 | Prince Louis | — |
| 1977 | Inter FC de Bujumbura | — |
| 1978 | Inter FC de Bujumbura | Vital'ô |
| 1979 | Vital'ô | — |
| 1980 | Vital'ô | — |
| 1981 | Vital'ô | — |
| 1982 | Maniema Fantastique | Vital'ô |
| 1983 | Vital'ô | — |
| 1984 | Vital'ô | — |
| 1985 | Inter FC de Bujumbura | — |
| 1986 | Vital'ô | — |
| 1987 | Inter FC de Bujumbura | — |
| 1988 | Inter FC de Bujumbura | — |
| 1989 | Inter FC de Bujumbura | Vital'ô |
| 1990 | Vital'ô | — |
| 1991 | Inter Star | Vital'ô |
| 1992 | Inter Star | — |
| 1994 | Vital'ô | — |
| 1995 | Maniema Fantastique | — |
| 1996 | Vital'ô | — |
| 1997 | Maniema Fantastique | — |
| 1998 | Vital'ô | Inter Star |
| 1999 | Vital'ô | Chanic |
| 2000 | Vital'ô | Athlético Olympique |
| 2001 | Prince Louis | Elite de Bujumbura |
| 2002 | Muzinga | — |
| 2003 | — | — |
| 2004 | Athlético Olympique | Inter Star |
| 2005 | Inter Star | Muzinga |
| 2006 | Vital'ô | Prince Louis |
| 2007 | Vital'ô | Inter Star |
| 2008 | Inter Star | Vital'ô |
| 2009 | Vital'ô | — |
| 2010 | Vital'ô | Inter Star |
| 2010/11 | Athlético Olympique | LLB S4A |
| 2011/12 | Vital'ô | Athlético Olympique |
| 2012/13 | Flambeau de l'Est | Athlético Olympique |
| 2013/14 | LLB S4A | Flambeau de l'Est |
| 2014/15 | Vital'ô | LLB S4A |
| 2015/16 | Vital'ô | Le Messager de Ngozi |
| 2016/17 | LLB S4A | Athlético Olympique |
| 2017/18 | Le Messager de Ngozi | LLB S4A |
| 2018/19 | Aigle Noir de Makamba | Musongati |
| 2019/20 | Le Messager de Ngozi | Musongati |
| 2020/21 | Le Messager de Ngozi | Kayanza United |
| 2021/22 | Flambeau du Centre | Athlético Olympique |
| 2022/23 | Bumamuru | Flambeau du Centre |
| 2023/24 | Vital'ô | Flambeau du Centre |
| 2024/25 | Aigle Noir de Makamba | Musongati |
| 2025/26 | Aigle Noir de Makamba | Musongati |

**Rebaixados marcados na classificação:** 43 em 16 edições (só onde a tabela publicada marca a queda); quem mais caiu: Delta Star de Gatumba (2), Prince Louis (2), Les Crocos de Rumonge (2), Les Jeunes Athlétiques (2), Les Eléphants de Bubanza (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2011/12: LLB S4A -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bdi-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2005 · buru05:20:** [fase = Final] a final da fase nacional (o único jogo que a página traz; sem título de fase)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 21)

- **1999:** Nos dois jogos em que a RSSSF só diz quem venceu ("bt"), o ogol dá o placar: Chanic 3-0 Maniema Fantastique (volta da semifinal, 7/11) e Vital'ô 1-0 Chanic (final, 21/11); fica a RSSSF, sem placar.
- **1999:** A volta da semifinal Vital'ô 1-0 Inter Star (1-1 no total) foi decidida nos pênaltis ("Vital'O won on penalties"), sem o placar dos pênaltis na página.
- **2008:** A página traz o mesmo mandante nos dois turnos em 9 confrontos dos jogos que a página traz; a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- **2010:** A página traz o mesmo mandante nos dois turnos em 22 confrontos (por exemplo, Athlético Olympique x Inter Star: 1-2 na 2ª rodada e 1-0 na 21ª); a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- **2010/11:** A página traz o mesmo mandante nos dois turnos em 6 confrontos; a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- **2011/12:** A página traz o mesmo mandante nos dois turnos em 1 confronto (Vital'ô x Flamengo de Ngagara); a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- **2013/14:** A página traz o mesmo mandante nos dois turnos em 6 confrontos; a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- **2014/15:** Divergências que ficam: Inter Star e Académie Tchité têm um gol contra a mais na tabela que nos jogos. É o jogo entre os dois de 17/5/2015, "apparently awarded a 0-1 loss against both": a tabela conta a derrota e um gol contra para cada um ("overall goal difference -2 due to one match being awarded a 0-1 loss against both clubs"); a soma conta a derrota sem gols.
- **2014/15:** A página traz o mesmo mandante nos dois turnos em 1 confronto (Académie Tchité x Le Messager de Ngozi); a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- **2015/16:** A página traz o mesmo mandante nos dois turnos em 2 confrontos (Le Messager de Ngozi x Les Jeunes Athlétiques e Vital'ô x LLB S4A); a tabela fecha com os jogos e não há 2ª fonte para dizer qual turno está com o mando trocado: fica a página.
- **2018/19:** O ogol dá outra data, de uma a três semanas antes da da RSSSF, em 30 jogos das primeiras rodadas e de novembro e dezembro (mesmo mando e mesmo placar): é a data marcada antes do adiamento; fica a da RSSSF.
- **2018/19:** A página traz o mesmo mandante nos dois turnos em 3 confrontos (Les Lierres x LLB S4A, Flambeau de l'Est x Aigle Noir de Makamba e Athlético Olympique x Vital'ô), e o ogol também: fica a página.
- **2019/20:** O ogol dá outra data, de uma semana a três meses antes da da RSSSF, em 16 jogos (mesmo mando e mesmo placar): é a data marcada antes do adiamento; fica a da RSSSF.
- **2020/21:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Vital'ô x Bujumbura City, nos dois turnos); fica o mando da RSSSF.
- **2020/21:** Athlético Olympique x Aigle Noir de Makamba (0-0, 6/12/2020): o ogol dá o Aigle Noir como mandante, e a página traz o Athlético como mandante nos dois turnos; o mando da página provavelmente está trocado neste jogo, mas fica a página (a tabela não muda).
- **2021/22:** Les Crocos de Rumonge 1-2 Aigle Noir de Makamba (14/8/2021): o ogol dá Aigle Noir 3-2 Les Crocos (outro mando e outro placar, a mesma vitória do Aigle Noir); fica a RSSSF (a tabela fecha com os jogos).
- **2022/23:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 4 jogos (Athlético Olympique x Bujumbura City e Musongati x BS Dynamik, nos dois turnos); fica o mando da RSSSF.
- **2023/24:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Musongati x BS Dynamik, 7/10/2023, e Kayanza United x Moso Sugar, 13/4/2024); fica o mando da RSSSF.
- **2023/24:** Inter Star 0-0 Aigle Noir de Makamba (2/12/2023): o ogol só tem o jogo marcado para 30/9, adiado ("ADI"), sem placar.
- **2024/25:** O ogol dá 0-0 em 5 jogos de 18 a 26/1/2025 que a RSSSF dá com gols (o placar não preenchido no ogol, provavelmente) e outro placar em mais 4; fica a RSSSF (a tabela fecha com os jogos).
- **2025/26:** O ogol traz Muzinga 2-2 Aigle Noir de Makamba (1/10/2025) duas vezes (jogos 11536870 e 12039467): são 241 jogos no ogol para 240 na RSSSF.

### Identidade dos clubes

Regras em `coleta/bdi-1/clubes_bdi.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Burundi: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Vital'ô", "Inter Star", "Aigle Noir de
  Makamba"); os nomes genéricos levam a cidade ("Inter FC de Bujumbura", "Olympic Star de Muyinga", "Royal FC de
  Muramvya", "Santos de Cibitoke"), porque há clubes com o mesmo nome em outros países (Aigle Noir no Haiti, Royal FC
  em Burkina Faso, Espoir FC no Níger, Santos em vários).
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (buruchamp.html) e pelas notas das páginas
  ("renamed", "merged into", "full name"), e pela decisão do Guilherme (23/12/2026, opção A):
  Vital'ô = TP Bata (1971; "[*V] Vital'ô were founded as Rwanda Sport FC in 1957, changed name to ALTECO from 1962 to
  1965, to Tout Puissant Bata from 1966 to 1970 ..."; a lista: "21 Vital'ô [includes TP Bata 1971]"); Maniema
  Fantastique = Maniema = Maniema FC ("7 Maniema (Fantastique)"); LLB S4A = LLB Académic = Académic ("[*] full name
  Lydia Ludic Burundi Académic", 2009; "LLB Académic were renamed LL S4A FC (Lydia Ludic Burundi Sport 4 Africa)",
  2014/15; a lista: "LLB S4A FC [includes LLB Académic]") = LLB Amasipiri ("LLBS4 Africa were renamed LLB Amasipiri",
  2022/23); Athlético Olympique = Atlético = Athlético Academy ("Athlético Olympique remained at the top level (as
  Athlético Academy)", 2019/20) = Athlético New Oil ("Athlético Academy and New Oil FC merged into Athlético New Oil
  FC", 2021/22; a Wikipédia en liga o Athlético New Oil ao artigo do Atlético Olympic); Bujumbura City = Les Guêpiers
  du Lac ("Les Guêpiers du Lac were apparently renamed Bujumbura City", 2014/15); Magara Star = Nyanza United ("Nyanza
  United were renamed Magara Star", 2016/17); Ngozi City (Muremera) = Olympic Muremera ("Olympic Muremera apparently
  relocated and were renamed Ngozi City FC", 2016/17); BG Green Maze = BG Green Farmers (2025/26); Flambeau de l'Est
  (o "Ubumwe Academy FC" de 2022/23); BS Dynamik = Burundi Sports Dynamic (o campeão de 1972: a Wikipédia en liga os
  dois ao mesmo artigo, "Burundi Sport Dynamik New Look").
- Separados: Inter FC e Inter Star; o Espoir de 1969 (Bujumbura) e o Espoir de Gatumba (Mutimbuzi, 2010 a 2013/14); o
  Le Messager de Ngozi e o de Bujumbura (os dois na mesma liga de 2014/15 a 2017/18); o Ngozi City de 2016/17 a
  2018/19 (o ex-Olympic Muremera) e o de 2024/25 em diante ("promoted side Lumière (Ngozi) were renamed Ngozi City");
  o Flambeau de l'Est (Ruyigi) e o Flambeau du Centre (Gitega); o Etoile de l'Est (Ruyigi, 2008) e o Flambeau de
  l'Est; a Académie Tchité e o LLB Académic; Les Jeunes Athlétiques ("possibly a new name for Académie Tchité FC", sem
  certeza) e a Académie Tchité; Magara Star e Magara Young Boys.
- Nomes do ogol: "AO Bujumbura" (o Athlético Olympique), "Sports Dynamic" (o BS Dynamik), "Le Messager Ngosi", "Royal De
  Muramvya", "Académie Deira", "Green Farmers" (o BG Green Maze), "Bumamuru FC", "Vital´O FC".

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1973, 1993, a 2026/27 (em andamento), o campeonato do Interior de 2001, as ligas de Bujumbura e do Interior de 2005 a 2007, os "Reconciliation Matches" de 2004, a copa, a supercopa, a Ligue B e as divisões de baixo.
- **Edições sem jogos** (35): 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1994, 1995, 1996, 2000, 2001, 2002.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1963 a 1996 sem página de temporada na RSSSF: só o campeão da lista, e o vice (Vital'ô) só nos 7 anos da nota [*2]. 1997 a 2009 pela página de cada temporada, com parte dos jogos: 1997 (6 jogos), 1998 (2 jogos e o topo de 3), 1999 (a fase final), 2000 e 2001 (só o topo), 2002 (só o campeão), 2003 (7 jogos, sem campeão), 2004 (5 jogos e o topo de 4), 2005 a 2007 (a fase nacional), 2008 (76 jogos e o topo de 4) e 2009 (47 jogos e a tabela da 22ª rodada de 26, sem vice). Fonte que resolveria: o arquivo da Fédération de Football du Burundi (FFB) ou a imprensa de Bujumbura (Le Renouveau, Iwacu).
- Decisões do Guilherme (23/12, opção A em todas): 1973 e 1993 ('no championship') fora; 2003 sem campeão, com os 7 jogos conhecidos; de 2005 a 2007 só a fase nacional (as ligas de Bujumbura e do Interior na observação); em 2001 e 2004 a liga de Bujumbura (o Interior de 2001 fora); rótulos das páginas da RSSSF (o 2010 e o 2010/11 são edições distintas); Maniema = Maniema Fantastique, TP Bata = Vital'ô, LLB Académic = LLB S4A; vice da RSSSF onde houver, com uma fonte só antes de 2017/18. 2 pontos por vitória até 1994, sem tabela que confirme (as de 2001 em diante fecham com 3).
- Divergências explicadas no relatório: 2014/15 (derrota por 0-1 dada aos dois: um gol contra a mais na tabela para o Inter Star e a Académie Tchité); o mesmo mandante nos dois turnos em 2008 (9 confrontos), 2010 (22), 2010/11 (6), 2011/12 (1), 2013/14 (6), 2014/15 (1), 2015/16 (2) e 2018/19 (3, como no ogol), sem 2ª fonte antes de 2017/18. O ogol troca o mando em 8 jogos de 2020/21 a 2023/24, indica o mando trocado na página em Athlético x Aigle Noir (6/12/2020), dá outra data em 47 jogos de 2018/19 e 2019/20 (a de antes do adiamento), dá 0-0 em 5 jogos de janeiro de 2025 e repete Muzinga x Aigle Noir em 2025/26. Em 1999 o ogol dá o placar dos dois 'bt' (Chanic 3-0 Maniema, Vital'ô 1-0 Chanic): ficou a RSSSF, sem placar.
- Artilheiros com duas fontes só em 2008 (Eric Gatoto, 18; COD1-009). Em 2007 os 12 gols de Wembo Sutch são do grupo de Bujumbura, fora da edição; os outros anos da lista do en não têm artilheiro na RSSSF. Autores dos gols só em 2 jogos; cartões, nenhum.
- Identidade a conferir: Athlético Olympique = Athlético Academy = Athlético New Oil (fusão com o New Oil FC em 2021/22; o ogol usa o mesmo código); LLB S4A = LLB Académic = LLB Amasipiri; Bujumbura City = Les Guêpiers du Lac ('apparently renamed'); Magara Star = Nyanza United; Ngozi City (Muremera) = Olympic Muremera, separado do Ngozi City de 2024/25 (ex-Lumière; o ogol usa o mesmo código para os dois); BS Dynamik = Burundi Sports Dynamic (o campeão de 1972, pela Wikipédia en, sem nota da RSSSF); o Espoir de 1969 separado do Vital'ô (a nota [*V] diz que o Vital'ô se chamou Espoir em 1971-72, mas a lista conta o título de 1969 à parte); Les Jeunes Athlétiques separados da Académie Tchité ('possibly a new name'). Nomes com a cidade nos genéricos (Aigle Noir de Makamba, Royal FC de Muramvya, Santos de Cibitoke, Elite de Bujumbura, Espoir de Gatumba, FC Touba de Bujumbura).

## 10. Arquivos e comandos

Código em `coleta/bdi-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato do Burundi no ogol ("Liga do Burundi", "Ligue A") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Burundi para data/coleta/bdi-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Burundi, em inglês ("Burundi Ligue A"), francês |
| `clubes_bdi.py` | Identidade dos clubes do Burundi: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato do Burundi: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Burundi (bdi-1): de 1963 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional do Burundi, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Burundi e grava o pacote em data/coleta/bdi-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato do Burundi: trechos das páginas da RSSSF (data/coleta/bdi-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF do campeonato do Burundi com o ogol (copiado de coleta/moz-1/outras_fontes.py). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/bdi-1/wikipedia/en_<temporada>.txt; sem tabela nele, |

- Fontes baixadas: `data/coleta/bdi-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-bdi-1/`.
- Pacote: `data/coleta/bdi-1/pacote/`; relatório: `docs/coleta/bdi-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/bdi-1/baixar_ogol.py
python coleta/bdi-1/baixar_rsssf.py
python coleta/bdi-1/baixar_wikipedia.py
python coleta/bdi-1/importar.py
python coleta/bdi-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py bdi-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

