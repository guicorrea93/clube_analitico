# Campeonato Mauritano (`mtn-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/mtn-1/pacote/`, do código `coleta/mtn-1/` e do relatório `docs/coleta/mtn-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 47, de 1976 a 2025/26; 20 sem jogos.
- **Jogos:** 3793 (3743 com placar); **gols:** 8549; **gols com autor:** 58 (1%); **cartões:** 0.
- **Clubes:** 57; **artilheiros:** 8 edições com artilheiro (9 linhas, com empates).
- **Classificação final:** 47 edições; **tabelas publicadas guardadas para conferência:** 391 linhas.
- **No banco:** sim; **último commit do pacote:** 0f66d140b.
- **Observação da competição:** Campeonato nacional da Mauritânia de 1976 a 2025/26, como a lista de campeões da RSSSF (Championnat National de Première Division, Ligue 1, Super D1): 47 campeões. Sem a fase por regiões de 1973/74 a 1975 (campeão desconhecido); 1980, 1989, 1996 e 1997 não tiveram campeonato. Em 2024/25 o Al-Hilal de Omdurman e o Al-Merreikh, do Sudão, jogaram como convidados, fora da disputa do título: o Al-Hilal terminou em 1º e o FC Nouadhibou, 2º, é o campeão.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Mauritânia (mtn-1): de 1976 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde 1976, o primeiro com liga nacional, como a lista da RSSSF (tablesm/maurchamp.html; a
"maurichamp" é a de Maurício): 47 títulos, 47 edições. Os anos sem campeonato (1980, 1989, 1996, 1997) não são edição.
Ficam de fora a fase por regiões de 1973/74 a 1975 (campeão desconhecido; talvez seleções regionais, maur74), a 2026/27
(em andamento), a copa, a supercopa e as divisões de baixo. Decisão do Guilherme (16/12, opção A): em 2024/25 o
Al-Hilal de Omdurman e o Al-Merreikh, do Sudão, jogaram como convidados ("hors concours", por causa da guerra no Sudão):
os jogos deles entram e a tabela fica como a página (o Al-Hilal em 1º, "champion d'honneur"); o campeão é o FC
Nouadhibou, 2º, como a RSSSF e as Wikipédias.

Temporadas como as páginas da RSSSF: ano civil até 2005; duas metades de 2005/06 em diante, fora 2009 e 2010 (ano
civil). A lista usa o ano do fim: o "2006" é a 2005/06, o "2011" a 2010/11 ... o "2026" a 2025/26 (ROTULO_LISTA).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão
  ("Championnat national de 1ère division", "Championnat National de Première Division"; as páginas de 2010 em diante
  repetem o título no índice do topo); linha final None: a copa ou outra divisão (FIM_PADRAO).
- o ogol (Super D1) tem os jogos de 2017/18 a 2025/26: 2ª fonte (data e placar), casado em outras_fontes.
Pontos: 2-1-0 até 1993 (as somas das tabelas de 1988 e 1992 fecham com 2 pontos por vitória); 3-1-0 desde 2000.
```

**Edições:** 47, de 1976 a 2025/26, como a lista de campeões da RSSSF (`maurchamp.html`): 47 campeões. Temporadas como as páginas: ano civil até 2005, duas metades de 2005/06 em diante (fora 2009 e 2010); a lista usa o ano do fim (o "2006" é a 2005/06 ... o "2026" a 2025/26). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Fontes:** RSSSF (lista de campeões, sem vice; páginas de 1988, 1990 a 1993, 1998, 1999 e de cada temporada de 2000 em diante: até 1999 só o campeão, a ordem do topo ou os pontos; 2000 a 2002 poucos jogos; a temporada inteira de 2003 em diante); ogol (Super D1: os jogos de 2017/18 a 2025/26, para conferir data e placar); Wikipédia em inglês (lista de campeões do artigo "Super D1", 2ª fonte; artilheiros) e as tabelas dos artigos de temporada em inglês e em francês (3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas. Regras em `coleta/mtn-1/clubes_mtn.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 18.
- **Edições com alguma tabela divergente** (4; motivo no relatório, na edição): 2005, 2005/06, 2015/16, 2024/25.
- **Edições sem tabela para conferir** (25): 1976, 1977, 1978, 1979, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1990, 1991, 1992, 1993, 1994, 1995, 1998, 1999, 2000, 2001, 2002, 2003, 2004.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 8 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 10 | 882 | 92% | 0% | 97% | 0% | 0% | 0% | 2% | 0.0 |
| 2010s | 11 | 1766 | 100% | 0% | 100% | 0% | 0% | 0% | 1% | 0.0 |
| 2020s | 6 | 1145 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1976 a 1987: 1 clubes
- 1988 a 1990: 12 clubes
- 1991: 5 clubes
- 1992: 10 clubes
- 1993: 6 clubes
- 1994 a 1995: 1 clubes
- 1998 a 2000: 11 clubes
- 2001: 9 clubes
- 2002: 10 clubes
- 2003 a 2005: 14 clubes
- 2005/06 a 2010: 12 clubes
- 2010/11: 9 clubes
- 2011/12 a 2014/15: 14 clubes
- 2015/16: 13 clubes
- 2016/17 a 2019/20: 14 clubes
- 2020/21: 16 clubes
- 2021/22 a 2023/24: 14 clubes
- 2024/25: 16 clubes
- 2025/26: 14 clubes

