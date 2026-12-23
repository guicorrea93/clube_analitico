# Campeonato Equato-Guineense (`eqg-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/eqg-1/pacote/`, do código `coleta/eqg-1/` e do relatório `docs/coleta/eqg-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 44, de 1979 a 2026; 23 sem jogos.
- **Jogos:** 1529 (1473 com placar); **gols:** 3807; **gols com autor:** 3 (0%); **cartões:** 0.
- **Clubes:** 74; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 44 edições; **tabelas publicadas guardadas para conferência:** 275 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional da Guiné Equatorial (Primera División, Liga Profesional, Liga Nacional de Fútbol SEGESA, LIFGE) de 1979 a 2026, como a lista de campeões da RSSSF: 44 edições, 43 com campeão e a 2019/20 sem (abandonada pela Covid-19). A era colonial (até 1978), 1993 a 1995 (campeão desconhecido) e 2020/21 (não disputada) ficam de fora. De 2000 em diante, a 1ª fase em dois grupos regionais (Continental e Insular) e a Liguilla Nacional; até 2012 quase só o campeão e poucos jogos.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Guiné Equatorial (eqg-1): de 1979 a 2026, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): a Primera División desde 1979 (o primeiro ano em que as ligas de europeus e de
locais foram unidas), como a lista da RSSSF (tablese/eqguineachamp.html) e as Wikipédias en, fr, pt e es: 44 edições,
43 com campeão e a 2019/20 sem (abandonada pela Covid-19, entra com as tabelas e os jogos da interrupção).
Decisões do Guilherme (23/12, opção A em todas):
- de 2000 em diante entram as duas fases como fases da mesma edição: os grupos regionais da 1ª fase (Região Continental
  e Região Insular) e a "Liguilla Nacional" (em 2015/16, também o "Top 4" regional e a semifinal e a final nacionais);
- a era colonial (1948/49 a 1978: ligas separadas de europeus e de locais) fica de fora;
- 1993, 1994 e 1995 (campeão "not known" em todas as fontes, sem nenhum dado) ficam de fora;
- 2019/20 entra sem campeão, com as duas tabelas regionais da interrupção;
- 1990 entra com a tabela da Região Insular como classificação incompleta; 1987 só com o campeão (a tabela continental
  da página vai na observação);
- 1997: o campeão é o Deportivo Mongomo (com a nota da RSSSF sobre as outras fontes);
- os rótulos são os da RSSSF ("2016/17", "2017/18", "2023", "2026").
Fora também: a 2020/21 (não disputada: "Feguifut decided not to play the league this season"), a 2026/27 (em curso;
sem página na RSSSF), as copas, a supercopa, os troféus, a 2ª e a 3ª divisões e os play-offs de acesso entre o último da
1ª divisão e os da 2ª (2015 e 2015/16).

Temporadas: ano civil de 1979 a 2015; duas metades de 2015/16 a 2021/22 (a 2018/19 e a 2019/20 jogadas inteiras no
ano de fim: "only started in Jan 2019"); ano civil em "2023"; duas metades em 2023/24 e 2024/25; ano civil em "2026"
(no papel a 2025/26, começou em 21/02/2026).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (eqguinea79, 87, 90, eqguineacup97, 98, 99, eqguinea00
a 09, eqguinea2010 a eqguinea2026; a de 2015/16 é a eqguinea2016, a de 2016/17 a eqguinea2017 e assim por diante, a de
2021/22 a eqguinea2022). trechos: [(página, linha inicial, linha final)], na ordem das fases; linha inicial 0: logo depois
do título da 1ª divisão; linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Liga Guiné Equatorial") só
tem os jogos das liguillas de 2018/19, 2021/22 e 2023: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 44, de 1979 a 2026, como a lista de campeões da RSSSF (`eqguineachamp.html`): 43 com campeão e a 2019/20 sem (abandonada pela Covid-19). Temporadas: ano civil de 1979 a 2015, duas metades de 2015/16 a 2021/22, "2023" em ano civil, 2023/24 e 2024/25 em duas metades e "2026" em ano civil (no papel a 2025/26). Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1979 a 2012 quase só o campeão, às vezes o vice, uma tabela parcial ou alguns jogos; de 2013 em diante os grupos regionais e a liguilla, com os jogos completos ou quase em 2015 a 2016/17, 2019/20, 2021/22 e de 2023 a 2024/25); ogol (Liga Guiné Equatorial: só os jogos das liguillas de 2018/19, 2021/22 e 2023, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; não há artigos de temporada).

