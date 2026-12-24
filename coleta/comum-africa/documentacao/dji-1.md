# Campeonato Djibutiano (`dji-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/dji-1/pacote/`, do código `coleta/dji-1/` e do relatório `docs/coleta/dji-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 36, de 1987 a 2025/26; 12 sem jogos.
- **Jogos:** 1421 (1407 com placar); **gols:** 4607; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 48; **artilheiros:** 3 edições com artilheiro (3 linhas, com empates).
- **Classificação final:** 36 edições; **tabelas publicadas guardadas para conferência:** 166 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional do Djibuti (Championnat National de 1ère Division, Djibouti Premier League) de 1987 a 2025/26, como a lista de campeões da RSSSF: 36 campeões. 1989, 1990, 1992 e 1993 não foram disputados. A Super Ligue de 2017 a 2019 (pós-temporada entre os 5 primeiros) fica de fora. Até 2010/11 quase só o campeão, o topo da tabela e alguns jogos.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato do Djibuti (dji-1): de 1987 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): a 1ª divisão (Championnat National de 1ère Division, hoje Djibouti Premier League)
como a lista da RSSSF (tablesd/djichamp.html, "Number of Known Titles (36; since 1987)"): 36 edições, todas com campeão.
Decisões do Guilherme (24/12, opção A em todas):
- os campeões de 1996/97 (FAD), 1997/98 (CDE) e 1999/00 (AS Boreh) seguem a RSSSF e a Wikipédia en (a fr e a pt dão
  outros; a RSSSF diz seguir a federação desde 1996/97);
- CDE (CDE-Colas, CDE/Arta, Arta/SIHD) e AS Arta/Solar7 são um clube só; FNS, FNP e Police Nationale também; o FC Arta
  (FC Arta/SIHD, desde 2024/25) é outro clube;
- a Super Ligue de 2017, 2018 e 2019 (pós-temporada entre os 5 primeiros) fica de fora;
- 2024/25: o jogo combinado FC Arta x Garde Côtes (1-2 em campo) entra como derrota para os dois, como a tabela final;
- rótulos da RSSSF: "1996" em ano civil e depois "1996/97", sempre em duas metades.
Ficam de fora 1989, 1990, 1992 e 1993 (não disputados), a 2026/27 (em andamento), as copas, a supercopa e a 2ª e a 3ª
divisões.