**Pontos por vitória:**

- 1976 a 1993: 2
- 1994 a 1999: 
- 2000 a 2025/26: 3

**Nome oficial:**

- 1976 a 2013/14: Championnat National de Première Division
- 2014/15 a 2025/26: Ligue 1 (Super D1)

**Formato** (fases na ordem, do edicoes.csv):

- 1976 a 1987: sem jogos (só o campeão)
- 1988: sem jogos (só a classificação incompleta)
- 1990: sem jogos (só o campeão)
- 1991 a 1993: sem jogos (só a classificação incompleta)
- 1994 a 1999: sem jogos (só o campeão)
- 2000 a 2004: jogos incompletos (só os resultados que a página traz)
- 2005: pontos corridos
- 2005/06: 2 grupos + grupos do título e do rebaixamento
- 2006/07 a 2012/13: pontos corridos
- 2013/14: 2 grupos + grupos do título e do rebaixamento
- 2014/15 a 2019/20: pontos corridos
- 2020/21: 2 grupos + grupos do título e do rebaixamento
- 2021/22 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2003: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2005/06: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 2013/14: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 2020/21: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 30 edições
- lista de campeões da RSSSF: 17 edições

**Observações das edições:**

- 1976: a RSSSF só traz o campeão
- 1977: a RSSSF só traz o campeão
- 1978: a RSSSF só traz o campeão
- 1979: a RSSSF só traz o campeão
- 1981: a RSSSF só traz o campeão
- 1982: a RSSSF só traz o campeão
- 1983: a RSSSF só traz o campeão
- 1984: a RSSSF só traz o campeão
- 1985: a RSSSF só traz o campeão
- 1986: a RSSSF só traz o campeão
- 1987: a RSSSF só traz o campeão
- 1988: a RSSSF só traz a tabela final, com os pontos ("Final(?) Table", a página: "1988 (1988/89?)"); 12 clubes em turno único (a soma dos pontos, 132, é a de 66 jogos com 2 pontos)
- 1990: a RSSSF só traz o campeão e os outros clubes da 1ª divisão
- 1991: a RSSSF só traz os cinco primeiros da tabela final, sem números
- 1992: a RSSSF só traz a tabela final com os jogos e os pontos (10 clubes, turno e returno)
- 1993: a RSSSF só traz os seis primeiros da tabela final, sem números
- 1994: a RSSSF só traz o campeão
- 1995: a RSSSF só traz o campeão
- 1998: a RSSSF só traz o campeão e os outros clubes da 1ª divisão
- 1999: a RSSSF só traz o campeão e os outros clubes da 1ª divisão
- 2000: a RSSSF só traz a fase final ("Championship Playoff", quatro clubes, um deles sem nome na página): a classificação são os dois primeiros
- 2001: a RSSSF só traz as seis primeiras rodadas e o campeão (FC Nouadhibou); o SMCP e o ASC SNIM foram rebaixados, segundo a página ("SMCP (Nouadhibou) and ASC SNIM (Nouadhibou) were apparently relegated")
- 2002: a RSSSF só traz algumas rodadas (o campeonato teve 36, quatro turnos) e os dois primeiros da tabela final
- 2004: a classificação é a tabela da página "on Oct 5" (só os jogos, o saldo e os pontos); o ASC Gendrim e o Terrouzi FC desistiram (problemas financeiros; só os jogos do 1º turno contam) e foram rebaixados: estão no fim, em 13º e 14º, sem números (a página os lista sem posição, "[forfeit] Relegated")
- 2005/06: o ASC Air Mauritanie e o FC Nouadhibou desistiram ("NB: ASC Air Mauritanie (Nouakchott) and FC Nouadhibou withdrew"): 12 clubes; o "Play-down" parou na 2ª rodada (a 3ª ficou sem resultado) e a página não diz quem caiu: o ACAS Teyarett e o ASC Oasis d'Atar não jogam a 2006/07 (sem a marca de rebaixado)
- 2010/11: o ASC Nasr (Nouakchott King's), o ASC Mauritel e o ACAS Teyarett foram excluídos por não cumprirem o regulamento ("excluded for failing to comply with regulations"): 9 clubes
- 2015/16: o ASC Guemeul desistiu ("FC Guemeul de Satara (Rosso) withdrew"): 13 clubes
- 2024/25: o Al-Hilal de Omdurman e o Al-Merreikh, do Sudão, jogaram como convidados, por causa da guerra no Sudão, sem poder ganhar o título ("hors concours"): o Al-Hilal terminou em 1º ("champion d'honneur") e o campeão é o FC Nouadhibou, 2º (decisão do Guilherme, 16/12/2026, D-147 A: os jogos e a tabela como a página); em 2025/26 os dois foram jogar a liga de Ruanda

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- FC Nouadhibou: 14
- AS Garde Nationale: 7
- ASC Police: 7
- FC Ksar: 5
- Nouakchott King's: 3
- FC Tevragh-Zeïne: 3
- ASC Mauritel: 2
- ASAC Concorde: 2
- ASC SNIM: 2
- ASC Sonalec: 1
- SDPA Trarza: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1976 | AS Garde Nationale | — |
| 1977 | AS Garde Nationale | — |
| 1978 | AS Garde Nationale | — |
| 1979 | AS Garde Nationale | — |
| 1981 | ASC Police | — |
| 1982 | ASC Police | — |
| 1983 | FC Ksar | — |
| 1984 | AS Garde Nationale | — |
| 1985 | FC Ksar | — |
| 1986 | ASC Police | — |
| 1987 | ASC Police | — |
| 1988 | ASC Police | ASC Air Mauritanie |
| 1990 | ASC Police | — |
| 1991 | ASC Police | Port Autonome de Nouadhibou |
| 1992 | FC Ksar | ASC Air Mauritanie |
| 1993 | FC Ksar | AS Garde Nationale |
| 1994 | AS Garde Nationale | — |
| 1995 | ASC Sonalec | — |
| 1998 | AS Garde Nationale | — |
| 1999 | SDPA Trarza | — |
| 2000 | ASC Mauritel | ASC Air Mauritanie |
| 2001 | FC Nouadhibou | — |
| 2002 | FC Nouadhibou | Nouakchott King's |
| 2003 | Nouakchott King's | ASAC Concorde |
| 2004 | FC Ksar | Nouakchott King's |
| 2005 | Nouakchott King's | Chemal FC |
| 2005/06 | ASC Mauritel | ASC Entente Sebkha |
| 2006/07 | Nouakchott King's | ASC SNIM |
| 2007/08 | ASAC Concorde | FC Ksar |
| 2009 | ASC SNIM | ASAC Concorde |
| 2010 | ASC SNIM | FC Tevragh-Zeïne |
| 2010/11 | FC Nouadhibou | FC Tevragh-Zeïne |
| 2011/12 | FC Tevragh-Zeïne | FC Nouadhibou |
| 2012/13 | FC Nouadhibou | FC Ksar |
| 2013/14 | FC Nouadhibou | ASAC Concorde |
| 2014/15 | FC Tevragh-Zeïne | ASC SNIM |
| 2015/16 | FC Tevragh-Zeïne | FC Nouadhibou |
| 2016/17 | ASAC Concorde | FC Tevragh-Zeïne |
| 2017/18 | FC Nouadhibou | ASC Kédia |
| 2018/19 | FC Nouadhibou | ASAC Concorde |
| 2019/20 | FC Nouadhibou | FC Tevragh-Zeïne |
| 2020/21 | FC Nouadhibou | FC Tevragh-Zeïne |
| 2021/22 | FC Nouadhibou | FC Tevragh-Zeïne |
| 2022/23 | FC Nouadhibou | Chemal FC |
| 2023/24 | FC Nouadhibou | AS Douanes |
| 2024/25 | FC Nouadhibou | Chemal FC |
| 2025/26 | FC Nouadhibou | FC Nzidane |

**Rebaixados marcados na classificação:** 42 em 21 edições (só onde a tabela publicada marca a queda); quem mais caiu: AS Armée Nationale (5), ASC Police (3), AS Garde Nationale (3), ASC Entente Sebkha (2), FC Inter Nouakchott (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mtn-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **maur2010 · 62:** «[annulation revoked]» → «[result reinstated]»: ASC SNIM 1-1 FC Nouadhibou (rodada 1): a anulação foi revogada ("annulation revoked"), o jogo vale (a tabela conta 22 jogos dos dois); sem a troca o leitor o lia como anulado
- **maur06 · 161:** «(Nouakchott)10» → «(Nouakchott) 10»: ASC Mauritel na tabela do grupo B da 1ª fase: o nome colado no número de jogos ("(Nouakchott)10") não era lido como linha de tabela, e a tabela se partia
- **maur04 · 18:** «24 (+18) 52 Champions (15-7-2-38-20)» → «24 15  7  2  38-20  52 Champions»: FC Ksar na tabela "on Oct 5": a campanha vem entre parênteses depois dos pontos (vitórias, empates, derrotas, gols pró e contra); vai para as colunas da tabela (sem a troca o "15-7" era lido como os gols)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 15)

- **2004 · maur04:242:** [descartado] o SNIM 0-0 Mauritel de 02/07/2004 está duas vezes na página ("Moved Matches" da rodada 16, l.242, e rodada 18, l.257): fica o da rodada 18 (MTN1-006)
- **2019/20 · maur2020:125:** [data = 2020-09-15] jogo adiado da rodada 7 ("[Sep 15]" depois dos jogos de 23 e 24/10/2019), jogado depois da parada da covid-19: 15/09/2020, como o Soccerway (MTN1-007)
- **2019/20 · maur2020:137:** [data = 2020-09-20] jogo adiado da rodada 8 ("[Sep 20]" depois dos jogos de 02 e 03/11/2019), jogado depois da parada da covid-19: 20/09/2020, como o Soccerway (MTN1-007)
- **2024/25 · maur2025:410:** [gm = 2, gv = 2, obs = RSSSF 1-1; 2-2 no ogol, no Soccerway e na tabela da Wikipédia fr] placar 2-2 (ogol, Soccerway e a tabela da Wikipédia fr 2024-2025); a RSSSF dá 1-1 (MTN1-008)
- **2009 · maur09:195:** [inverte = True] mando invertido: o Tevragh-Zeïne já era o mandante no 1º turno (18/04/2009); o Soccerway dá Chemal 1-0 Tevragh-Zeïne em 09/05/2009 (MTN1-010)
- **2017/18 · maur2018:335:** [inverte = True] mando invertido: o Concorde já era o mandante no 1º turno (20/11/2017); o Soccerway dá Chemal 1-0 Concorde em 14/04/2018 (MTN1-010)
- **2018/19 · maur2019:222:** [inverte = True] mando invertido: o Police já era o mandante no 1º turno (28/09/2018); o Soccerway dá Armée 1-2 Police em 27/01/2019 (MTN1-010)
- **2018/19 · maur2019:228:** [inverte = True] mando invertido: o King's já era o mandante no 1º turno (30/09/2018); o Soccerway dá Garde 1-1 King's em 27/01/2019 (MTN1-010)
- **2018/19 · maur2019:229:** [inverte = True] mando invertido: o Chemal já era o mandante no 1º turno (29/09/2018); o Soccerway dá Tevragh-Zeïne 2-2 Chemal em 27/01/2019 (MTN1-010)
- **2015/16 · maur2016:343:** [gm = 2, gv = 0, obs = RSSSF 2-1; 2-0 no Soccerway, no canal da federação (FFRIM TV) e no Essirage] placar 2-0 (FFRIM TV "AS POLICE 2-0 ASC KEDIA 23em journée", Essirage e Soccerway); a RSSSF dá 2-1 (MTN1-011)
- **2015/16 · maur2016:167:** [inverte = True] mando invertido: o calendário da FFRIM e o FFRIM TV dão Garde 3-0 Toujounine em 20/12/2015, como o Soccerway (MTN1-011)
- **2015/16 · maur2016:189:** [inverte = True] mando invertido: o calendário da FFRIM e o FFRIM TV dão Garde 2-1 Concorde em 03/01/2016, como o Soccerway (MTN1-011)
- **2017/18 · maur2018:208:** [inverte = True] mando invertido: o site da FFRIM e o Maurifoot dão Teïssir 2-8 Tevragh-Zeïne em 19/12/2017, como o Soccerway (MTN1-011)
- **2017/18 · maur2018:271:** [inverte = True] mando invertido: o site da FFRIM e o FFRIM TV dão Chemal (Tidjikja) 2-0 Garde em 24/02/2018, como o Soccerway (MTN1-011)
- **2017/18 · maur2018:401:** [inverte = True] mando invertido: o site da FFRIM dá Concorde 2-1 Teïssir em 10/06/2018, como o Soccerway (MTN1-011)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 9)