**Clubes:** o nome mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas. Regras em `coleta/eqg-1/clubes_eqg.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos): a da liguilla dá as primeiras posições e as dos grupos regionais o resto. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp". Nas edições incompletas, a coluna do vice fica vazia quando a página não dá o vice nem a tabela final da fase decisiva.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 6.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2016/17.
- **Edições sem tabela para conferir** (37): 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2017/18, 2018/19, 2023, 2026.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 7 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 10 | 29 | 14% | 0% | 76% | 0% | 0% | 0% | 2% | 0.0 |
| 2010s | 11 | 619 | 94% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 881 | 96% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1979 a 1989: 1 clubes
- 1990: 12 clubes
- 1991 a 1997: 1 clubes
- 1998 a 1999: 2 clubes
- 2000: 8 clubes
- 2001: 4 clubes
- 2002: 6 clubes
- 2003: 12 clubes
- 2004: 3 clubes
- 2005: 6 clubes
- 2006: 1 clubes
- 2007: 7 clubes
- 2008: 3 clubes
- 2009: 1 clubes
- 2010 a 2011: 10 clubes
- 2012: 16 clubes
- 2013: 20 clubes
- 2014: 24 clubes
- 2015 a 2015/16: 12 clubes
- 2016/17: 22 clubes
- 2017/18: 23 clubes
- 2018/19 a 2021/22: 24 clubes
- 2023: 16 clubes
- 2023/24: 20 clubes
- 2024/25 a 2026: 24 clubes

**Pontos por vitória:**

- 1979 a 1989: 3
- 1990: 2
- 1991 a 2026: 3

**Nome oficial:**

- 1979 a 2004: Primera División
- 2005 a 2010: Primera División de Honor
- 2011 a 2013: Liga Profesional
- 2014 a 2023/24: Liga Nacional de Fútbol SEGESA
- 2024/25 a 2026: Liga de Fútbol de Guinea Ecuatorial (LIFGE)

**Formato** (fases na ordem, do edicoes.csv):

- 1979 a 1989: sem jogos (só o campeão)
- 1990: sem jogos (só a classificação incompleta)
- 1991 a 1997: sem jogos (só o campeão)
- 1998 a 1999: sem jogos (só o campeão e o vice)
- 2000: jogos incompletos (só os resultados que a página traz)
- 2001 a 2002: sem jogos (só a classificação incompleta)
- 2003 a 2005: jogos incompletos (só os resultados que a página traz)
- 2006: sem jogos (só o campeão)
- 2007 a 2008: jogos incompletos (só os resultados que a página traz)
- 2009: sem jogos (só o campeão)
- 2010 a 2014: jogos incompletos (só os resultados que a página traz)
- 2015: 2 grupos + fase final
- 2015/16: 2 grupos + mata-mata
- 2016/17: 2 grupos + fase final
- 2017/18: sem jogos (só a tabela final)
- 2018/19: jogos incompletos (só os da Liguilla Nacional; da 1ª fase, a página só traz as tabelas finais das duas regiões)
- 2019/20: temporada não terminada
- 2021/22: 2 grupos + fase final
- 2023: jogos incompletos (a 1ª fase da Região Continental tem só parte dos jogos; a Liguilla Nacional está completa, com dois jogos do ogol)
- 2023/24 a 2024/25: 2 grupos + fase final
- 2026: jogos incompletos (só os da Liguilla Nacional; da 1ª fase, a página só traz as tabelas finais das duas regiões)

**Fases e grupos de cada edição com mais de uma fase:**

- 2005: Primeira fase (liga); Fase final (liga)
- 2007: Primeira fase (liga); Fase final (liga)
- 2010: Primeira fase (liga); Fase final (liga)
- 2013: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2014: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2015: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2015/16: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016/17: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2021/22: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2023: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2023/24: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2024/25: Primeira fase (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 20 edições
- RSSSF: 17 edições
- calculada com os jogos que a página traz: 6 edições
- calculada: 1 edições

**Observações das edições:**

- 1987: a página só traz o campeão (Elá Nguema, pela lista) e o topo de uma tabela que "provavelmente é só a da liga continental": 1. Unión Vesper, 2. Juvenil Reyes, 3. Dragons Mongomo
- 1990: a classificação é a tabela final da Região Insular, só com os jogos e os pontos ("5 more points than warranted by 2-1-0 points system"); a página não tem dado da Região Continental
- 1997: a página dá o Deportivo Mongomo campeão, com a nota "other sources have Elá Nguema with Atlético Malabo as runners-up"; o ogol e as quatro Wikipédias também dão o Deportivo Mongomo
- 2000: a página só traz as duas primeiras rodadas da Liguilla Nacional (8 jogos), os classificados de cada região e o campeão; o vice é dado como "Mangomeyen (Dvo Mongomo?)", sem certeza, e fica de fora
- 2001: a liguilla teve só 4 clubes ("Sony (Elá Nguema) however insisted only 4 teams should be admitted"); o Café Bank Sportif desistiu depois de um jogo com o Akonanguí; a classificação é a ordem final da página, sem números
- 2002: a classificação é a tabela final da liguilla, sem os gols; as campanhas do Deportivo Mongomo e do Racing de Micomeseng são "inferred from assumed format" (não confirmadas)
- 2003: a página só traz alguns jogos da 1ª fase, a ordem final de cada região (Insular: Atlético Malabo, Sony de Elá Nguema, Renacimiento, Rayo Lasser, Deportivo UNGE; Continental: Deportivo Mongomo, Unión Vesper, Estrella de Añisok, Racing de Micomeseng, Real Boncoro de Kogo) e o campeão do play-off nacional, sem os jogos dele
- 2004: a classificação é o topo da tabela final do play-off nacional (Renacimiento 15 pontos em 9 jogos, Sony de Elá Nguema 11, Akonanguí 10); o Deportivo Mongomo abandonou depois das rodadas de Bata
- 2005: a página só traz alguns jogos da 1ª fase e o jogo da rodada final (Renacimiento 1-0 Akonanguí), sem dizer se ela era um jogo só ou a última rodada de um grupo
- 2007: a página só traz alguns jogos, o topo das tabelas das regiões em junho (Continental: Akonanguí e Real Sanidad classificados; Insular: Renacimiento e Atlético Malabo) e um jogo da fase final
- 2008: a página só traz um jogo e o topo de uma tabela de novembro (Renacimiento, Akonanguí e Sony de Elá Nguema), com a nota "Akonanguí apparently won championship"
- 2010: a classificação é a tabela do play-off nacional depois de 2 das 3 rodadas (a 3ª não tem resultado na página), com o Deportivo Mongomo campeão; da 1ª fase, só alguns jogos da Região Insular
- 2011: a página só traz uma rodada e o campeão: "Top Final table: 1.Sony de Ela Nguema 22 11 9 2 42 Champions"
- 2012: liga única de 16 clubes; a página só traz parte dos jogos e o topo de algumas tabelas (no fim: Sony de Elá Nguema 72 pontos, campeão; The Panther 3º com 51; Dragón 15º com 14); The Panther e Dragón foram excluídos e rebaixados em 02/10
- 2013: a liguilla tem 14 dos 16 jogos (os dois da última rodada que faltam não têm resultado na página); da 1ª fase, só as duas primeiras rodadas das duas regiões e os jogos do Leones Vegetarianos na Insular
- 2014: a página só traz parte dos jogos da 1ª fase e as três primeiras rodadas da liguilla e um jogo da 4ª (a tabela da liguilla, sem os gols da 2ª rodada e com o Sony de Elá Nguema campeão, para antes do fim)
- 2017/18: a página só traz as tabelas "reportadas" das duas regiões em 05/08 (não as finais) e os dois primeiros da liguilla (Leones Vegetarianos e Deportivo Unidad)
- 2018/19: temporada 2018/19 no papel, mas jogada toda em 2019 ("only started in Jan 2019")
- 2019/20: temporada abandonada pela Covid-19 (suspensa em 16/03/2020 e abandonada em 08/06/2020) depois de 11 rodadas da 1ª fase; a Liguilla Nacional não foi jogada e não houve campeão
- 2024/25: o Atlético Semu (Insular) e o Estrella de Futuro (Continental) desistiram ("apparently withdrew") e não têm jogo nem linha na tabela; o Inter Litoral perdeu 3 pontos e foi expulso depois da temporada ("Expelled")
- 2026: no papel a 2025/26, mas começou só em 21/02/2026 ("Nominally the 2025/26 season"); a Wikipédia em espanhol dá o The Panther campeão no quadro do topo, sem fonte (ele foi o vice da copa de 2026)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Sony de Elá Nguema: 16
- Deportivo Mongomo: 5
- Akonanguí FC: 5
- Renacimiento FC: 4
- Atlético Malabo: 3
- Dragón FC de Bata: 2
- Leones Vegetarianos: 2
- Real Rebola: 1
- Café Bank Sportif: 1
- Racing de Micomeseng: 1
- Cano Sport Academy: 1
- Fundación Bata: 1
- 15 de Agosto (Akonibe): 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1979 | Real Rebola | — |
| 1980 | Deportivo Mongomo | — |
| 1981 | Atlético Malabo | — |
| 1982 | Atlético Malabo | — |
| 1983 | Dragón FC de Bata | — |
| 1984 | Sony de Elá Nguema | — |
| 1985 | Sony de Elá Nguema | — |
| 1986 | Sony de Elá Nguema | — |
| 1987 | Sony de Elá Nguema | — |
| 1988 | Sony de Elá Nguema | — |
| 1989 | Sony de Elá Nguema | — |
| 1990 | Sony de Elá Nguema | — |
| 1991 | Sony de Elá Nguema | — |
| 1992 | Akonanguí FC | — |
| 1996 | Café Bank Sportif | — |
| 1997 | Deportivo Mongomo | — |
| 1998 | Sony de Elá Nguema | Café Bank Sportif |
| 1999 | Akonanguí FC | Sony de Elá Nguema |
| 2000 | Sony de Elá Nguema | — |
| 2001 | Akonanguí FC | Deportivo Mongomo |
| 2002 | Sony de Elá Nguema | Renacimiento FC |
| 2003 | Atlético Malabo | — |
| 2004 | Renacimiento FC | Sony de Elá Nguema |
| 2005 | Renacimiento FC | — |
| 2006 | Renacimiento FC | — |
| 2007 | Renacimiento FC | — |
| 2008 | Akonanguí FC | — |
| 2009 | Sony de Elá Nguema | — |
| 2010 | Deportivo Mongomo | — |
| 2011 | Sony de Elá Nguema | — |
| 2012 | Sony de Elá Nguema | — |
| 2013 | Akonanguí FC | — |
| 2014 | Sony de Elá Nguema | — |
| 2015 | Racing de Micomeseng | Sony de Elá Nguema |
| 2015/16 | Sony de Elá Nguema | Leones Vegetarianos |
| 2016/17 | Leones Vegetarianos | — |
| 2017/18 | Leones Vegetarianos | Deportivo Unidad (Malabo) |
| 2018/19 | Cano Sport Academy | Leones Vegetarianos |
| 2019/20 | — | — |
| 2021/22 | Deportivo Mongomo | Futuro Kings |
| 2023 | Dragón FC de Bata | Deportivo Unidad (Malabo) |
| 2023/24 | Deportivo Mongomo | 15 de Agosto (Akonibe) |
| 2024/25 | Fundación Bata | Malabo United |
| 2026 | 15 de Agosto (Akonibe) | Leones Vegetarianos |

**Rebaixados marcados na classificação:** 50 em 10 edições (só onde a tabela publicada marca a queda); quem mais caiu: San Pablo de Nsork (4), The Panther (Luba) (3), Dragón FC de Bata (3), San Kuma Sport (2), Real Rebola (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2021/22: Ceiba FC (Guiné Equatorial) -3
- 2024/25: Inter Litoral (Guiné Equatorial) -3
- 2026: Deportivo Evinayong -3
- 2026: Akurenam FC -3
- 2026: EDSA -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/eqg-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **eqguinea2010 · 41:** «Sony de  Elá Nguema» → «Sony de Elá Nguema»: espaço duplo no meio do nome do visitante

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2003 · eqguinea03:24:** [descartado] a página não sabe quem foi o adversário do Real Boncoro de Kogo ("Akonanguí FC (or Nato de Akurema?)"): fica de fora

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 2)

- **2023:** Deportivo Mongomo 0-0 Fundación Bata (Fase final, ogol:9975461) jogo do ogol (a RSSSF deixa o jogo da 5ª rodada sem resultado)
- **2023:** Deportivo Unidad 0-0 Leones Vegetarianos (Fase final, ogol:9975462) jogo do ogol (a RSSSF deixa o jogo da 5ª rodada sem resultado)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 9)

- **2000 · eqguinea00:51:** tabela da liguilla depois da 2ª rodada: não é a final
- **2012 · eqguinea2012:76:** tabela depois da 3ª rodada (de 30): não é a final
- **2013 · eqguinea2013:93:** tabela da Região Continental depois da 2ª rodada (de 9): não é a final
- **2013 · eqguinea2013:108:** tabela da Região Insular depois da 2ª rodada (de 9): não é a final
- **2016/17 · eqguinea2017:436:** tabela da liguilla depois da 1ª rodada, com os pontos da 1ª fase somados ("point totals first stage carried over"): não é a final
- **2016/17 · eqguinea2017:472:** tabela da liguilla "based on known results" (11 dos 18 jogos), com os pontos da 1ª fase somados: não é a final
- **2016/17 · eqguinea2017:483:** "Top Final Table" da liguilla, só com o campeão e com os pontos da 1ª fase somados (44): não fecha com os jogos da liguilla
- **2023 · eqguinea2023:246:** tabela da Região Continental depois da 7ª rodada (de 14): não é a final
- **2023 · eqguinea2023:333:** tabela da liguilla depois da 4ª rodada (de 5): não é a final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 4)

- **2014:** A página dá o artilheiro ("Topscorer: 14 Marc Kawale (Sony de Ela Nguema)"), mas não há segunda fonte: fica fora do pacote (só artilheiros com duas fontes).
- **2016/17:** Divergência que fica (sem terceira fonte): Racing de Micomeseng x Real Bumudi, da 3ª rodada ("[later]", sem data), está 0-1 na página; a tabela da Região Continental fecha com o placar invertido (1-0 para o Racing).
- **2016/17:** A liguilla só tem 11 dos 18 jogos e a página não dá a classificação final (só o campeão, Leones Vegetarianos, com 44 pontos somados aos da 1ª fase): a ordem do 2º ao 6º sai das tabelas da 1ª fase e o vice fica vazio.
- **2023:** A ordem da liguilla sai dos 15 jogos (13 da RSSSF e 2 do ogol): Dragón 11 pontos, Deportivo Unidad 8, Cano Sport Academy 7, Leones Vegetarianos 6, Deportivo Mongomo 4 e Fundación Bata 2 (ORDEM_FINAL).

### Identidade dos clubes

Regras em `coleta/eqg-1/clubes_eqg.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Guiné Equatorial: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o mais usado pela RSSSF recente ("Sony de Elá Nguema", "Leones Vegetarianos", "Deportivo
  Mongomo"). Os nomes genéricos (Real..., Deportivo..., Estrella..., Inter..., Santa..., datas) levam a cidade que a
  RSSSF dá ("Dragón FC de Bata", "The Panther (Luba)", "Real Castel (Mongomo)", "15 de Agosto (Akonibe)") ou, sem
  cidade na fonte, o país ("Santa Rosa (Guiné Equatorial)", "Real Sociedad (Guiné Equatorial)"), para não confundir com
  clubes de outros países.
- Cidade (CLUBES) só quando a RSSSF a dá; sem ela, vazia. O Akonanguí fica sem cidade: a lista de campeões dá Malabo, a
  página de 2008 dá Bata e a de 2018/19 dá Ebebiyin. O Racing de Micomeseng fica em Bata, como na lista.
- Os que mudaram de nome são um só, pelas notas das páginas da RSSSF e pelo escopo aprovado em 23/12/2026:
  Sony de Elá Nguema = CD Elá Nguema (a lista de campeões) = Deportivo Elá Nguema (a tabela de 1990, com o campeão em
  1º); Leones Vegetarianos = Vegetarianos FC; 15 de Agosto = Quince de Agosto (Akonibe); Diablo Rojo de Niefang = UD
  Estrella Roja ("after the season, UD Estrella Roja changed name to Diablo Rojo de Niefang", 2023/24); Futuro Kings =
  Estrellas del Futuro ("Estrellas del Futuro were renamed Futuro Kings after a merger with basketball club Malabo Kings
  BC", 2017/18); Fundación Bata = FC Bata = Fundación FC Bata; Real Equis Balompié = Real X Balompié = Real X de Malabo;
  Café Bank Sportif = Café Band Sportif; Deportivo Unidad = Club Deportivo Atlético Unidad; Águilas Verdes de
  Guadalupe = Águilas de Guadalupe; Nsok-Nsomo = Nzog-Nzomo; Real Castel = Real Castell; Real Bumudi = Real Bomudi;
  Recreativo Lampert = Rec. Lampert; Malabo United = AD Malabo United.
- Separados (sem nota que os ligue): o Deportivo Mongomo, a AD Mongomo (Academia Deportiva de Mongomo) e os Dragons
  Mongomo (só na tabela continental de 1987); a Estrella Roja da tabela insular de 1990 e a UD Estrella Roja (2017/18 em
  diante); a Unión Vesper e o Inter Vesper (2019/20 a 2021/22); a Futuro Kings (dissolvida depois de 2023) e a Estrella
  de Futuro (promovida em 2023); o Real Teka (Lampert) e o Recreativo Lampert.
- O Real Rebola campeão de 1979 ("apparently was dissolved soon afterwards") e o de 1990 e de 2017/18 em diante ficam um
  só: o mesmo nome e o mesmo lugar, e a tabela insular de 1990 mostra o clube em atividade.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial, 1993 a 1995, 2020/21 (não disputada), a 2026/27 (em curso), a Copa do Presidente, a Supercopa, os troféus, a 2ª e a 3ª divisões e os play-offs de acesso entre a 1ª e a 2ª divisão (2015 e 2015/16).
- **Edições sem jogos** (23): 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1996, 1997, 1998, 1999, 2001, 2002, 2006, 2009, 2017/18.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1979 a 1999 pela lista de campeões e pelas poucas páginas da RSSSF (1979, 1987, 1990, 1997 a 1999): só o campeão, o vice em 1998 e 1999 e a tabela insular de 1990 (só jogos e pontos); de 2000 a 2014 só parte dos jogos (2000, 2003 a 2005, 2007, 2008, 2010 a 2014), a ordem final da liguilla em 2001, 2002 e 2004 e só o campeão em 2001, 2006 e 2009; 2017/18 só com as tabelas "reportadas" de 05/08; 2018/19 e 2026 só com os jogos da liguilla. Fonte que resolveria: o arquivo da FEGUIFUT ou a imprensa de Malabo.
- Decisões do Guilherme (23/12, opção A em todas): a era colonial (1948/49 a 1978), 1993 a 1995 (campeão desconhecido) e 2020/21 (não disputada) fora; de 2000 em diante os grupos regionais (Continental e Insular) e a Liguilla Nacional; 2019/20 sem campeão, com as tabelas da interrupção; 1990 com a tabela insular e 1987 só com o campeão; 1997 Deportivo Mongomo; os rótulos da RSSSF. Fora também os play-offs de acesso de 2015 e 2015/16.
- 2016/17 com uma divergência sem terceira fonte (Racing de Micomeseng x Real Bumudi: a tabela fecha com o placar invertido), seis desclassificados depois da 2ª rodada com os jogos anulados e a liguilla com só 11 dos 18 jogos (sem vice); 2023 com a liguilla completada por 2 jogos do ogol e a ordem calculada pelos 15 jogos. A Wikipédia es dá o The Panther campeão de 2025/26, sem fonte (RSSSF e Wikipédia en: 15 de Agosto).
- Nenhum artilheiro (o único da RSSSF, Marc Kawale em 2014, não tem segunda fonte; COD1-009); autores dos gols em 3 gols; cartões, nenhum.
- Identidade a conferir: Sony de Elá Nguema = CD Elá Nguema = Deportivo Elá Nguema (1990); Diablo Rojo de Niefang = UD Estrella Roja (separada da Estrella Roja de 1990); Futuro Kings = Estrellas del Futuro (separada da Estrella de Futuro de 2023 em diante); Deportivo Mongomo x AD Mongomo; Unión Vesper x Inter Vesper; o Real Rebola de 1979 e o de 2017/18 em diante como um só. O Akonanguí fica sem cidade (a RSSSF dá Malabo, Bata e Ebebiyin). O ogol só tem as liguillas de 2018/19, 2021/22 e 2023 (45 jogos casados, sem mando trocado).

## 10. Arquivos e comandos

Código em `coleta/eqg-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário das edições do campeonato da Guiné Equatorial no ogol ("Liga Guiné Equatorial") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato da Guiné Equatorial para data/coleta/eqg-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Guiné Equatorial em inglês ("Equatoguinean Primera |
| `clubes_eqg.py` | Identidade dos clubes da Guiné Equatorial: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional da Guiné Equatorial (eqg-1): de 1979 a 2026, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato da Guiné Equatorial, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato da Guiné Equatorial e grava o pacote em data/coleta/eqg-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato da Guiné Equatorial: trechos das páginas da RSSSF (data/coleta/eqg-1/rsssf/) |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Wikipédia da liga da Guiné Equatorial (data/coleta/eqg-1/wikipedia/): a lista de campeões do artigo em inglês |

- Fontes baixadas: `data/coleta/eqg-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-eqg-1/`.
- Pacote: `data/coleta/eqg-1/pacote/`; relatório: `docs/coleta/eqg-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/eqg-1/baixar_ogol.py
python coleta/eqg-1/baixar_rsssf.py
python coleta/eqg-1/baixar_wikipedia.py
python coleta/eqg-1/importar.py
python coleta/eqg-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py eqg-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