Temporadas: ano civil em 1987, 1988, 1991, 1994, 1995 e 1996; duas metades de 1996/97 a 2025/26.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (dji87, dji88, dji91, dji01 ... dji09, dji2010 ...
dji2026; de 1994 a 1999/00 não há página: só o campeão da lista). trechos: [(página, linha inicial, linha final)];
linha inicial 0: logo depois do título da 1ª divisão ("Championnat National de 1ère Division", "Championship",
"Championnat national de la 1ère division"); linha final None: a copa ou outra competição (FIM_PADRAO). Os anos antigos
trazem só parte dos jogos (incompleta) e uma classificação incompleta (parcial: as linhas da página com o campeão, o topo
da tabela, "Runners-up", "finished 2nd" e os participantes sem posição). participantes: linhas da página com os outros
clubes da edição (tabela parcial ou lista de jogos sem resultado), que entram na classificação sem posição. O ogol
("Liga Jibuti") tem os jogos de 2013/14 e de 2017/18 a 2025/26: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 36, de 1987 a 2025/26, como a lista de campeões da RSSSF (`djichamp.html`, "Number of Known Titles (36; since 1987)"): todas com campeão. Temporadas: ano civil em 1987, 1988, 1991, 1994, 1995 e 1996; duas metades de 1996/97 em diante. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: 1987, 1988 e 1991; de 2000/01 a 2010/11 alguns jogos e o topo da tabela; a temporada inteira de 2011/12 em diante; de 1994 a 1999/00 não há página); ogol (Liga Jibuti: os jogos de 2013/14 e de 2017/18 a 2025/26, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; a de artilheiros; as tabelas dos artigos de temporada de 2015/16 a 2022/23, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente, sem o patrocinador; os nomes genéricos com "de Djibouti"; os que mudaram de nome são um só, pelas notas da lista e das páginas e pelas decisões do Guilherme. Regras em `coleta/dji-1/clubes_dji.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1991). Nos anos antigos, a classificação incompleta da página: as posições que ela dá e, depois, os outros participantes, sem posição na página (observação "participante"). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 15.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (21): 1987, 1988, 1991, 1994, 1995, 1996, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2001/02, 2002/03, 2003/04, 2004/05, 2005/06, 2006/07, 2007/08, 2008/09, 2009/10, 2010/11.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 8 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 10 | 87 | 74% | 0% | 69% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 812 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 522 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1987: 4 clubes
- 1988: 1 clubes
- 1991: 7 clubes
- 1994 a 1999/00: 1 clubes
- 2000/01: 10 clubes
- 2001/02: 11 clubes
- 2002/03 a 2005/06: 10 clubes
- 2006/07: 3 clubes
- 2007/08: 6 clubes
- 2008/09 a 2009/10: 3 clubes
- 2010/11 a 2021/22: 10 clubes
- 2022/23: 9 clubes
- 2023/24 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1987 a 1991: 2
- 1994 a 2025/26: 3

**Nome oficial:**

- 1987 a 2025/26: Championnat National de 1ère Division

**Formato** (fases na ordem, do edicoes.csv):

- 1987: sem jogos (só a classificação incompleta)
- 1988: sem jogos (só o campeão)
- 1991: sem jogos (só a tabela final)
- 1994 a 1999/00: sem jogos (só o campeão)
- 2000/01 a 2007/08: jogos incompletos (só os resultados que a página traz)
- 2008/09 a 2009/10: sem jogos (só a classificação incompleta)
- 2010/11: jogos incompletos (só os resultados que a página traz)
- 2011/12 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 28 edições
- lista de campeões da RSSSF: 8 edições

**Observações das edições:**

- 1987: a página só traz o campeão (AS Merill, 19 pontos) e três outros participantes (AS Port, STID e CDE)
- 1988: a página só traz o campeão (CDE), a final da copa e a da supercopa
- 1991: a página só traz a tabela final, sem jogos; o AS Port jogou uma rodada a menos ("why AS Port played one round less, or rather all the other teams played one extra round is unknown")
- 1994: a RSSSF não tem página da temporada: só o campeão da lista
- 1995: a RSSSF não tem página da temporada: só o campeão da lista
- 1996: a RSSSF não tem página da temporada: só o campeão da lista
- 1996/97: a RSSSF não tem página da temporada: só o campeão da lista
- 1997/98: a RSSSF não tem página da temporada: só o campeão da lista
- 1998/99: a RSSSF não tem página da temporada: só o campeão da lista
- 1999/00: a RSSSF não tem página da temporada: só o campeão da lista
- 2000/01: a página só traz dois jogos do returno, o 1º, o 2º e o 5º da tabela final (Force Nationale de Police, CDE e Gendarmerie Nationale) e os outros participantes, sem posição
- 2001/02: a página só traz alguns jogos, os participantes e tabelas do meio da temporada só com os pontos; a última, depois da 16ª rodada (de 18), tem o AS Boreh campeão com 37 pontos, o AS Ali Sabieh e o Kartileh com 29 e a Gendarmerie com 26: fica só o campeão, os outros sem posição
- 2002/03: a classificação é a tabela final da página, com as 10 posições; jogos, vitórias, empates e derrotas só do 1º e do 2º, os pontos só do 1º ao 3º, sem os gols
- 2003/04: a página só traz alguns jogos, a tabela de 31/03 (só pontos) e o campeão da tabela final (Gendarmerie Nationale, 34 pontos); os outros clubes entram sem posição
- 2004/05: a página só traz alguns jogos (a maioria listada sem placar) e o topo da tabela depois da 17ª rodada (CDE e Poste de Djibouti com 36 pontos; o CDE foi campeão): fica só o campeão, os outros sem posição
- 2005/06: a página só traz alguns jogos e tabelas do meio da temporada (a última, de 13/04, depois da 10ª rodada): fica só o campeão (SID), os outros sem posição
- 2006/07: a página só traz um jogo, o campeão (CDE/Colas) e o vice (SID)
- 2007/08: a página só traz três jogos, o campeão (SID), o 2º (Kartileh FC, "aka Sheraton Hôtel (?)") e o 4º (CDE/Colas)
- 2008/09: a página só traz o 1º (AS Ali Sabieh), o 2º (Guelleh Batal, gols 55-21) e o 5º (Kartileh DjibSat) da tabela final, sem jogos ("10 participants")
- 2009/10: a página só traz o topo da tabela ("Top Final (?) Table"), com o AS Port em 1º e o AS Ali Sabieh e a Guelleh Batal com 32 pontos em 17 jogos, sem jogos
- 2010/11: a página só traz a tabela final e dois jogos (os do AS Port com o Djibouti Télécom)
- 2019/20: parada depois da 12ª rodada (14/03/2020) e retomada em 29/07/2020 (Covid-19): as rodadas 13 a 18 foram de 29/07 a 05/09/2020; os 90 jogos foram disputados
- 2022/23: a Police Nationale desistiu antes de começar ("withdrew"): 9 clubes, 72 jogos; Dikhil x SDC Group (2-0 em campo) foi dado 0-3
- 2024/25: FC Arta x Garde Côtes (rodada 17, 1-2 em campo) foi dado como derrota para os dois (jogo combinado; decisão da Commission d'Appel de 22/05) e o Garde Côtes perdeu 3 pontos: o título foi para o AS Ali Sabieh
- 2025/26: três jogos dados 0-3 por não comparecimento ("dns") e 3 pontos a menos para o AS Arta/Solar7 e para a Garde Républicaine

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- AS Ali Sabieh/Djibouti Télécom: 8
- AS Arta/Solar7: 7
- Force Nationale de Police de Djibouti: 5
- AS Port de Djibouti: 5
- AS Boreh: 2
- Gendarmerie Nationale de Djibouti: 2
- Société Immobilière de Djibouti: 2
- Garde Républicaine de Djibouti: 2
- AS Etablissements Merill: 1
- Aéroport de Djibouti: 1
- Forces Armées Djiboutiennes: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1987 | AS Etablissements Merill | — |
| 1988 | AS Arta/Solar7 | — |
| 1991 | Aéroport de Djibouti | AS Port de Djibouti |
| 1994 | Force Nationale de Police de Djibouti | — |
| 1995 | Force Nationale de Police de Djibouti | — |
| 1996 | Force Nationale de Police de Djibouti | — |
| 1996/97 | Forces Armées Djiboutiennes | — |
| 1997/98 | AS Arta/Solar7 | — |
| 1998/99 | Force Nationale de Police de Djibouti | — |
| 1999/00 | AS Boreh | — |
| 2000/01 | Force Nationale de Police de Djibouti | AS Arta/Solar7 |
| 2001/02 | AS Boreh | — |
| 2002/03 | Gendarmerie Nationale de Djibouti | AS Ali Sabieh/Djibouti Télécom |
| 2003/04 | Gendarmerie Nationale de Djibouti | — |
| 2004/05 | AS Arta/Solar7 | — |
| 2005/06 | Société Immobilière de Djibouti | — |
| 2006/07 | AS Arta/Solar7 | Société Immobilière de Djibouti |
| 2007/08 | Société Immobilière de Djibouti | FC Kartileh |
| 2008/09 | AS Ali Sabieh/Djibouti Télécom | Garde Républicaine de Djibouti |
| 2009/10 | AS Port de Djibouti | AS Ali Sabieh/Djibouti Télécom |
| 2010/11 | AS Port de Djibouti | Garde Républicaine de Djibouti |
| 2011/12 | AS Port de Djibouti | AS Arta/Solar7 |
| 2012/13 | AS Ali Sabieh/Djibouti Télécom | FC Dikhil |
| 2013/14 | AS Ali Sabieh/Djibouti Télécom | Garde Républicaine de Djibouti |
| 2014/15 | AS Ali Sabieh/Djibouti Télécom | AS Port de Djibouti |
| 2015/16 | AS Ali Sabieh/Djibouti Télécom | AS Port de Djibouti |
| 2016/17 | AS Ali Sabieh/Djibouti Télécom | AS Port de Djibouti |
| 2017/18 | AS Ali Sabieh/Djibouti Télécom | Garde Républicaine de Djibouti |
| 2018/19 | AS Port de Djibouti | AS Espérance Sportive Djibouti |
| 2019/20 | Garde Républicaine de Djibouti | AS Port de Djibouti |
| 2020/21 | AS Arta/Solar7 | Force Nationale de Police de Djibouti |
| 2021/22 | AS Arta/Solar7 | AS Port de Djibouti |
| 2022/23 | Garde Républicaine de Djibouti | AS Ali Sabieh/Djibouti Télécom |
| 2023/24 | AS Arta/Solar7 | AS Ali Sabieh/Djibouti Télécom |
| 2024/25 | AS Ali Sabieh/Djibouti Télécom | Garde Côtes de Djibouti |
| 2025/26 | AS Port de Djibouti | AS Ali Sabieh/Djibouti Télécom |

**Rebaixados marcados na classificação:** 33 em 17 edições (só onde a tabela publicada marca a queda); quem mais caiu: SDC Group (3), EAD (3), Arhiba (3), AS Jeunes Jago (3), Q5 de Djibouti (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2024/25: Garde Côtes de Djibouti -3
- 2025/26: Garde Républicaine de Djibouti -3
- 2025/26: AS Arta/Solar7 -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/dji-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2005/06 · dji06:31:** tabela depois da 3ª rodada, só com a linha do 1º completa (as outras sem os números): não é a final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 28)

- **1988:** O campeão da lista é o CDE (AS Compagnie Djibouti-Ethiopie, CDE/Colas): pela decisão do Guilherme (24/12, opção A), é o mesmo clube do AS Arta/Solar7 ("AS CDE/Arta were renamed Arta/SIHD", 2016/17).
- **1994:** O campeão da lista é a Force Nationale Securité (FNS): pela decisão do Guilherme (24/12, opção A), é o mesmo clube da Force Nationale de Police (a lista: "Force Nationale de Police [includes Force Nationale Securité]").
- **1995:** O campeão da lista é a Force Nationale Securité (FNS): pela decisão do Guilherme (24/12, opção A), é o mesmo clube da Force Nationale de Police (a lista: "Force Nationale de Police [includes Force Nationale Securité]").
- **1996:** O campeão da lista é a Force Nationale Securité (FNS): pela decisão do Guilherme (24/12, opção A), é o mesmo clube da Force Nationale de Police (a lista: "Force Nationale de Police [includes Force Nationale Securité]"). A RSSSF e a Wikipédia en rotulam "1996" e depois "1996/97" (o ogol: 1995/96 e 1996/97).
- **1996/97:** As Wikipédias fr e pt dão a FNP/FNS campeã; a RSSSF (que diz seguir a federação desde 1996/97) e a Wikipédia en dão as Forces Armées Djiboutiennes (FAD): fica a RSSSF (decisão do Guilherme, 24/12, opção A).
- **1997/98:** As Wikipédias fr e pt dão a FNP/FNS campeã; a RSSSF e a Wikipédia en dão o CDE: fica a RSSSF (decisão do Guilherme, 24/12, opção A).
- **1997/98:** O campeão da lista é o CDE (AS Compagnie Djibouti-Ethiopie, CDE/Colas): pela decisão do Guilherme (24/12, opção A), é o mesmo clube do AS Arta/Solar7 ("AS CDE/Arta were renamed Arta/SIHD", 2016/17).
- **1998/99:** A Wikipédia pt chama o campeão de Force Nationale Securité; a RSSSF, de Force Nationale de Police: o mesmo clube.
- **1999/00:** A Wikipédia fr dá o AS Arta/Solar7 (o CDE) campeão e a pt o CDE; a RSSSF e a Wikipédia en dão o AS Boreh: fica a RSSSF (decisão do Guilherme, 24/12, opção A).
- **2001/02:** "Barwako" (Osman Darar 2-4 Barwako, rodada 14) é o Fratacci: "Fratacci (Balbala) (new name for promoted club FC Barwaqo)". O "M2I Bilal" dos jogos e das tabelas é o "ETS Bilal" da lista dos participantes.
- **2003/04:** O "Al-Gamil" da tabela de 31/03 é o FC Kartileh (na copa de 2007/08: "Kartileh-Al Gamil"; em 2004/05 a página dá "Al Gamil (?)" num jogo do Poste, com o Kartileh na lista de jogos): a conferir.
- **2004/05:** O campeão da lista é o CDE (AS Compagnie Djibouti-Ethiopie, CDE/Colas): pela decisão do Guilherme (24/12, opção A), é o mesmo clube do AS Arta/Solar7 ("AS CDE/Arta were renamed Arta/SIHD", 2016/17).
- **2006/07:** O campeão da lista é o CDE (AS Compagnie Djibouti-Ethiopie, CDE/Colas): pela decisão do Guilherme (24/12, opção A), é o mesmo clube do AS Arta/Solar7 ("AS CDE/Arta were renamed Arta/SIHD", 2016/17).
- **2007/08:** O 2º, "Kartileh FC (aka Sheraton Hôtel (?))", fica como o FC Kartileh (a própria página duvida do "aka Sheraton Hôtel"; o Sheraton Hôtel de 2005/06 fica separado).
- **2009/10:** A tabela da página é "Top Final (?) Table", com o 2º e o 3º com 17 jogos: o vice (AS Ali Sabieh, à frente da Guelleh Batal com os mesmos 32 pontos) é o da página.
- **2013/14:** O ogol chama o Horizon Djibouti de "Onead" (com o código do ONEAD, que não jogou a 1ª divisão em 2013/14) nos 18 jogos dele: mesmas datas e mesmos placares da RSSSF.
- **2013/14:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (AS Ali Sabieh x Gendarmerie Nationale, 21/02/2014); fica o mando da RSSSF.
- **2017/18:** O ogol dá outra data (de 10 a 15 dias) em 5 jogos; fica a da RSSSF (a página traz a data de cada rodada; o casamento foi pelo par de clubes com o mesmo mando, que na liga de turno e returno só acontece uma vez).
- **2019/20:** O ogol dá outra data (de 29/06/2020, um mês antes) em 5 jogos; fica a da RSSSF (a página traz a data de cada rodada; o casamento foi pelo par de clubes com o mesmo mando, que na liga de turno e returno só acontece uma vez).
- **2020/21:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Q5 x AS Ali Sabieh, 27/02/2021, e AS Port x AS Ali Sabieh, 15/04/2021); fica o mando da RSSSF.
- **2021/22:** O ogol dá outro placar em 1 jogo (AS Ali Sabieh x EAD, 07/04/2022: o ogol 1-0, a RSSSF 0-1); fica o da RSSSF, que fecha com a tabela final da página.
- **2023/24:** O ogol dá outro placar em 12 jogos (9 deles 0-0); fica o da RSSSF, que fecha com a tabela final da página.
- **2023/24:** O ogol dá outra data (de 2 a 5 semanas antes, nos jogos de 15/04 a 11/05/2024) em 19 jogos; fica a da RSSSF (a página traz a data de cada rodada; o casamento foi pelo par de clubes com o mesmo mando, que na liga de turno e returno só acontece uma vez).
- **2024/25:** O ogol dá outro placar em 4 jogos (2 deles 0-0); fica o da RSSSF, que fecha com a tabela final da página.
- **2024/25:** O ogol dá outra data (de 15 a 21 dias antes) em 2 jogos; fica a da RSSSF (a página traz a data de cada rodada; o casamento foi pelo par de clubes com o mesmo mando, que na liga de turno e returno só acontece uma vez).
- **2025/26:** O ogol dá outro placar em 3 jogos; fica o da RSSSF, que fecha com a tabela final da página.
- **2025/26:** O ogol dá outra data (de 14 dias antes) em 2 jogos; fica a da RSSSF (a página traz a data de cada rodada; o casamento foi pelo par de clubes com o mesmo mando, que na liga de turno e returno só acontece uma vez).
- **2025/26:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Garde Républicaine x Garde Côtes, 03/01/2026); fica o mando da RSSSF. Um jogo do ogol vem sem placar (Gendarmerie x AS Arta/Solar7).

### Identidade dos clubes

Regras em `coleta/dji-1/clubes_dji.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Djibuti: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente, sem o patrocinador da vez ("AS Ali
  Sabieh/Djibouti Télécom", "AS Arta/Solar7", "FC Dikhil"). Os nomes genéricos levam "de Djibouti" (o nome da capital em
  francês, como nas páginas: "Horizon Djibouti", "Société Immobilière de Djibouti"), para não confundir com os clubes dos
  outros países: AS Port de Djibouti, Gendarmerie Nationale de Djibouti, Garde Républicaine de Djibouti, Force Nationale
  de Police de Djibouti, Aéroport de Djibouti, Total de Djibouti, Garde Côtes de Djibouti, Sheraton Hôtel de Djibouti e
  Q5 de Djibouti.
- Os que mudaram de nome são um só, pelas notas da lista de campeões (djichamp.html) e das páginas, e pelas decisões do
  Guilherme (24/12/2026, opção A):
  AS Arta/Solar7 = CDE (AS Compagnie Djibouti-Ethiopie, Chemin de Fer Djibouto-Ethiopien, CDE/Colas, AS CDE-Colas/
  OILIBYA, AS CDE/Arta, Arta/SIHD em 2016/17: "AS CDE/Arta were renamed Arta/SIHD", 2016/17; decisão A);
  Force Nationale de Police = Force Nationale Securité (FNS) = Police Nationale (a lista: "Force Nationale de Police
  [includes Force Nationale Securité]"; 2005/06: "FNP (Police Nationale)"; 2020/21: "Police Nationale enter (for the
  first time in 15 years)"; decisão A);
  AS Ali Sabieh/Djibouti Télécom = ASAS = Djibouti Télécom (2006/07: "ASAS = AS Ali Sabieh"; 2008/09: "AS Ali Sabieh =
  Association Sportive d'Ali-Sabieh Djibouti Telecom");
  Société Immobilière de Djibouti (SID) = Poste de Djibouti (2004/05: "On Nov 11, Poste de Djibouti changed name to
  Société Immobilière de Djibouti (Kartileh)");
  Garde Républicaine = Guelleh Batal (2008/09: "Guelleh Batal = Guelleh Batal de la Garde Républicaine (founded Nov
  2005)"; depois Guelleh Batal/SID, CF Garde Républicaine/SID e CF Garde Républicaine/SIAF);
  Total = Jeunesse Espoir (2001/02 e 2002/03: "Jeunesse Espoir changed name to Total");
  AS Espérance Sportive Djibouti = Bahache/Université de Djibouti = AES Djib./Université de Djibouti (2019/20: "AS
  Espérance Sportive Djibouti formerly also known as Université de Djibouti");
  ACS Hayableh = Académie CS/CNSS (2023/24: "ACS Hayableh/CNSS were renamed Académie Club Sportif/CNSS");
  Institut Saoudien = Institut/ETP (2019/20: "promoted side Institut Saoudien were renamed Institut/Entreprise Travaux
  Public");
  Fratacci = FC Barwaqo ("Barwako" num jogo de 2001/02; 2001/02: "new name for promoted club FC Barwaqo");
  ETS Bilal = M2I Bilal (2001/02: os dois nomes na mesma temporada, um na lista dos participantes e o outro nos jogos e
  nas tabelas);
  SDC Group = Hôpital de Balbala (SDC Group/Hôpital de Balbala, 2014/15 a 2016/17; a Wikipédia en liga o SDC Group ao
  artigo "SDC Group/Hôpital Balbala FC");
  FC Kartileh = Al-Gamil (2003/04 o "Al-Gamil" está no lugar do Kartileh; 2007/08: "Kartileh-Al Gamil" na copa; 2004/05:
  "Al Gamil (?)" num jogo, com o Kartileh na lista de jogos) = Kartileh DjibSat (2008/09) = "Kartileh FC (aka Sheraton
  Hôtel (?))" (2007/08);
  EAD = EAD/FC Balbala (2012/13) = EAD/PK 12 (2019/20, 2021/22).
- Separados (sem nota que os ligue): o FC Arta (FC Arta/SIHD, desde 2024/25, ao lado do AS Arta/Solar7; decisão A) e o
  AS Arta/Solar7; o FC Kartileh (até 2010/11) e o AS Kartileh/UCIG (2017/18 e 2018/19; na 3ª divisão de 2010/11 o "AS
  Kartileh" e o "Kartileh/CDC Q7 BIS" jogavam ao lado do Kartileh da 1ª); o Fratacci (2001/02) e o AS Barwaqo/CCO
  (2020/21); o OCDE (1991) e o CDE; o ONED (1991) e o ONEAD (2010/11, 2011/12); o Sheraton Hôtel (2005/06) e o FC
  Kartileh; a Coordination Associations Balbala (2002/03, "CAB", "Balbala") e o EAD/FC Balbala (2012/13); a Garde
  Républicaine da copa de 2002/03 (outro clube, antes da Guelleh Batal, de 2005) não está no pacote.
- Nomes curtos que dependem do ano: "Arta" é o AS Arta/Solar7 (o FC Arta vem sempre como "FC Arta"); "Kartileh" é o FC
  Kartileh até 2010/11 e o AS Kartileh/UCIG de 2017/18 em diante; "Balbala" é a CAB (2002/03) e "FC Balbala" o EAD
  (2012/13); "Poste" é o SID (até 2004/05).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1989, 1990, 1992 e 1993 (não disputados), a 2026/27 (em andamento), a Super Ligue (2017 a 2019), a Coupe du 27 Juin, a supercopa e a 2ª e a 3ª divisões.
- **Edições sem jogos** (12): 1987, 1988, 1991, 1994, 1995, 1996, 1996/97, 1997/98, 1998/99, 1999/00, 2008/09, 2009/10.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1988 e 1994 a 1999/00 só com o campeão da lista da RSSSF (de 1994 a 1999/00 não há página); 1987 só com o campeão (19 pontos) e três participantes; 1991 só com a tabela final; de 2000/01 a 2007/08 só parte dos jogos (de 1 a 20 por temporada, muitos listados sem placar), com a classificação só do campeão e dos participantes (2001/02, 2003/04, 2004/05, 2005/06) ou do topo (2000/01, 2002/03, 2006/07, 2007/08); 2008/09 e 2009/10 só o topo da tabela; 2010/11 a tabela final e dois jogos. Fonte que resolveria: o arquivo da Fédération Djiboutienne de Football (FDF) ou o jornal La Nation.
- Decisões do Guilherme (24/12, opção A em todas): campeões de 1996/97 (FAD), 1997/98 (CDE) e 1999/00 (AS Boreh) pela RSSSF e pela Wikipédia en (as fr e pt dão outros); CDE = AS Arta/Solar7; FNS = FNP = Police Nationale; o FC Arta (de 2024/25) separado; a Super Ligue de 2017 a 2019 fora; o jogo combinado FC Arta x Garde Côtes (2024/25) como derrota para os dois; rótulos da RSSSF ("1996" e depois "1996/97"). Fora também 1989, 1990, 1992, 1993 e a 2026/27.
- 2009/10 com o vice (AS Ali Sabieh) pela "Top Final (?) Table" da página, com 17 jogos; 2019/20 parada de março a julho de 2020 (as rodadas 13 a 18 de 29/07 a 05/09); 2022/23 com 9 clubes (a Police Nationale desistiu antes de começar); 2025/26 com três 0-3 por não comparecimento e -3 pontos para o AS Arta/Solar7 e a Garde Républicaine.
- Artilheiros com duas fontes em 3 anos (COD1-009: 2008/09, 2009/10 e 2013/14; 1988 pelo ACPM, fora do pacote; 2002/03 e 2011/12 divergem; os de 2018/19 a 2023/24 só na Wikipédia); autores dos gols, nenhum; cartões, nenhum.
- Identidade a conferir: CDE = AS Arta/Solar7 (decisão A); FC Arta separado; SID = Poste de Djibouti; Garde Républicaine = Guelleh Batal; Total = Jeunesse Espoir; AS Espérance Sportive Djibouti = Bahache/Université; ACS Hayableh = Académie CS/CNSS; SDC Group = Hôpital de Balbala; FC Kartileh = Al-Gamil (2003/04, 2004/05) e o "Kartileh FC (aka Sheraton Hôtel (?))" de 2007/08; separados o FC Kartileh e o AS Kartileh/UCIG, o Fratacci e o AS Barwaqo, o OCDE (1991) e o CDE, o ONED e o ONEAD. O ogol chama o Horizon Djibouti de 2013/14 de "Onead", troca o mando em 4 jogos e dá datas e placares (0-0) diferentes, sobretudo em 2023/24.

## 10. Arquivos e comandos

Código em `coleta/dji-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato do Djibuti no ogol ("Liga Jibuti") para data/coleta/dji-1/ogol/<id>.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato do Djibuti para data/coleta/dji-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Djibuti, em inglês ("Djibouti Premier League"), em |
| `clubes_dji.py` | Identidade dos clubes do Djibuti: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato do Djibuti (dji-1): de 1987 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato do Djibuti, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato do Djibuti e grava o pacote em data/coleta/dji-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato do Djibuti: trechos das páginas da RSSSF (data/coleta/dji-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py; a ESPN não tem a liga do Djibuti). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/dji-1/wikipedia/en_<temporada>.txt; de |

- Fontes baixadas: `data/coleta/dji-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-dji-1/`.
- Pacote: `data/coleta/dji-1/pacote/`; relatório: `docs/coleta/dji-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/dji-1/baixar_ogol.py
python coleta/dji-1/baixar_rsssf.py
python coleta/dji-1/baixar_wikipedia.py
python coleta/dji-1/importar.py
python coleta/dji-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py dji-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