- **2003:** 1ª fase em dois grupos e fase final de seis clubes; muitos jogos da 1ª fase sem resultado na página ("---") e as tabelas dos grupos são de antes do fim dela (a do Delta FC fecha com os seus seis primeiros jogos, sem a vitória da rodada 13 sobre o ASC SNIM): a classificação abre com a tabela final da fase final e segue com os grupos, pelos pontos (D-02 A: os eliminados na mesma fase pelos pontos, depois saldo e gols pró; MTN1-012); rebaixados pela página ("Relegated: A: ASC Gendrim; B: ASC Armée"): só o AS Armée Nationale fica com a marca; o ASC Gendrim joga a 1ª divisão de 2004 e fica sem ela, com a nota (D-140 A; MTN1-003); o ASC Kédia não joga a 2004 (sem fonte do motivo), sem marca
- **2004:** a tabela com os números ("based on known results") é a dos resultados que a página conhece, sem alguns jogos decididos fora de campo e só com o vencedor: fica de fora da conferência (jogos incompletos)
- **2004:** o ASC Gendrim e o Terrouzi FC desistiram ("[forfeit] Relegated", sem números na tabela "on Oct 5"): entram em 13º e 14º, sem números, rebaixados (MTN1-002)
- **2019/20:** dois jogos adiados do FC Nouadhibou (rodadas 7 e 8) foram jogados em setembro de 2020, depois da parada da covid-19: as datas vão pelo CORRIGE (MTN1-007)
- **2020/21:** o FC Sahel (8º) foi excluído ou desistiu ("AS Garde Nationale apparently remained at the top level due to the exclusion or withdrawal of FC Sahel"): rebaixado, fora de campo; o AS Garde Nationale (13º) ficou na 1ª divisão (MTN1-002)
- **2024/25:** FC Nzidane x AS Pompiers (rodada 27): 2-2, como o ogol, o Soccerway e a tabela da Wikipédia fr (a RSSSF dá 1-1); a classificação fica com os números dos jogos nesses dois clubes, um gol a mais para cada um que a tabela da RSSSF (Pompiers 31-30, Nzidane 31-42; pontos e posições iguais) (MTN1-008)
- **2025/26:** Kaédi FC 1-0 Nouakchott King's (rodada 13): RSSSF e ogol 1-0; o Soccerway e a tabela da Wikipédia fr dão 0-0: fica o da RSSSF, com a nota no jogo, até uma 5ª fonte (MTN1-009)
- **2005:** ASAC Concorde: 1 gol sofrido a mais nos jogos que na tabela ("Table (w/o some goals)": a página avisa que faltam gols); sem terceira fonte
- **2005/06:** ASAC Concorde: 2 gols marcados a menos nos jogos que na tabela da 1ª fase ("Tables (w/o some goals)"; alguns jogos só com o vencedor); sem terceira fonte

### Identidade dos clubes

Regras em `coleta/mtn-1/clubes_mtn.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Mauritânia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome atual ou o mais usado pela RSSSF recente ("FC Nouadhibou", "ASC SNIM", "ASAC Concorde");
- as páginas abreviam os nomes nas rodadas ("Garde", "Armée", "Police", "Ksar", "King s", "Nouadhibou"): cada grafia na
  regra do clube; "Trarza" sozinho é o Trarza da 1ª divisão do ano (FC Trarza até 2009, FC Trarza Nadi Sporting, que se
  chamava FC Legwareb-Trarza, de 2011/12 a 2013/14);
- o mesmo clube com outro nome é um só (decisão D-29 a), pelas notas das páginas da RSSSF:
  ASC SNIM = CF Cansado ("ASC SNIM were renamed CF Cansado", 2010; a lista: "CF Cansado (includes ASC SNIM)"; de 2014/15
  em diante, ASC SNIM de novo) = Port de la SNIM de l'Armée (1991 a 1993: o vencedor da copa de 1992, que a página de 2000
  chama de "ASC SNIM (winners 1992)");
  FC Tevragh-Zeïne = FC Khaïry ("FC Khaïry were renamed ASC Tevragh Zeïna in January 2009");
  Chemal FC = ASC Tidjikja = FC Tidjikja Sabkha = El Ahmedi ("ASC Tidjikja older name: ASC El Ahmedi"; "ASC Tidjikja were
  renamed Chemal FC", 2022/23);
  Nouakchott King's = ASC Zem-Zem = NASR Zem Zem = NASR de Sebkha ("ASC Zem-Zem older name: ASC NASR de Sebkha"; "ASC
  Zem-Zem changed name to Nouakchott King's", 2016/17);
  FC Ksar = ACS Ksar = ASC Sonader Ksar ("ACS Ksar were renamed FC Ksar", 2023/24; a lista: "ACS Ksar (includes ASC Sonader
  Ksar)");
  ASC Police = ASC Corpus Police (o nome da RSSSF de 2011/12 a 2022/23; a mesma polícia de Nouakchott, "Police" nas
  rodadas); AS Armée Nationale = ASC Armée = AS Forces Armées (ASFA, 1988 a 1991: os 10 clubes de 1991 e de 1992 são os
  mesmos, com a ASFA no lugar do ASC Armée); Trarza AC Médine = FC Médine Trarza (o ogol: "Médine Trarza", 2019 a 2023);
  ASC Gendrim = AS Gendarmerie ("ASC Gendrim is Gendarmerie team", 2004; as rodadas de 2002 usam os dois nomes; MTN1-004);
  FC Trarza Nadi Sporting = FC Legwareb-Trarza ("Le FC Legwareb-Trarza change de nom durant l'intersaison et devient le
  Nadi Sporting Trarza", Wikipédia fr 2013-2014; MTN1-005);
- os dois clubes do Sudão de 2024/25 (convidados) levam o nome que já têm no banco (sdn-1): "Al-Hilal de Omdurman" e
  "Al-Merreikh" (PAIS: SDN);
- ficaram separados (sem fonte que os junte): SDPA Trarza (campeão de 1999), FC Trarza (2006/07 a 2009), FC Trarza
  Nadi Sporting e Trarza AC Médine (todos de Rosso); Amicale Douanes (1988) e AS Douanes (2021 em diante); Ittihad Assaba
  (Kiffa) e ASC Itihad de Sélibaby; Port Autonome de Nouadhibou e FC Nouadhibou. Decisão do Guilherme D-148 A (MTN1-D2,
  MTN1-019): separados, até uma fonte que diga "mudou de nome", nestes quatro pares:
  - FC Trarza (2006/07 a 2009; caiu em 2009) x FC Trarza Nadi Sporting (o FC Legwareb-Trarza subiu em 2011, "Promu de
    D2"): o Soccerway usa o mesmo clube (id QaV9tzgs) para o FC Trarza de 2009 e o de 2011-2012, mas confunde clubes
    nesta liga (chama o Zem Zem de "Teyarett" em 2011-2012);
  - Trarza AC Médine (subiu em 2019 como "ASC Médine (Rosso)") x FC Trarza Nadi Sporting: a Wikipédia en liga o "ASC
    Médine Trarza" a um esboço confuso ("ASC Trarza Nadi Sporting");
  - ADK Moderne (Kaédi; caiu em 2015) x Kaédi FC (subiu em 2017 como campeão da 2ª divisão): o Soccerway usa o mesmo
    clube ("Kaedi", id ETK1WIMp);
  - Amicale Douanes (1988; "AS Amical Douanes" de 1998 a 2000) x AS Douanes (2021/22 em diante): só o nome.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a fase por regiões de 1973/74 a 1975 (campeão desconhecido; talvez seleções regionais), os anos sem campeonato (1980, 1989, 1996, 1997), a 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.
- **Edições sem jogos** (20): 1976, 1977, 1978, 1979, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1990, 1991, 1992, 1993, 1994, 1995, 1998, 1999.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1976 a 1999: quase só o campeão (a RSSSF não tem página de 1976 a 1987, 1994 e 1995; 1988 e 1992 só com a tabela final e os pontos, 1991 e 1993 só com a ordem do topo, 1990, 1998 e 1999 só com os clubes). Fonte que resolveria: o arquivo da FFRIM ou a imprensa de Nouakchott (Horizons, Chaab).
- 2000 a 2004: jogos incompletos (2000 só a fase final, 2001 seis rodadas, 2002 algumas rodadas, 2003 e 2004 muitos jogos sem resultado); 2001 só o campeão; 2000, 2002 e 2004 com a classificação incompleta.
- Divergências que ficam (sem terceira fonte; tabelas sem alguns gols, a página avisa): 2005 ASAC Concorde (1 gol), 2005/06 ASAC Concorde (2 gols).
- 2024/25: o Al-Hilal de Omdurman e o Al-Merreikh (Sudão) jogaram como convidados, fora da disputa do título; o Al-Hilal terminou em 1º e o campeão é o FC Nouadhibou, 2º (decisão do Guilherme, 16/12, opção A); os dois são os clubes da sdn-1. Artilheiros só nas 8 temporadas com duas fontes (COD1-009); autores dos gols quase nenhum; cartões, nenhum.
- Identidade a conferir: ASC SNIM = CF Cansado; FC Tevragh-Zeïne = FC Khaïry; Chemal FC = ASC Tidjikja = El Ahmedi; Nouakchott King's = ASC Zem-Zem = NASR de Sebkha; FC Ksar = ACS Ksar; ASC Police = ASC Corpus Police; AS Armée Nationale = AS Forces Armées (ASFA); separados: os cinco Trarza de Rosso (SDPA, FC Trarza, Legwareb, Nadi Sporting, Médine), Amicale Douanes e AS Douanes, Ittihad Assaba e ASC Itihad de Sélibaby.
- Revisão de 24/12 (MTN1-001 a 022): feita. MTN1-011 (diferenças com o Soccerway) pela 3ª fonte em 25/12 (calendário da FFRIM no Internet Archive e no ffrim.org, FFRIM TV, Essirage, Maurifoot): 2015/16 Police 2-0 Kédia (a tabela da RSSSF conta 2-1) e 5 mandos pelo Soccerway; a RSSSF certa nos outros 4 placares e em 3 mandos; sem fonte: 2015/16 Ksar x Police (2-1 no FFRIM TV, 2-0 no Essirage), os outros mandos e as datas. Ficam com nota: o 1-0 da RSSSF do MTN1-009 (falta outra fonte) e os 2 jogos de 2019/20 do MTN1-010 com o mando provavelmente invertido. 2024/25: a tabela publicada diverge no AS Pompiers e no FC Nzidane (2-2 de três fontes contra o 1-1 da RSSSF), explicado no relatório.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/mtn-1.md`):

- MTN1-001 (alta) B classificação — 2005: maur05 l.24 e l.394: " 7. ASC Mauritel Mobile FC (Nouakchott)19  7 10  2 21-13 31" (o nome colado no número de jogos, como na de 2005/06, que a coleta consertou só em maur06 l.161). Única linha assim nas páginas da 1ª di
- MTN1-002 (alta) B rebaixados (LBY1-001) — 2004; 2020/21; 2001; 2005/06: maur04 l.31-32 e l.372-373: "-. ASC Gendrim (Nouakchott) [forfeit] Relegated / -. Terrouzi FC (Rosso) [forfeit] Relegated" e l.34 "Terrouzi (and Gendrim also) withdrew from the league"; a tabela "based on known results" 
- MTN1-003 (alta) B rebaixados (LBY1-002) — 2003: maur03 l.283-285: "Relegated: A: ASC Gendrim (Nouakchott); B: ASC Armée (Nouakchott)" (a tabela do grupo A é de antes do fim da 1ª fase: o lanterna é o Delta FC, l.32); maur04 l.31 e l.354: o Gendrim está na tabela da 1ª
- MTN1-004 (media) E clubes (D-29 a) — 2002: maur04 l.38: "ASC Gendrim is Gendarmerie team"; maur02 l.97-98: "The league, which groups 10 sides"; maur02 l.27 "10. ASC Gendrim (Nouakchott)" (tabela da rodada 3) e l.48, 65, 80 "10. AS Gendarmerie" (rodadas 21, 25 e 2
- MTN1-005 (media) E clubes (D-29 a) — 2011/12; 2012/13; 2013/14: Wikipédia fr 2013-2014, lista de participantes (o wikitexto está no próprio cache da coleta, data/coleta/mtn-1/wikipedia/fr_2013-14.txt l.43): "Nadi Sporting Trarza<ref>Le FC Legwareb-Trarza change de nom durant l'inters
- MTN1-006 (media) C jogos — 2004: maur04 l.240-242: "Moved Matches [Jul 2] ... SNIM 0-0 Mauritel" e l.255-257: "Round 18 [Jul 2] SNIM 0-0 Mauritel": o mesmo jogo listado duas vezes (varredura: "jogo repetido (mesma data)") | SUGESTÃO: um jogo só (o da ro
- MTN1-007 (media) C datas (ano) — 2019/20: maur2020 l.115-125 e l.127-137: "Round 7 [Oct 23] ... [Sep 15] JAHE El Mina 1-2 FC Nouadhibou" e "Round 8 [Nov 2] ... [Sep 20] FC Sahel 0-2 FC Nouadhibou" (jogos adiados do FC Nouadhibou, jogados depois da parada da COVI
- MTN1-008 (media) C placar — 2024/25: ogol 2-2 (a coleta anotou: "placar diferente no ogol"), Soccerway 2-2 (2024-2025, Round 27) e a tabela da Wikipédia fr 2024-2025 (AS Pompiers 31-30, FC Nzidane 31-42: um gol a mais para cada um que a RSSSF, 30-29 e 30-41
- MTN1-009 (media) C placar — 2025/26: RSSSF e ogol 1-0; Soccerway 0-0 (2025-2026, Round 13) e a tabela da Wikipédia fr 2025-2026 (Kaédi 6-7-13 24-37 25 pts em 12º; King's 8-10-8 37-34 34), que só fecha com 0-0. Duas fontes contra duas | SUGESTÃO: como está (
- MTN1-010 (baixa) C mando — 2009; 2017/18; 2018/19; 2019/20: Soccerway (2º turno): 2009-05-09 Chemal 1-0 Tevragh-Zeïne; 2018-04-14 Chemal 1-0 Concorde; 2019-01-27 Armée 1-2 Police, Tevragh-Zeïne 2-2 Chemal e Garde 1-1 King's (o mando do 2º jogo é o contrário do 1º). Em 2019/20 o S
- MTN1-011 (baixa) C jogos (Soccerway) — 2007/08 a 2025/26: Soccerway: 1.959 jogos do fim de cada temporada (2007/08, 2009, 2010, 2010/11 a 2025/26), 1.956 casados, 1.947 placares iguais, 1.869 datas iguais (revisao/MTN1/sw_x_pacote.txt). Soccerway 4-0, 3-0, 1-4, 2-0 e 2-1; as ta
- MTN1-012 (baixa) B ordem dos eliminados (CIV1-019) — 2003; 2005/06: D-02 A: "depois os eliminados por fase alcançada e, dentro da mesma fase, pelos pontos da campanha toda"; tabelas maur03 l.23-43 e maur06 l.147-167. Herdado (CIV1-019) | SUGESTÃO: 2003: 7 Entente 15, 8 Garde 15, 9 Kédia 
- MTN1-013 (baixa) D autores (GUI1-007) — 2005/06: maur06 l.117-119: "El Ahmedi 1-0 Ksar" e, na linha seguinte, "[tba]" (cabeçalho de data do jogo de baixo, "Armée --- Entente"), lido como autor. Herdado: é o GUI1-007 | SUGESTÃO: sem autor; fonte: https://www.rsssf.org/t
- MTN1-014 (baixa) C resultado especial (CIV1-014) — 2003 a 2006/07: as páginas dizem só quem ganhou ("w-l [bt]", "l-w [lt]"), não W.O. Herdado: é o CIV1-014 (GUI1-011) | SUGESTÃO: o resultado especial "vencedor sem placar" que sair do conserto do CIV1-014; fonte: https://www.rsssf.org/ta
- MTN1-015 (baixa) A edições (números) — 1976-1999; 2000; 2001; 2002; 2004: maur99 l.13-26 (campeão e 10 "other top level clubs"); maur02 l.97 "groups 10 sides"; maur04 l.31-32. Mesmo caso do ZAM1-023 / GUI1-014 | SUGESTÃO: num_clubes pela página (1990, 1998, 1999, 2000 4, 2001 9, 2002 10, 2004 
- MTN1-016 (baixa) D artilheiros — 2003: maur03 l.277: "Top scorer (first stage): Bayla Diallo (ASC Ksar) 18 goals" (só a 1ª fase; a fase final teve mais 10 jogos); a Wikipédia en dá 18 sem dizer. Os outros 8 artilheiros conferem nas duas fontes (D-75) | SUGEST
- MTN1-017 (baixa) A notas das edições — 2005/06; 2010/11; 2015/16: maur06 l.16: "NB: ASC Air Mauritanie (Nouakchott) and FC Nouadhibou withdrew."; maur2011 l.37-38: "NB: ASC Nasr, ASC Mauritel and ACAS de Teyarett excluded for failing to comply with regulations"; maur2016 l.65: "NB: FC 
- MTN1-018 (baixa) E clubes (cidade) — : maur2019 l.567: "1.FC Sahel (Nouadhibou) ... Promoted"; maur07 l.26: "AMSME d El Mina (Sebkha) [promoted last season]" (El Mina, Nouakchott) | SUGESTÃO: FC Sahel: Nouadhibou (Dakhlet Nouadhibou); AMSME: Nouakchott; fonte
- MTN1-019 (baixa) E clubes (identidade) — 2006/07-2009; 2011/12; 2013/14-2014/15; 2017/18-2025/26; 2019/20-2022/23; 1988; 2021/22-2025/26: pistas, sem fonte que diga "mudou de nome": o Soccerway usa o mesmo clube para FC Trarza 2009 e 2011-2012 (id QaV9tzgs) e para ADK Moderne e Kaédi FC (id ETK1WIMp, "Kaedi", 2013-2014 a 2025-2026); a Wikipédia en 2022-23 
- MTN1-022 (baixa) A edições (convidados) — 2024/25: não há registro em docs/revisao/decisoes-guilherme.md nem em docs/coleta/pedidos-africa.md (só no COMECE-AQUI da coleta e na ficha) | SUGESTÃO: pergunta MTN1-D1 (recomendação A: confirmar como está); fonte: https://www.r

## 10. Arquivos e comandos

Código em `coleta/mtn-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição da 1ª divisão da Mauritânia no ogol ("Super D1") para data/coleta/mtn-1/ogol/<id>.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da Mauritânia para data/coleta/mtn-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Mauritânia, em inglês ("Super D1") e em francês |
| `clubes_mtn.py` | Identidade dos clubes da Mauritânia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional da Mauritânia (mtn-1): de 1976 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão da Mauritânia, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da Mauritânia e grava o pacote em data/coleta/mtn-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/mtn-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/mtn-1/wikipedia/en_<temporada>.txt; sem ele, o |

- Fontes baixadas: `data/coleta/mtn-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/mtn-1/pacote/`; relatório: `docs/coleta/mtn-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/mtn-1/baixar_ogol.py
python coleta/mtn-1/baixar_rsssf.py
python coleta/mtn-1/baixar_wikipedia.py
python coleta/mtn-1/importar.py
python coleta/mtn-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py mtn-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

