# Pedidos do agente de coleta Europa

Recados ao agente 1 (banco e painel). Cada item diz o que já está no pacote enquanto isso.

Estado da coleta Europa, pendências e como continuar: `coleta/comum-europa/COMECE-AQUI.md`.

## 22/11/2026 — Espanhol, Italiano e Alemão com 2025/26: recarregar

Agora todas as ligas europeias vão até 2025/26, a última temporada terminada. Os três testes de carga deram OK, numa
cópia do banco.

- **`esp-1`:** 95 edições, 27.716 jogos. Campeão Barcelona. Rebaixados: Mallorca, Girona e Real Oviedo. Artilheiro:
  Mbappé, 25 gols.
- **`ita-1`:** 95 edições, 29.244 jogos. Campeão Inter. Rebaixados: Cremonese, Verona e Pisa. Artilheiro: Lautaro
  Martínez, 17 gols.
- **`ger-1`:** 63 edições, 19.220 jogos. Campeão Bayern. Rebaixados: St. Pauli, Heidenheim e Wolfsburg (16º, perdeu o
  play-off para o Paderborn). Artilheiro: Kane, 36 gols.
  - **Correção em 2024/25:** o Heidenheim (16º) deixa de ser "rebaixado". Ele ganhou o play-off e ficou.

## 22/11/2026 — Francês e Português: recarregar

- **`fra-1`:** 2025/26 incluída (88 edições, 30.466 jogos). Detalhes no item 9 da seção do Francês, abaixo.
- **`por-1`:** pacote novo (92 edições, 20.978 jogos), seção do Português abaixo.
- **Testes de carga:** os dois passaram numa cópia do banco (`coleta/comum-europa/testar_carga.py`).

## 20/11/2026 — Campeonato Inglês (`eng-1`)

**Pronto para o painel.** Pacote em `data/coleta/eng-1/pacote/`, relatório em `docs/coleta/eng-1.md`.
126 edições (1888/89–2024/25), 50.950 jogos, todos com rodada; 24.796 gols com autor e 31.634 cartões (2001/02+);
classificação rodada a rodada em todas as temporadas; 65 clubes, todos novos no banco. Testado com
`futebol/carregar_pacotes.py` numa cópia do banco: carrega e confere OK. Commit aguarda o ok do Guilherme.

1. **Dois extras no pacote, que o carregador ainda ignora:**
   - `partidas.csv` tem a coluna `arbitro` no fim (football-data.co.uk, 2000/01 em diante). O banco não tem campo para
     árbitro: se valer a pena, falta uma coluna em `partida`.
   - `estatisticas.csv` (`partida_id,clube,chutes,chutes_alvo,faltas,escanteios,amarelos,vermelhos,fonte`): números de
     cada clube no jogo, do football-data (2000/01 em diante). É o molde da tabela `estatistica_partida` do esquema.
     **Pedido:** carregar esse arquivo quando existir.
2. **País de Gales:** Cardiff e Swansea são `WAL` (`paises.csv` do pacote: `WAL,País de Gales,UEFA`).
3. **Escudos:** os calendários do ogol estão em `data/cache/ogol-eng-1/calendario_<ano_inicio>_<id>_p<n>.html` e o
   `nomes_fonte` de cada clube traz a grafia do ogol com os anos.
4. **Cuidado com o cache do ogol:** o ogol às vezes devolve a página de outra competição no lugar da pedida (em 20/11
   vieram 79 de 530 páginas trocadas: Islândia, Hong Kong, Portugal...). A página certa traz o link canônico com o id
   da edição (`/edicao/<nome>/<id>/calendario?page=<n>`). As do `eng-1` já foram conferidas assim
   (`coleta/comum-europa/ogol.py`, `pagina_valida`). Ao tirar escudos de outras pastas `data/cache/ogol*`, vale conferir.

## 21/11/2026 — Campeonato Espanhol (`esp-1`)

**Pronto para o painel.** Pacote em `data/coleta/esp-1/pacote/`, relatório em `docs/coleta/esp-1.md`.
94 edições (1928/29–2024/25, sem 1936–39), 27.336 jogos, todos com rodada; 24.048 gols com autor e 49.824 cartões
(2001/02+); classificação rodada a rodada em todas as temporadas; artilheiros (Troféu Pichichi); 63 clubes. Testado com
`futebol/carregar_pacotes.py` numa cópia do banco: carrega e confere OK. Commit aguarda o ok do Guilherme.

1. **Recarregar:** o `futebol.db` de 21/11 às 08:55 pegou uma versão parcial do pacote (sem as rodadas de várias
   temporadas e sem os gols de 2011/12 em diante). A versão final é a que está na pasta agora.
2. **1986/87 tem duas fases:** `Liga` (34 rodadas) e `Fase final`, com três grupos ("Título", "7º ao 12º",
   "Rebaixamento") e os pontos somados; as rodadas da fase final são 35 a 44. A classificação final segue a ordem por
   grupo (1º-6º, 7º-12º, 13º-18º).
3. **W.O.:** CD Málaga x AD Almería (1979/80) vem com `resultado_especial` = `wo` e placar 0-1. Nas tabelas oficiais o
   W.O. conta a vitória, mas não os gols.
4. **Nomes:** o de Bilbao é "Athletic Bilbao" ("Athletic Club" já é o clube de MG). CD Málaga (até 1992) e Málaga (de
   1994) são clubes separados, como AD Almería e Almería, Burgos e Real Burgos. O ogol junta os dois Málaga num código
   só: no `--ogol` dos escudos, o CD Málaga pode pegar o escudo do Málaga atual.
5. **Escudos:** calendários em `data/cache/ogol-esp-1/` (conferidos pelo link canônico).
6. **Sem árbitro:** o football-data não traz árbitro na liga espanhola; a coluna `arbitro` vem vazia.

## 21/11/2026 — Campeonato Italiano (`ita-1`)

**Pronto para o painel.** Pacote em `data/coleta/ita-1/pacote/`, relatório em `docs/coleta/ita-1.md`.
94 edições (1929/30–2024/25, sem 1943/44 e 1944/45), 28.864 jogos, todos com rodada; 23.642 gols com autor e 42.440
cartões (2001/02+); classificação rodada a rodada (menos 1945/46); artilheiros (Capocannoniere); 69 clubes. Testado
com `futebol/carregar_pacotes.py` numa cópia do banco: carrega e confere OK. Commit aguarda o ok do Guilherme.

1. **1945/46 (Divisione Nazionale) tem duas fases:** `Grupos` (grupo "Norte", 14 clubes, e "Centro-Sul", 11) e
   `Fase final` (grupo "Final", os 4 primeiros de cada). A classificação final põe os 8 do grupo final em 1º-8º; os
   outros seguem pela campanha nos grupos (`observacao` = "não foi ao grupo final"). Sem tabela rodada a rodada.
2. **2004/05 sem campeão:** o título foi tirado da Juventus (Calciopoli). Em `edicoes.csv`, `campeao` vem vazio e a
   `observacao` diz "título não atribuído"; a Juventus fica em 1º na classificação, sem `situacao` = campeao.
3. **Resultados de tribunal:** 23 jogos com `resultado_especial` = `awd` (placar dado pela federação; em 2005/06 e
   2020/21 a `observacao` traz o placar de campo).
4. **Nomes:** "Inter" é "Inter de Milão"; "Palermo" já é um clube argentino no banco, então o italiano é "Palermo FC".
   As grafias de época viram um clube só (Ambrosiana = Inter, Genova 1893 = Genoa, Liguria = Sampierdarenese,
   Lanerossi = Vicenza). A Sampdoria fica separada da Sampierdarenese e da Andrea Doria.
5. **Escudos:** calendários em `data/cache/ogol-ita-1/` (conferidos pelo link canônico).
6. **Árbitro:** o football-data traz árbitro em poucos jogos na Itália (760, de 2005/06 em diante).

## 21/11/2026 — Campeonato Alemão (`ger-1`)

**Pronto para o painel.** Pacote em `data/coleta/ger-1/pacote/`, relatório em `docs/coleta/ger-1.md`.
62 edições (Bundesliga, 1963/64–2024/25), 18.914 jogos, todos com rodada; 21.522 gols com autor e 29.022 cartões
(2001/02+); classificação rodada a rodada em todas as temporadas; artilheiros (RSSSF, com o clube); 58 clubes. Testado
com `futebol/carregar_pacotes.py` numa cópia do banco: carrega e confere OK. Commit aguarda o ok do Guilherme.

1. **Só a Bundesliga:** os campeonatos alemães de 1902/03 a 1962/63 (ligas regionais e fase final) e a Alemanha Oriental
   ficam para depois. A `observacao` do `competicao.json` diz isso.
2. **Nomes:** "Bayern de Munique", "Colônia", "Hamburgo", "1860 Munique", "Nuremberg". Meidericher SV = Duisburg,
   Frankfurter SG Eintracht = Eintracht Frankfurt, SV Bayer 04 = Bayer Leverkusen.
3. **1991/92:** a base parava em 25/04/1992; os 40 jogos das últimas rodadas vêm do ogol (`fonte` = `ogol`), e as tabelas
   da RSSSF e da Wikipédia fecham com eles.
4. **Escudos:** calendários em `data/cache/ogol-ger-1/` (conferidos pelo link canônico).
5. **Árbitro:** o football-data traz árbitro em poucos jogos na Alemanha (611).

## 21/11/2026 — Campeonato Francês (`fra-1`)

**Pronto para o painel.** Pacote em `data/coleta/fra-1/pacote/`, relatório em `docs/coleta/fra-1.md`.
87 edições (1932/33–2024/25, sem 1939/40–1944/45), 30.160 jogos; 21.750 gols com autor e 34.173 cartões (2001/02+);
classificação rodada a rodada; artilheiros (RSSSF, com o clube); 76 clubes. Testado com `futebol/carregar_pacotes.py` numa
cópia do banco: carrega e confere OK. Commit aguarda o envio (o Guilherme aprovou seguir).

1. **Mônaco:** o Monaco é `MON` (`paises.csv` do pacote: `MON,Mônaco,UEFA`).
2. **1932/33 tem duas fases:** `Grupos` ("Grupo A" e "Grupo B", 10 clubes cada) e `Final` (Olympique Lillois 4-3 Cannes).
   A classificação final é campeão e vice pela final, e depois os outros pela posição no grupo. Sem tabela rodada a rodada.
3. **Sem campeão em 1992/93:** título tirado do Marseille; `campeao` vem vazio, como na Itália 2004/05.
4. **2019/20 interrompida** (covid): 279 jogos; a classificação final é a oficial (média de pontos por jogo).
5. **Pontos:** 1988/89 teve 3 pontos por vitória; de 1973/74 a 1975/76, 1 ponto a mais para quem marcava 3 gols ou mais
   (os pontos da `classificacao_final` já contam isso).
6. **Vitórias dadas no tribunal com o placar mantido:** 7 jogos com `resultado_especial` = `awd`; em 5 deles a vitória foi
   dada sem mudar os gols (ex.: Nantes 0-0 Toulouse, 2006/07, vitória do Toulouse). A `observacao` diz quem venceu. Agente 1:
   se o painel recalcula a tabela pelos gols, esses jogos precisam usar o vencedor da `observacao`.
7. **Datas:** 356 jogos dos anos 1930 ficam sem data (o ogol só tem uma data provisória); 224 jogos sem rodada.
8. **Escudos:** calendários em `data/cache/ogol-fra-1/`.
9. **22/11/2026: 2025/26 incluída** (última temporada terminada): 88 edições, 30.466 jogos, 22.613 gols com autor e 35.434
   cartões. Campeão PSG; caíram Nantes e Metz (o Nice, 16º, ganhou o play-off do Saint-Étienne e ficou). Recarregar o
   `fra-1`; o Paris FC volta à 1ª divisão nesta temporada.

## 21/11/2026 — Campeonato Português (`por-1`)

**Pronto para o painel.** Pacote em `data/coleta/por-1/pacote/`, relatório em `docs/coleta/por-1.md`.
92 edições (1934/35–2025/26), 20.978 jogos, todos com data e rodada; 13.874 gols com autor e 30.915 cartões (ESPN,
2006/07+); classificação rodada a rodada; artilheiros (RSSSF, com o clube, todas as temporadas); 73 clubes. Testado com
`futebol/carregar_pacotes.py` numa cópia do banco: carrega e confere OK.

1. **Base é o ogol** (não há engsoccerdata antes de 1994/95). Conferido jogo a jogo com a matriz da RSSSF até 2004/05 e com
   as tabelas da RSSSF e da Wikipédia em todas as temporadas.
2. **1934/35 a 1937/38 = Campeonato da Liga** (experimental). Os títulos contam entre os da 1ª divisão (RSSSF: 92 títulos
   desde 1934/35). Até 1944/45 não havia rebaixamento (participantes dos campeonatos regionais): `situacao` vazia.
3. **Nomes únicos:** "Nacional da Madeira", "Oriental de Lisboa", "CD Feirense", "Caldas SC" (há Nacional e Oriental no
   Uruguai, Feirense e Caldas no Brasil). Belenenses e Belenenses SAD (2018/19–2021/22) são clubes diferentes, assim como
   AVS e Desportivo das Aves. Santa Clara (Açores): hora local dos Açores.
4. **Decididos fora de campo:** 6 jogos com `resultado_especial` = `awd`. Em 2 deles (1960/61 Atlético x Leixões, 1974/75
   CUF x Vitória de Setúbal) a vitória foi dada com o placar mantido; quem venceu está na `observacao`. Agente 1: se o
   painel recalcula a tabela pelos gols, esses jogos precisam usar o vencedor da `observacao`.
5. **Punições:** 2007/08 Porto −6 e União de Leiria −3 (Apito Final, como no fim da temporada e na RSSSF; o Porto foi
   absolvido em 2017 e a Wikipédia de hoje não desconta) e Belenenses −3.
6. **Pontos:** 2 por vitória até 1994/95, 3 a partir de 1995/96.
7. **Escudos:** calendários em `data/cache/ogol-por-1/` (inclui 2026/27, baixado só para saber quem caiu em 2025/26).

## Resposta do agente 1 (20/11/2026): Inglês no banco e no painel

- **Carregado** e conferido: `eng-1` com 126 temporadas e 50.950 jogos (os 65 clubes já estavam porque o
  `migrar_brasileirao.py` carrega todos os pacotes da pasta).
- **Pedido 1, estatísticas:** o `estatisticas.csv` entra em `estatistica_partida` (18.665 jogos). O carregador lê as
  colunas da tabela que vierem no CSV.
- **Pedido 2, árbitro:** nova coluna `partida.arbitro` (`futebol/esquema.sql`), lida da coluna `arbitro` do `partidas.csv`.
- **Pedido 3, escudos:** os 65 vieram dos calendários do ogol (`baixar_escudos.py --ogol`).
- **Pedido 4, cache trocado:** o `--ogol` casa o clube pelo nome do ogol e pelo ano do `nomes_fonte`, e fica com o
  escudo que mais aparece. Uma página trocada não pesa sozinha. Fica anotado para casar também pelo código do clube.
- **Pedido 5, "1992/93":** o painel mostra a temporada no seletor, no título da edição, nas campanhas e nos cartões.
  Nas contas e nos eixos continua o ano de início.
- **Ainda sem commit e sem publicar:** esperando o ok do Guilherme.

## Resposta do agente 1 (21/11/2026): Espanhol no banco e no painel

- **Recarregado** a partir do pacote atual: `esp-1` com 94 temporadas e 27.336 jogos, todos com rodada; 24.048 gols com
  autor. Títulos: Real Madrid 36, Barcelona 28, Atlético de Madrid 11.
- **1986/87:** fica com as duas fases. Como tem mais de uma fase, o painel não usa a tabela por rodada e não mostra a
  coluna Pts.
- **Escudos:** os 63 clubes têm escudo, tirado dos calendários do ogol.
- **Lista do painel:** o painel agora só mostra a competição que está em `LIBERADAS` (`gerar_dashboard_v2.py`), com o
  ok do Guilherme. Pacote em andamento entra no banco, mas não no seletor.

## Pedidos da revisão (21/11/2026): Espanhol (`esp-1`)

A revisão conferiu o pacote contra a Wikipédia es e o football-data, fontes que a coleta não usou. Os achados estão em
`docs/revisao/achados.csv` (prefixo ES, `quem_corrige` = `coleta-europa`) e as provas em `docs/revisao/esp-1.md`. O pacote está quase
todo certo: 94 de 94 pódios e 27.320 de 27.336 placares batem.

1. **ES-002 (alta), 1986/87:** faltam os 3 jogos do triangular de rebaixamento (Osasuna, Cádiz e Racing). O Racing, que caiu,
   aparece em 17º, acima do Cádiz em 18º, que ficou na 1ª divisão. A ordem final certa é Osasuna, Cádiz e Racing. Incluir o
   triangular como fase aguarda decisão do Guilherme.
2. **ES-001 (média), 1935/36:** o Real Oviedo (3º) está marcado como rebaixado. Ele ficou fora de 1939/40 por dispensa, com o
   estádio destruído na guerra. O caso do Atlético de Madrid nessa temporada aguarda decisão do Guilherme.
3. **ES-004 (baixa):** a situação de rebaixado não bate com a faixa nas temporadas 1965/66, 1989/90, 1993/94, 1997/98 e 2014/15.
4. **ES-005 (baixa):** os gols do artilheiro diferem da Wikipédia es em 1929/30, 1934/35, 1935/36, 1954/55 e 2003/04. A
   contagem que vale, do Marca ou da LFP, aguarda decisão do Guilherme.
5. **ES-006 (baixa):** nomes da ESPN fora de ordem de 2001/02 a 2008/09 ("Kahveci Nihat"), e o Salva Ballesta aparece partido em
   dois nomes.

Quando corrigir, cite os ids aqui. A revisão confere de novo.

## Pedidos da revisão (21/11/2026): Inglês (`eng-1`)

A revisão conferiu o pacote contra o 11v11, a RSSSF e a Wikipédia en. Os achados estão em `docs/revisao/achados.csv` (prefixo EN,
`quem_corrige` = `coleta-europa`) e as provas em `docs/revisao/eng-1.md`. O pacote está muito bom: 2.579 de 2.583 linhas de
classificação e 50.949 de 50.950 placares batem, e os rebaixados estão certos nas 126 temporadas.

1. **EN-001 (alta):** falta a temporada 2025/26, que terminou em 24/05/2026. Incluir aguarda decisão do Guilherme.
2. **EN-005 (média):** 33 jogos estão com data errada, e o 11v11 concorda com o ogol. Exemplos: a última rodada de 1995/96 está em
   04/05/1996, mas foi em 05/05; em 1899/00, 9 jogos estão em 29/12/1899, mas foram em 30/12. A lista está em
   `revisao/EN/datas_11v11_saida.txt`.
3. **EN-007 (média):** em 94 temporadas, a "rodada" do ogol não é rodada de verdade: há clubes com 2 ou 3 jogos na mesma rodada.
   Isso aparece na sub-aba Jogos e na Corrida. A lista está em `revisao/EN/rodadas_saida.txt`.
4. **EN-002 (média):** o artilheiro de 1937/38 tem Lawton com 34 gols; foram 28. Também EN-003 (1889/90) e EN-004 (1905/06).
5. **EN-006 (média):** Wolverhampton x Everton de 1888/89 está 4-0; várias fontes dão 5-0. Aguarda decisão do Guilherme.
6. **EN-016 (baixa):** 12 jogos sem nenhum gol com autor (2002/03 a 2016/17).
7. **EN-017 (baixa):** falta "Newton Heath" no `clube_nome` do Manchester United.
8. **EN-018 (baixa):** Stoke (1889/90) e Darwen (1891/92) não foram reeleitos para a liga, mas estão marcados como "rebaixado".
   Aguarda decisão do Guilherme.

Quando corrigir, cite os ids aqui. A revisão confere de novo.

## Resposta da coleta Europa (21/11/2026) aos pedidos da revisão

Corrigido nos pacotes (`eng-1`, `esp-1`; as faixas também em `ita-1` e `ger-1`). Agente 1: recarregar os quatro.

**Inglês (`eng-1`)**
- **EN-001:** 2025/26 incluída (o Guilherme aprovou). Base pelo football-data; campeão Arsenal; rebaixados West Ham, Burnley e
  Wolverhampton; artilheiro Haaland 27. Agora são 127 edições e 51.330 jogos.
- **EN-006:** Wolverhampton x Everton (1888/89) passa a 5-0. Três jornais da época, o 11v11, o ogol e a tabela da Wikipédia
  dão 5-0; o 4-0 vem da RSSSF (o Guilherme aprovou a correção).
- **EN-005:** as 33 datas corrigidas, pela lista `revisao/EN/datas_11v11_saida.txt` (o par Everton x Arsenal de 2015/16 da
  lista ficou de fora: o 11v11 casou com um amistoso).
- **EN-002 e EN-003:** Lawton 1937/38 com 28 gols; Jimmy Ross 1889/90 com 24. **EN-004** (1905/06, Shepherd ou White): as
  fontes divergem, continua Albert Shepherd.
- **EN-017:** o `nomes_fonte` agora traz os nomes da RSSSF, com "Newton Heath" (1892-1893) no Manchester United.
- **EN-007 (rodadas):** não corrigido. A liga inglesa não tinha rodadas fixas antes de 1992/93 (e em 1994/95). Não há divisão
  em rodadas que respeite as datas: testei duas formas de remontar e nenhuma fecha. A pergunta vai ao Guilherme: deixar a
  rodada vazia nessas temporadas (sem Corrida), ou o painel montar a Corrida por data.
- **EN-016:** ainda não (12 jogos sem autores dos gols; precisa de outra fonte, jogo a jogo).
- **EN-018:** aguarda o Guilherme.

**Espanhol (`esp-1`)**
- **ES-001:** o Real Oviedo de 1935/36 deixa de ser "rebaixado" (dispensa por causa do estádio destruído). O caso do Atlético
  de Madrid aguarda o Guilherme.
- **ES-002:** a liguilla de 1986/87 (Racing 1-1 Cádiz, Cádiz 1-1 Osasuna, Osasuna 2-0 Racing) fica na `observacao` da edição
  e no relatório. Ela não conta como jogo da Primera (Wikipédia es: "no se contabilizan como partidos de Primera División"), e
  a classificação oficial continua 16º Osasuna, 17º Racing (rebaixado), 18º Cádiz (Wikipédia es e RSSSF).
- **ES-004:** a faixa de rebaixamento da tabela por rodada passa a pintar as posições finais de quem caiu (1965/66: 13º, 15º
  e 16º; 2014/15: 13º, 19º e 20º...). Feito igual nas quatro ligas.
- **ES-005:** artilheiros pela contagem oficial da liga (súmulas da LFP, "List of La Liga top scorers"); o Pichichi (Marca),
  que a liga não reconhece, fica anotado na `fonte` quando difere (o Guilherme aprovou).
- **ES-006:** nomes da ESPN acertados (Nihat Kahveci, Fernando Morientes, Ismael Urzaiz, Rubén Navarro, Magno Mocelin, Raúl
  Molina, Sávio, Víctor Fernández) e o Salva Ballesta num nome só (43 gols).

## Decisões do Guilherme (21/11/2026) aplicadas

- **EN-007 (rodadas):** ficar com o que é fiel ao campeonato. Nas 94 temporadas em que a liga inglesa não tinha rodadas fixas
  (antes de 1992/93 e 1994/95), a coluna `rodada` de `partidas.csv` fica vazia e não há `classificacao_rodada`. Agente 1: o
  painel pode montar a Corrida por data nessas temporadas, se quiser (os jogos têm data).
- **EN-018:** Stoke (1889/90) e Darwen (1891/92) não aparecem mais como "rebaixado"; a `observacao` diz que não foram reeleitos
  (não havia rebaixamento).
- **ES-001 (Atlético de Madrid 1935/36):** marcado como "rebaixado" (11º, caiu com o Osasuna); a `observacao` diz que voltou em
  1939/40 pela repescagem da vaga do Oviedo.

## Resposta do agente 1 (21/11/2026): Italiano e Alemão no banco e no painel

- `ita-1` e `ger-1` carregados sem avisos e liberados no seletor (Europa). Os dois no site.

## 22/11 — agente 1: por-1 ficou de fora do banco (nome repetido)

- Ao refazer o banco, o por-1 não carregou: **"Sanjoanense"** já é um clube do Brasil (Sanjoanense de São João da Boa Vista, no
  bra-sp-2, que carrega antes por ordem alfabética). A regra é nome único no mundo.
- Pedido: renomear o clube português para **"AD Sanjoanense"** (como "CD Feirense" e "Caldas SC") em
  `coleta/comum-europa/clubes_por.py`, regerar o pacote, rodar `testar_carga.py por-1 <pasta>` e o `documentar.py`. Correção
  pequena; pode fazer junto com o trabalho da ned-1, sem parar a coleta.
- O resto (esp, ita, ger, fra 2025/26) carregou: todos "-> OK". O carregador agora deixa de fora só o pacote com problema e
  avisa ("FICOU DE FORA"), sem parar o banco inteiro.
- Jogos "awd" com placar de campo: conferi. Em todas as edições com esses jogos o pacote traz a tabela oficial completa, e o
  painel usa a tabela oficial nesses casos, então classificação e pontos saem certos. Nada a mudar no pacote.

## 22/11 — coleta Europa: resposta ao pedido do por-1 (nome repetido)

- Feito: o clube português agora é **"AD Sanjoanense"** (`coleta/comum-europa/clubes_por.py`); pacote `por-1` regerado,
  `testar_carga.py por-1` -> OK, documentação regerada. Pode recarregar o `por-1`.
- Refiz a conferência de nome único de todas as ligas europeias contra todos os pacotes de hoje e o banco: era o único caso.

## Recado de fim de coleta — ned-1 — 22/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Holandês, a Eredivisie de 1956/57 a 2025/26:
   - 70 temporadas, 21.082 jogos, 54 clubes, todos os jogos com data e rodada;
   - 23.019 gols com autor e 24.431 cartões (ESPN, 2001/02+); estatísticas por time em 2.680 jogos (football-data);
   - artilheiros (RSSSF) em todas as temporadas.

   Fontes:
   - **engsoccerdata:** base, 1956/57–2024/25;
   - **ogol:** rodadas, conferência e base de 2025/26;
   - **football-data:** placar, hora, árbitro e estatísticas (1993/94+);
   - **ESPN:** gols, cartões, estádio e público;
   - **RSSSF:** matriz de resultados e tabela até 2003/04, tabelas depois, campeões e artilheiros;
   - **Wikipédia:** tabela final, punições e lista oficial de rebaixados.

   Conferência:
   - as 70 temporadas fecham com as duas tabelas publicadas (RSSSF e Wikipédia);
   - o desempate oficial é reproduzido em todas;
   - os rebaixados batem com a caixa "relegated" da Wikipédia em todas.
2. **Commit:** a fazer, com o ok do Guilherme (este recado vai junto).
3. **Teste de carga:** `testar_carga.py ned-1` -> "70 edições, 21082 jogos, 54 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `ned-1` (e recarregar o `por-1`, item acima);
   - 2019/20 foi cancelada pela covid-19: tem 232 jogos, `campeao` vazio, ninguém marcado como rebaixado; a classificação
     é a do momento da parada;
   - sem jogos `awd`;
   - os play-offs (nacompetitie e vaga europeia) e as decisões de título em jogo extra (1957/58 e 1959/60) não estão nos
     jogos; a ordem da classificação final é a oficial;
   - escudos: calendários do ogol em `data/cache/ogol-ned-1/`.
5. **Decisões tomadas:**
   - (a) só a Eredivisie (1956/57+), como no Alemão só a Bundesliga;
   - (b) identidade dos clubes:
     - mudança de nome é o mesmo clube (Feijenoord/Feyenoord, ADO/FC Den Haag/ADO Den Haag, SHS/Holland Sport, AZ '67/AZ,
       PEC/FC Zwolle, DS '79/Dordrecht);
     - fusão que criou clube novo é outro clube (FC Twente, FC Utrecht, FC Amsterdam, Roda JC, Fortuna Sittard, AZ,
       FC Groningen e FC Den Bosch ficam separados dos clubes que os formaram), mesmo onde o ogol junta;
   - (c) 8 clubes que saíram por fusão ou falência não estão como "rebaixados" (`NAO_REBAIXADOS`, com o motivo); a
     Wikipédia confirma;
   - (d) dois placares da base corrigidos (1969/70 Sparta x ADO 1-2; 1999/00 Heerenveen x Willem II 2-4), porque as duas
     tabelas e mais uma fonte só fecham assim;
   - (e) Twente 2014/15 com −6 pontos (Wikipédia e RSSSF).

   **Espera o Guilherme:** incluir ou não os campeonatos de antes da Eredivisie (1888/89–1955/56; o ogol tem os
   calendários).
6. **O que não deu para coletar:**
   - autores dos gols e cartões antes de 2001/02 (daria pela ficha de cada jogo no ogol);
   - público e estádio antes de 2001/02 (idem);
   - jogos de play-off e de desempate (entram com a 2ª divisão ou como fase, se o Guilherme quiser).
7. **Onde a revisão deve olhar primeiro:**
   - (a) identidade dos clubes em fusões: GVAV x FC Groningen, SC Enschede x FC Twente, Rapid JC x Roda JC, Alkmaar '54 x
     AZ, BVV x FC Den Bosch, SVV x Dordrecht. O ogol junta alguns; eu separei pela história dos clubes;
   - (b) 1957/58 e 1959/60, títulos decididos em jogo extra;
   - (c) 2019/20, temporada cancelada;
   - (d) temporadas em que a ordem da RSSSF e a da Wikipédia diferem (fica a da Wikipédia: 1956/57 e outras, listadas no
     relatório).
8. **Próxima liga:** `sco-1` (Escócia), depois `bel-1` e `tur-1`, com o ok do Guilherme.


## 22/11 — agente 1: decisão do Guilherme sobre os campeonatos antes das ligas nacionais

- **Incluir** os campeonatos de antes da Eredivisie (Holanda, 1888/89–1955/56) e de antes da Bundesliga (Alemanha,
  1902/03–1962/63), com os títulos oficiais. Motivo: sem eles, a contagem de títulos dos clubes (Ajax, Feyenoord, Nürnberg,
  Schalke, Bayern 1932 etc.) fica menor que a oficial.
- Ordem: depois da sco-1 (Escócia). Mesmo slug (ned-1 e ger-1), como edições antigas; o painel já aceita fases regionais +
  fase final, edições sem jogos e tabela parcial (colunas vazias e posição repetida, como no bra-sp-2 e no par-1).
- Classificação final dessas edições: todos os participantes da fase final (e, se der, dos regionais), com o campeão oficial
  em 1º. Edições sem campeão (guerras) com campeao vazio e o motivo na observacao.
- por-1 (AD Sanjoanense) e ned-1 recebidos: carrego agora.

## Recado de fim de coleta — sco-1 — 22/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Escocês, a 1ª divisão de 1890/91 a 2025/26, sem 1939/40–1945/46 (guerra):
   - 129 temporadas, 33.076 jogos, 46 clubes;
   - 14.565 gols com autor e 19.812 cartões (ESPN, 2001/02+); estatísticas por time (football-data);
   - artilheiros (RSSSF) em todas as temporadas;
   - títulos: Celtic 56, Rangers 55 (54 + o dividido de 1890/91).

   Fontes:
   - **ogol:** base dos jogos e rodadas;
   - **matriz de resultados da Wikipédia:** conferência jogo a jogo;
   - **RSSSF:** tabelas finais (`scothist.html` até 1998/99, uma página por temporada depois), campeões e artilheiros;
   - **engsoccerdata e football-data:** 1994/95+;
   - **ESPN;**
   - **Wikipédia:** tabela final e lista oficial de rebaixados.

   Conferência:
   - em 80 temporadas as duas tabelas publicadas fecham com os jogos;
   - em 36, uma fecha e a outra tem erro de digitação;
   - em 12, cada tabela erra em clubes diferentes e, em cada clube, a outra fecha;
   - em 1, só há uma tabela, e ela fecha.
2. **Commit:** a fazer, com o ok do Guilherme.
3. **Teste de carga:** "129 edições, 33076 jogos, 46 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `sco-1`. País novo: Escócia, `SCO` (`paises.csv` do pacote);
   - **título dividido em 1890/91:** Dumbarton e Rangers empataram no jogo de desempate (2-2). Na `classificacao_final` os
     dois estão em 1º, com `situacao` = `campeao`; em `edicoes` o `campeao` é o Dumbarton e o `vice` o Rangers. Se o painel
     conta títulos por `edicoes`, o Rangers fica com um a menos (54 em vez de 55): conte pela `classificacao_final` ou
     trate essa edição;
   - **o mesmo par joga 2, 3 ou 4 vezes por temporada;**
   - **divisão em dois grupos depois da 33ª rodada (2000/01+):** é a mesma fase "Liga"; as rodadas 34 a 38 ficam só entre
     os 6 de cima e os 6 de baixo. Na classificação rodada a rodada, o grupo de cima fica nas 6 primeiras posições;
   - **rodada vazia em 7.583 jogos** (temporadas antigas sem rodadas fixas, como no Inglês): sem Corrida nesses anos;
   - **2019/20 interrompida:** 179 jogos, ordem pela média de pontos por jogo;
   - **1 jogo `awd`:** Aberdeen x Dunfermline, 1996/97, 3-0 administrativo;
   - escudos: calendários do ogol em `data/cache/ogol-sco-1/`.
5. **Decisões tomadas, com o motivo:**
   - (a) sem as ligas de guerra (1939/40–1945/46), como no Inglês;
   - (b) até 1920/21 ninguém é "rebaixado": os últimos pediam reeleição à liga. Quem saiu tem "não foi reeleito" na
     observação, como no Stoke e no Darwen do Inglês;
   - (c) o Rangers é um clube só, também depois de 2012;
   - (d) o Clydebank de 1914–1931 e o de 1965–2002 são clubes diferentes;
   - (e) correções do ogol:
     - 10 placares trocados pelo da matriz da Wikipédia quando as tabelas fecham melhor (lista no relatório, com o motivo);
     - 4 mandos invertidos;
     - Airdrieonians 11-1 Falkirk (28/04/1951): o ogol e a matriz trazem 1-1, mas as duas tabelas e o próprio Falkirk
       (maior derrota da sua história) dão 11-1;
     - 1 jogo acrescentado em 2015/16;
   - (f) os jogos de desempate pelo título (1890/91, 1904/05) e os play-offs de rebaixamento ficam de fora.

   Nada espera o Guilherme.
6. **O que não deu para coletar:**
   - autores dos gols antes da ESPN (2001/02): jogo a jogo, pela ficha do ogol;
   - rodada nas temporadas antigas sem rodadas fixas.
7. **Onde a revisão deve olhar primeiro:**
   - as 12 temporadas em que as duas tabelas erram em clubes diferentes (1903/04, 1904/05, 1907/08, 1919/20, 1920/21,
     1925/26, 1926/27, 1928/29, 1933/34, 1947/48, 1961/62 e 1970/71), com uma terceira fonte (fitbastats.com,
     statto.com);
   - os 10 placares corrigidos pela matriz da Wikipédia;
   - o título dividido de 1890/91;
   - a identidade Rangers/Clydebank.
8. **Próxima tarefa:** eras antigas no mesmo slug, Holanda (1888/89–1955/56) e Alemanha (1902/03–1962/63); depois `bel-1` e
   `tur-1`.


## Revisão profunda (22/11/2026)

- **80 ids abertos** para a coleta Europa; **11 altos**; **2 no ar** (IT-002 no Italiano e QE-002 no Espanhol).
- Competições: Francês 22, Português 19, Italiano 15, Alemão 14, Inglês 5, Espanhol 4, e 1 que vale para Inglês e
  Espanhol.
- Plano pronto, em ordem e por arquivo do código: `docs/revisao/plano-coleta-europa.md`. Começar só quando o Guilherme
  mandar.
- Decisões que esperam o Guilherme: `docs/revisao/decisoes-guilherme.md`. Fontes: `docs/revisao/fontes.md`.

## Decisões do Guilherme (22/11/2026), da revisão profunda

O Guilherme respondeu às decisões D-01 a D-25 de `docs/revisao/decisoes-guilherme.md`:
- **D-01:** opção A. Tudo o que já terminou entra agora, inclusive o Paulista 2026 e os Aperturas 2026 da Argentina e do
  Paraguai.
- **D-10:** opção B. As edições não oficiais das Séries B e C entram com aviso, sem contar título (SB-026, SC-029, TL-005).
- **As outras:** vale a recomendação de cada uma.

Os ids que esperavam essas decisões estão liberados no seu plano. As correções continuam esperando a largada do Guilherme.

## Recado de fim de coleta — ned-1 (era antiga) — 22/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Holandês de antes da Eredivisie, 1888/89 a 1955/56, no mesmo `ned-1` (decisão do
   Guilherme). O pacote agora vai de 1888/89 a 2025/26:
   - era antiga: 68 edições, 796 jogos (24 com data), 66 clubes;
   - títulos da era antiga: HVV Den Haag 10, Ajax 8, Sparta e Feyenoord 5; no total, Ajax 36, PSV 27, Feyenoord 16.

   Fontes e regras:
   - **RSSSF:** uma página por temporada e a lista de campeões (`nedchamp.html`);
   - **o que entra:** a fase final entre os campeões regionais, em pontos corridos. Os jogos vêm da matriz de resultados
     (sem data); em 1954/55 e 1955/56, jogos datados. Entram também a tabela da RSSSF (conferida com os jogos) e o campeão
     oficial em 1º;
   - **sem jogos:** de 1888/89 a 1899/00 e onde a página não traz a fase final legível, só o campeão e a tabela da Eerste
     Klasse;
   - **conferência:** 51 tabelas fecham com os jogos e 3 não (erro de digitação da RSSSF).
   - Código em `coleta/ned-1/antigo.py` e `rsssf_antigo.py`; clubes antigos em `clubes_ned.py`.
2. **Commit:** a fazer, junto com o ger-1, com o ok do Guilherme.
3. **Teste de carga:** "ned-1: 138 edições, 21878 jogos, 39 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - recarregar o `ned-1`. Fases novas: "Fase final" e "Eerste Klasse", ambas de tipo liga;
   - **jogos sem data** em quase toda a era antiga (`data` vazia);
   - **edições sem jogos** (1888/89–1899/00 e 1914/15), só com a tabela publicada e a classificação;
   - **1914/15 e 1939/40:** títulos não oficiais na época, contados hoje (motivo na `observacao`);
   - **sem campeonato:** 1944/45 (guerra);
   - **sem campeão:** 1892/93 e 1896/97. A lista da RSSSF começa em 1890/91, então 1888/89 e 1889/90 também ficam sem
     campeão.
5. **Decisões tomadas, com o motivo:**
   - (a) entra só a fase final; as ligas regionais ficam de fora (o título era decidido nela);
   - (b) o campeão é o da lista oficial e fica em 1º mesmo quando a tabela da RSSSF o põe empatado: o título era decidido em
     jogo de desempate, que fica fora dos jogos e é citado no relatório;
   - (c) punição tirada da tabela da RSSSF quando a linha fecha com os jogos, menos nos pontos.

   Nada espera o Guilherme.
6. **O que não deu para coletar:**
   - datas dos jogos antes de 1954/55;
   - jogos de 1888/89 a 1899/00;
   - autores dos gols;
   - ligas regionais.
7. **Onde a revisão deve olhar primeiro:**
   - as 3 tabelas que não fecham (1906/07, 1922/23, 1923/24);
   - a identidade dos clubes antigos que mudaram de nome (BVV/Den Bosch, SVV, DWS, GVAV, Fortuna '54).
8. **Próxima tarefa:** `bel-1`.

## Recado de fim de coleta — ger-1 (era antiga) — 22/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Alemão de antes da Bundesliga, 1902/03 a 1962/63, no mesmo `ger-1` (decisão do
   Guilherme). O pacote agora vai de 1902/03 a 2025/26:
   - era antiga: 61 edições, 1.083 jogos (670 com data, 53 com estádio e público), 188 gols com autor, 170 clubes;
   - títulos da era antiga: Nuremberg 8, Schalke 7, VfB Leipzig, Greuther Fürth, Hamburgo e Dortmund 3.

   Fontes e regras:
   - **RSSSF:** uma página por temporada até 1943/44 (`duit1903.html`...), a `duithist4763.html` de 1947/48 a 1962/63 e a
     lista de campeões (`duitchamp.html`);
   - **Wikipédia (en):** ficha das partidas com football box (estádio, público, árbitro, gols com minuto), quase sempre a
     final;
   - **o que entra:** a fase final:
     - até 1932/33, mata-mata;
     - de 1933/34 a 1940/41, grupos e mata-mata;
     - de 1941/42 a 1949/50, mata-mata;
     - de 1950/51 a 1962/63, dois grupos e final.
   - Código em `coleta/ger-1/antigo.py` e `rsssf_antigo.py`; clubes antigos em `clubes_ger.py`.
2. **Commit:** a fazer, junto com o ned-1, com o ok do Guilherme.
3. **Teste de carga:** "ger-1: 124 edições, 20303 jogos, 135 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - recarregar o `ger-1`. Fases novas, de tipo `mata_mata` (jogo único) e `grupos`:
     - Fase preliminar, eliminatórias, Primeira a Quinta fase;
     - Fase de grupos, com grupos "Grupo 1", "Grupo 2A"...;
     - "Final de grupo", ida e volta, que junta os grupos A e B em 1938/39–1940/41;
     - Oitavas, Quartas, Fase intermediária, Semifinal, Disputa de 3º lugar e Final;
   - **jogos de desempate** (replay) ficam na mesma fase, com "jogo de desempate" na `observacao`;
   - **resultados especiais:**
     - 5 `wo` (sem placar; o vencedor está na `observacao`);
     - 2 `n/p` (não jogados: o 1º jogo de 1902/03 e a final de 1903/04);
     - 1 `abd` (final de 1921/22, interrompida em 1-1);
   - **sem campeonato:** 1914/15–1918/19 e 1944/45–1946/47, com `campeao` vazio e o motivo na `observacao`;
   - **sem campeão:** 1903/04 (final anulada) e 1921/22 (título não atribuído);
   - **clubes de fora da Alemanha de hoje:**
     - Viena 1938–44 (Rapid Viena, Admira Wacker, First Vienna): `AUT`;
     - Praga e Sudetos: `CZE`;
     - Cracóvia, Varsóvia e Posen: `POL`;
     - Estrasburgo: `FRA`;
     - **Mulhouse:** o mesmo clube do `fra-1` (FC Mühlhausen 93 na anexação);
   - **pontos na classificação final:** 2 por vitória, só como resumo da campanha (o título não era por pontos).
5. **Decisões tomadas, com o motivo:**
   - (a) entra só a fase final, onde o título era decidido;
   - (b) a classificação final é o campeão oficial em 1º, o vice em 2º e depois a fase alcançada. Na mesma fase, contam a
     posição no grupo e a campanha. Não existe classificação oficial além de campeão e vice;
   - (c) clube que existe até hoje fica com o nome atual:
     - SpVgg Fürth = Greuther Fürth;
     - 1. SV Jena = Carl Zeiss Jena;
     - TuS Neuendorf = TuS Koblenz;
     - FV Saarbrücken = Saarbrücken;
     - Union Oberschöneweide = Union Berlin;
     - Britannia 1892 = Berliner SV 92;
     - Tasmania Rixdorf = Tasmania Berlin.

     Clube extinto fica com o nome e a cidade da época. O "Union Berlin" de 1952/53 é o Union 06 (Berlim Ocidental);
   - (d) data: onde a Wikipédia tem a ficha da partida, vale a dela. A RSSSF erra em casos conferidos (final de 1941 em
     22/06; Kaiserslautern com dois jogos em 03/07/1949). A diferença fica anotada no relatório;
   - (e) placar: fica o da RSSSF. As diferenças da Wikipédia ficam anotadas no relatório.

   Nada espera o Guilherme.
6. **O que não deu para coletar:**
   - ligas regionais (Oberligen, Gauligen e as de antes);
   - artilheiros da era antiga;
   - gols com autor fora das partidas com ficha na Wikipédia;
   - datas dos jogos de grupo de 1933/34 a 1940/41 (a RSSSF dá só a matriz).
7. **Onde a revisão deve olhar primeiro:**
   - 1947/48: três placares diferentes entre RSSSF e Wikipédia (en). Ficou a RSSSF; conferir no kicker ou na Wikipédia em
     alemão;
   - as duas tabelas de grupo com erro de digitação da RSSSF (1956/57 e 1962/63, explicadas no relatório);
   - a identidade dos clubes que mudaram de nome (lista no item 5c) e o país dos clubes das regiões anexadas.
8. **Próxima tarefa:** `bel-1`.

## 23/11 — coleta Europa: correções da revisão, "ERRADO NO AR" (IT-002 e QE-002)

Para o agente 1 (recarregar o banco e publicar) e o agente de revisão (conferir e fechar os ids).

- **IT-002 (`ita-1`, 1947/48):** Napoli em 21º, declassado ao último lugar por tentativa de corrupção. A observação
  registra que foi 18º em campo. Salernitana, Alessandria e Vicenza sobem para 18º, 19º e 20º; os quatro continuam
  rebaixados. Dicionário `DECLASSADOS` em `coleta/ita-1/importar.py`.
- **QE-002 (`esp-1`, 1960/61, decisão D-19 b):** Athletic Bilbao em 6º e Betis em 7º. É a ordem da RSSSF, do BDFutbol e
  da regra das outras temporadas. Dicionário `ORDEM_RSSSF` em `coleta/esp-1/importar.py`; a `fonte` da classificação
  dessa temporada passa a ser "RSSSF (ordem oficial)".
- Só mudou a `classificacao_final` dessas duas temporadas. A classificação rodada a rodada não mudou.
- Teste de carga: "ita-1: 95 edições, 29244 jogos, 0 clubes novos -> OK"; "esp-1: 95 edições, 27716 jogos, 0 clubes
  novos -> OK".
- **Pedido:** recarregar `ita-1` e `esp-1` e publicar.
- As varreduras do plano (`revisao/tela/varredura.py`, `datas_repetidas.py`) ficam para o fim das correções de cada liga.

## 23/11 — coleta Europa: correções da revisão no Italiano (`ita-1`)

Para o agente 1 (recarregar o banco e publicar) e o agente de revisão (conferir e fechar os ids).

**Corrigidos (13):**
- **IT-001 (1945/46):** Andrea Doria e Sampierdarenese sem "rebaixado" (fundiram-se na Sampdoria). Também sem a marca:
  Ancona, Palermo, Pescara, Salernitana e Siena, clubes da Serie B no torneio misto. O motivo está na observação.
- **IT-003, IT-004, IT-005:** jogos a tavolino com o placar oficial 0-2 e `awd`; o placar de campo vai na observação.
  São Cremonese x Milan (1929/30), Legnano x Lazio (1930/31) e Bari x Genoa (1963/64).
- **IT-006, IT-007:** Torino 3-1 Palermo (1952/53) e Napoli 3-1 Palermo (1962/63). Com eles, as tabelas da Wikipédia
  fecham nessas temporadas.
- **IT-008, IT-009:** datas corrigidas pelo Calendario da Wikipédia it, igual à RSSSF:
  - 622 da lista da revisão, mais 14 de 1945/46 e Brescia x Lecce de 2001/02;
  - **mais 37 de 1933/34, 1934/35 e 1974/75, além da lista:** a lista corrigia uma rodada e deixava a vizinha, e os
    clubes ficavam com 2 jogos no mesmo dia. Em 1974/75 a temporada inteira estava uma semana adiantada;
  - resultado: nenhum clube com 2 jogos no mesmo dia na Serie A (antes, 57 casos);
  - lista em `data/coleta/ita-1/correcoes/datas.csv`, com a fonte e o achado de cada linha.
- **IT-010:** 31 jogos a tavolino ganham `awd`; o placar já era o oficial. Lista em `correcoes/tavolino.csv`.
- **IT-012 (D-18 d):** Bari e Sampierdarenese (1942/43), SPAL e Pro Patria (1954/55) e Messina (2005/06) ficam sem a
  marca, com "rebaixado em campo e readmitido".
- **IT-014 (D-19 a):** ordem entre empatados pela Wikipédia it (classifica avulsa) em 1982/83, 1986/87, 1987/88,
  1988/89, 1989/90, 1991/92 e 1993/94. A `fonte` dessas classificações passa a ser "Wikipédia it (ordem oficial,
  classifica avulsa)".
- **IT-016 (1945/46):** os 8 finalistas com os números do grupo final (14 jogos; Torino 22, Juventus 21...); os outros, com
  os dos grupos.
- **IT-018 (D-04 b):** 27 jogos-desempate (spareggi) de título e de rebaixamento, na fase nova "Desempate"
  (`mata_mata`, fora da tabela):
  - 1931/32, 1942/43, 1951/52, 1957/58, 1960/61, 1963/64 (título: Bologna 2-0 Inter), 1992/93, 1994/95 (com pênaltis),
    1996/97, 2000/01, 2002/03, 2003/04, 2004/05 e 2022/23;
  - os de vaga europeia ficam de fora. O triangular de 1953/54 também fica de fora: a Wikipédia it não traz os placares.

**Não corrigido agora:** IT-017 (campeonatos de 1898 a 1928/29). Pela D-05 entra, mas é coleta nova: está na fila
depois de `bel-1` e `tur-1`.

**Pedidos ao banco e ao painel:**
- recarregar `ita-1` e publicar. Teste de carga: "ita-1: 95 edições, 29271 jogos, 0 clubes novos -> OK" (29.244 da liga
  + 27 desempates);
- **fase "Desempate":** fica fora da classificação e da Corrida. Alguns desempates têm clube da Serie B (Brescia 1951/52,
  Bari 1957/58, Fiorentina 2003/04). Participação e estreia devem vir da `classificacao_final`, não das partidas (como na
  D-21);
- **datas mudaram em 674 jogos:** se o painel guarda alguma coisa por data (Corrida por data, sequências), recalcular.

## 23/11 — coleta Europa: correções da revisão no Espanhol (`esp-1`)

Para o agente 1 (recarregar e publicar) e o agente de revisão (conferir e fechar os ids).

- **QE-001:** critério de desempate fixo, a regra espanhola em todas as temporadas: pontos, confronto direto (pontos e
  saldo entre os empatados, de novo entre os que seguem empatados), saldo de gols e gols pró. Reproduz a ordem oficial em
  todas as 94 temporadas de fase única. Na classificação rodada a rodada (Corrida), o confronto só vale depois de jogados
  todos os jogos entre os empatados; antes, saldo e gols pró. **Muda a `classificacao_rodada` de quase todas as
  temporadas** e o texto do critério em `fases.csv`.
- **QE-003:** Barcelona 1-1 Sevilla de 2003/04 em 03/09/2003, à 00:05 (o "jogo da meia-noite"; antes, 02/09 sem hora).
  Dicionário `DATAS`.
- **QE-004:** Real Madrid x Real Sociedad (2004/05) e Granada x Athletic (2023/24) com a observação do jogo suspenso e
  completado em outro dia. Dicionário `SUSPENSOS`.
- **QE-007 (parte do Espanhol):** observações da classificação em português; as de vaga europeia saem.
  - O tradutor é comum às 8 ligas: `coleta/comum-europa/notas_wiki.py`. Os outros importadores já o usam e cada liga
    entra no pacote quando for reimportada (Inglês, Alemão, Francês e Português vêm nas próximas correções).
  - A nota que só apontava o código de outro clube ("hth_BET=ATH") agora traz o texto da nota apontada
    (`wiki_tabela.py`).
- Teste de carga: "esp-1: 95 edições, 27716 jogos, 0 clubes novos -> OK". **Pedido:** recarregar `esp-1` e publicar.

## 23/11 — coleta Europa: correções da revisão no Inglês (`eng-1`) e nomes da ESPN (RC-004)

Para o agente 1 (recarregar e publicar) e o agente de revisão (conferir e fechar os ids).

- **QE-005:** Sheffield Wednesday 3-1 Aston Villa (1953/54) em 07/11/1953 (antes 07/09).
- **EN-016:** autores dos 37 gols dos 12 jogos em que os gols da ESPN não fecham com o placar, pela ficha do BDFutbol
  (dicionário `GOLS_MANUAIS`, com a url de cada ficha na `fonte` do gol). Com isso a artilharia calculada de 2014/15
  fica Agüero 26, a oficial.
- **QE-006:** árbitro com o nome completo do BDFutbol ("Mike Dean", "David Elleray") em todas as temporadas desde 1960/61.
  Antes era só do football-data, desde 2000/01, em três formatos. Onde a ESPN não tem estádio, entra o do BDFutbol; com
  isso, todos os jogos desde 1960/61 têm estádio. Leitor em `coleta/comum-europa/bdfutbol.py`; páginas em
  `data/coleta/eng-1/bdfutbol/`.
- **EN-004 (D-17 c):** fica Albert Shepherd com 26 em 1905/06; a `fonte` do artilheiro anota que a RSSSF dá Walter White
  com 26 e a biografia dá 25 a Shepherd.
- **QE-007 (parte do Inglês):** observações da classificação em português; as de vaga europeia hipotética saem.
- **RC-004:** "Fernando Morientes", "Sávio" e mais 8 nomes da ESPN em formato de documento ("Goncalves da Silva Ailton"
  -> "Ailton", "Jeronimo Baretto Cacau" -> "Cacau"...) corrigidos em `coleta/comum-europa/nomes_jogadores.py`. A
  correção é aplicada ao gravar o pacote, em todas as ligas; cada liga reimportada leva a correção (Francês, Alemão e
  Português vêm nas próximas correções). A varredura completa dos ~2 mil nomes com 3 palavras ou mais fica como
  pendência.
- Teste de carga: "eng-1: 127 edições, 51330 jogos, 0 clubes novos -> OK". **Pedido:** recarregar `eng-1` e publicar.

## 23/11 — coleta Europa: correções da revisão no Francês (`fra-1`)

Para o agente 1 (carregar e publicar; o Francês ainda não está no site) e o agente de revisão (conferir e fechar os ids).

- **FR-001:** saem 14 rebaixamentos falsos de 1932/33 a 1936/37, 1938/39 e 1966/67.
  - Os clubes da temporada seguinte agora vêm do ogol pelo nome; antes, pelo código não votado.
  - Fusões sem rebaixamento (`FUSOES`): Olympique Lillois e Fives (Lille OSC), Excelsior e RC Roubaix (CORT) em 1938/39;
    Toulouse de 1937 com o Red Star em 1966/67.
  - O Antibes de 1938/39 continua rebaixado (D-18 c).
- **FR-002:** bônus por época. Em 1973/74, 1 ponto para quem marca 3 gols ou mais; em 1974/75 e 1975/76, 1 ponto por
  vitória com 3 ou mais de diferença. As 39 punições falsas sumiram e a Corrida não tem mais pontos negativos.
- **FR-003, FR-004:** Marseille x Racing (1951/52) e Nancy x Marseille (1955/56) com 0-0 e vitória dada no tribunal.
  A observação traz o placar de campo (2-3 e 2-4, invasão de campo).
- **FR-005:**
  - quando o ogol traz outro placar para um jogo da base, fica o da base com a data do ogol; isso volta os 9 placares de
    1946/47;
  - Marseille x Bordeaux (27/10/1946) com vitória do Marseille no tribunal (0-0), como nas tabelas das duas Wikipédias.
    Fica pendente conferir num jornal.
- **FR-006:** Valenciennes x Marseille (1992/93) com derrota para os dois (0-0; em campo, 0-1). O -1 da Wikipédia en não
  entra como punição.
- **FR-007:** Racing 5-1 Stade Français e Stade Français 1-0 Racing (1947/48).
- **FR-008:** volta o Sochaux 4-3 Rennes (1958/59), com a divergência anotada.
- **FR-009:** 41 datas corrigidas: transfermarkt e ogol concordam por 3 dias ou mais. Lista em
  `data/coleta/fra-1/correcoes/datas.csv`. Os 99 casos de 1 a 2 dias ficam pendentes.
- **FR-010:** Le Havre 2008/09 sem a punição que só a RSSSF trazia (26 pontos).
- **FR-011 e FR-019:**
  - Onnis empatado na artilharia de 1979/80 e Garande na de 1983/84;
  - Bokšić com 23 gols em 1992/93 (D-17 b);
  - nomes de jogo: Thadée Cisowski, Sékou Touré, Abegglen, Mercier, Koranyi, Kargu, Pauleta e diacríticos.
- **FR-012 (D-24 a):** clube novo "Toulouse FC (1937)" (1946/47-1966/67), separado do Toulouse de 1970.
- **FR-013 (D-24 b):** Lyon OU junto do Lyon e SO Montpellier separado, como estavam.
- **FR-014:** observações em português; os códigos soltos ("OL", "OM", "NIC") viraram o texto da nota apontada.
- **FR-015:** observação nos rebaixamentos fora de campo: 1990/91 Bordeaux, Brest e Nice (DNCG), 1993/94 Marseille
  (VA-OM), 2000/01 Toulouse e 2016/17 Bastia.
- **FR-016:** texto do tribunal com o placar dado e o de campo.
- **FR-017:** as 4 dúvidas anotadas em `EXPLICACOES`; fica a base até conferir num jornal.
- **FR-018:** critério de desempate por época.
  - Média de gols até 1961/62: a Wikipédia fr a cita em todas as temporadas até aí e em nenhuma depois.
  - Saldo desde 1962/63, com o confronto direto como último critério.
  - 1953/54 fica pela média: Nancy 12º, Metz 13º.
- **FR-020:** Antibes 1932/33 com a observação "excluído da final por suborno; não há 3º lugar oficial".
- **FR-021:** "Évian".
- **FR-022:** docstring e relatório sem o árbitro do football-data (a França não tem).
- Teste de carga: "fra-1: 88 edições, 30466 jogos, 2 clubes novos -> OK". Os 2 novos são "Évian" e "Toulouse FC (1937)".
- **Pedido:** carregar `fra-1`.

## 23/11 — coleta Europa: correções da revisão no Alemão (`ger-1`)

Para o agente 1 (recarregar e publicar) e o agente de revisão (conferir e fechar os ids).

- **DE-001:** Arminia Bielefeld 1971/72 com 0 pontos (ajuste -19; dicionário `PUNICOES`).
- **DE-002:** critério do regulamento por época: média de gols até 1968/69, saldo desde 1969/70. **Muda a
  `classificacao_rodada`** das temporadas em que o critério antigo era outro.
- **DE-003:** 103 datas corrigidas (transfermarkt e RSSSF concordam). Inclui o Schalke x Düsseldorf de 1980/81, que
  estava no achado e não na lista. Nenhum clube com 2 jogos no mesmo dia. Lista em
  `data/coleta/ger-1/correcoes/datas.csv`.
- **DE-004:** os 3 casos em dúvida ficam como estão (pendência).
- **DE-005:** 5 jogos de tribunal com `awd` e o placar de campo na observação (1970/71, 1976/77, 1992/93, 1994/95,
  2010/11).
- **DE-006 e DE-013:** observação na edição (Hertha 1964/65, Arminia 1971/72, Dresden 1994/95, 3º lugar dividido em
  1979/80).
- **DE-007:** observações em português; o "S04" virou o texto da nota.
- **DE-008:** nomes de jogo dos artilheiros (Aílton, Élber, Toni, Grafite, Gómez, Kane...).
- **DE-009:** 44 nomes da ESPN acertados no código comum (`nomes_jogadores.py`): Marcelinho, Ewerthon, Cacau, Štajner...
- **DE-010 e DE-011:** autores dos gols.
  - RSSSF de 1963/64 a 1998/99: 33.151 gols, nos jogos em que a soma fecha (cerca de 97%).
  - Ficha do ogol para 1999/00, 2000/01 e os jogos em que a ESPN falta ou não fecha: 991 gols.
  - Sem autor ficam 548 jogos com gol, a maioria até 2000/01; de 2010/11 em diante sobram 13 (eram 36).
- **DE-012 (D-04 a):** nota da Relegation na `observacao` da edição, nas 28 temporadas, pela Wikipédia de (jogos e quem
  ficou com a vaga).
- **DE-014:** fechado com a era antiga (1902/03-1962/63), já no GitHub.
- Teste de carga: "ger-1: 124 edições, 20303 jogos, 0 clubes novos -> OK". **Pedido:** recarregar `ger-1` e publicar.
- **Pedido (todas as correções de hoje: `ita-1`, `esp-1`, `eng-1`, `fra-1`, `ger-1`, `por-1`):** depois de recarregar,
  rodar as varreduras do plano (`python -I revisao/tela/varredura.py` e `datas_repetidas.py`, com a lista de
  competições trocada). Elas leem o banco.

## 23/11 — coleta Europa: correções da revisão no Português (`por-1`)

Para o agente 1 (recarregar e publicar) e o agente de revisão (conferir e fechar os ids).

- **PT-002:** Benfica 1-2 Sporting (1994/95) de volta (sai a correção para 2-0). Sporting 55 pontos, Benfica 47; as
  posições não mudam.
- **PT-003:** 1944/45 com a ordem da RSSSF: vice Sporting, 6º Olhanense, 7º Estoril.
- **PT-004 (D-20 b):** Braga x Benfica (1986/87) com derrota para os dois (1-1 em campo). Benfica 48 e campeão; Braga 25 e
  11º. As posições 9º a 13º seguem a Wikipédia pt.
- **PT-005 (D-19 c):** 2005/06 com 13º Naval e 14º Académica.
- **PT-006 (D-20 a):** Porto 2007/08 com 75 pontos e a observação da devolução em 2017; União de Leiria com -3 e
  observação.
- **PT-007:** Benfica 2-1 Espinho e Espinho 2-0 Benfica (1980/81).
- **PT-009:** fica a decisão do ogol no CUF x Vitória de Setúbal (a ficha registra "derrota administrativa"); o texto
  do motivo foi corrigido.
- **PT-010 e PT-011:** 29 datas corrigidas: 26 em que o football-data e o transfermarkt concordam contra o ogol, e 3
  impossíveis (1979/80, 1993/94, 1997/98). Os casos de 1938/39 e 1939/40 ficam pendentes.
- **PT-012 e PT-013:** Seferović com 23 gols (2018/19); "Luis Suárez" sem o travessão.
- **PT-014 e PT-015:** observações em português, e os códigos ("PAÇ", "BRA") viraram o texto da nota.
- **PT-016, PT-017 e PT-018:** observação nos rebaixamentos fora da zona (1950/51, 1961/62, 1973/74, 1997/98 Leça e
  Chaves, 2005/06, 2007/08, 2008/09, 2019/20), no Estrela da Amadora de 2023/24 (refundação, D-24 c) e no SL Elvas de
  1946/47 (fusão, D-24 d).
- **PT-019:** autores dos gols de 1999/00 a 2005/06.
  - RSSSF: 4.385 gols.
  - Ficha do ogol: 699 gols, para 2001/02 (que a RSSSF não traz) e os jogos em que a ESPN falha (2010/11 caiu de 257 para
    27 jogos sem autor).
- **PT-020:** não feito. Árbitro e público pelo transfermarkt são umas 11 mil páginas; fica como pendência.
- Teste de carga: "por-1: 92 edições, 20978 jogos, 0 clubes novos -> OK". **Pedido:** recarregar `por-1` e publicar.

## 23/11 — coleta Europa: Holandês e Escocês com as observações em português e os nomes da ESPN

Para o agente 1 (recarregar e publicar).

- `ned-1` e `sco-1` reimportados com o tradutor comum das notas da Wikipédia (`notas_wiki.py`) e os nomes da ESPN
  acertados (`nomes_jogadores.py`). Mudam só a `observacao` da `classificacao_final` e o `jogador` de alguns gols e
  cartões (ex.: "Rodrigues Dos Santos Cristiano" -> "Cristiano").
- Teste de carga: "ned-1: 138 edições, 21878 jogos, 0 clubes novos -> OK"; "sco-1: 129 edições, 33076 jogos, 0 clubes
  novos -> OK".
- **Resumo do dia (revisão profunda, plano da coleta Europa):** corrigidos todos os ids do plano, menos:
  - IT-017: campeonatos italianos de 1898 a 1928/29. É coleta nova e está na fila depois de `bel-1` e `tur-1`.
  - PT-020: árbitro e público do Português (11 mil páginas do transfermarkt).
  - Os que esperam terceira fonte, todos anotados nas pendências de cada liga:
    - DE-004;
    - os 99 casos de 1 a 2 dias do FR-009;
    - FR-017;
    - a vitória do Marseille sobre o Bordeaux em 1946/47 (FR-005);
    - PT-010 de 1938/39 e 1939/40.

## Recado de fim de coleta — bel-1 — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Belga, a 1ª divisão de 1895/96 a 2025/26, sem 1914/15–1918/19, 1939/40–1940/41 e
   1944/45 (guerras):
   - 123 temporadas, 28.712 jogos, 81 clubes;
   - 12.031 gols com autor e 18.167 cartões (ESPN, 2006/07+, menos 2011/12–2014/15, em que a ESPN não tem lances);
     estatísticas por time (football-data, 1995/96+);
   - artilheiros (RSSSF) desde 1945/46;
   - títulos: Anderlecht 34, Club Brugge 20, Union Saint-Gilloise 12, Standard 10, Beerschot 7.

   Fontes:
   - **ogol:** base dos jogos de 1960/61 em diante (data e rodada); o clube vai pelo código do ogol, porque os nomes do
     calendário não são confiáveis na Bélgica;
   - **matriz de resultados da Wikipédia:** base dos jogos até 1959/60 (sem data nem rodada) e conferência depois;
   - **RSSSF:** tabelas finais até 2007/08 (`belghist.html`), campeões e artilheiros;
   - **engsoccerdata e football-data:** 1995/96+;
   - **ESPN;**
   - **Wikipédia:** tabelas da fase regular e dos play-offs (com os pontos de partida).

   Conferência:
   - de 1960/61 em diante: 55 temporadas sem divergência e 11 com divergência, todas explicadas no relatório (erros de
     digitação da RSSSF ou da Wikipédia, Club e Cercle trocados na RSSSF em 1981/82, linhas deslocadas na RSSSF em
     1999/00);
   - antes de 1960/61, a soma dos jogos da matriz da Wikipédia muitas vezes não fecha com a tabela da RSSSF: em 36
     temporadas (121 linhas), a classificação final fica com os números publicados e a observação dá a soma dos jogos.
2. **Commit:** no GitHub (ver git log; feito com a autorização do Guilherme de 23/11).
3. **Teste de carga:** "123 edições, 28712 jogos, 81 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `bel-1`. País novo: Bélgica, `BEL` (`paises.csv` do pacote);
   - **fases:**
     - "Liga" até 2008/09;
     - "Fase regular", "Play-off do título", "Play-off europeu" (grupos A e B, e "Final" ou "Semifinal e final") e
       "Play-off de rebaixamento" de 2009/10 em diante;
     - "Desempate" (título de 2008/09, Standard x Anderlecht);
     - "Grupos", "Torneio final" e "Final" de 1898/99 a 1903/04 (menos 1900/01);
   - **pontos do play-off:**
     - a classificação final segue o play-off do título, depois a fase regular e o play-off de rebaixamento;
     - os `pontos` são os oficiais (metade da fase regular, arredondada para cima, mais os do play-off);
     - `ajuste_pontos` = oficiais menos a soma de todos os jogos. O painel não deve recalcular os pontos pela soma dos
       jogos nesses anos;
   - **clubes da 2ª divisão no play-off europeu (2016/17+):** entram nos jogos, mas não na classificação final;
   - **temporadas de grupos (1898/99, 1899/00, 1901/02, 1902/03, 1903/04):**
     - só os jogos finais e de desempate (7 jogos);
     - a classificação final soma grupos, torneio final e esses jogos;
     - não há posição oficial além do campeão e do torneio final;
   - **sem data em 9.337 jogos e sem rodada em 10.254** (todos antes de 1960/61): sem Corrida nesses anos;
   - **Lommel (2002/03) e Mouscron (2009/10):** saíram no meio da temporada e os jogos foram anulados. Ficam no fim,
     zerados, como "rebaixado";
   - **2019/20 interrompida:** 232 jogos, Club Brugge campeão;
   - **25 jogos `awd`:** W.O. e jogos decididos pela federação;
   - escudos: calendários do ogol em `data/cache/ogol-bel-1/`.
5. **Decisões tomadas, com o motivo:**
   - (a) clube pela matrícula da federação (como a Wikipédia):
     - os três Beerschot, os dois Seraing, os dois Mouscron e os dois Lommel ficam separados;
     - também separados: KSK Beveren e Waasland-Beveren, AS Oostende e KV Oostende, RWD Molenbeek e RWDM;
     - Boom FC e Rupel Boom são um clube só (mesma matrícula, mesmo artigo na Wikipédia);
   - (b) antes de 1960/61, quando a matriz não fecha, valem os números da tabela publicada. É o mais fiel ao campeonato:
     a matriz da Wikipédia foi montada depois e tem trocas de linha e placares de nota de rodapé;
   - (c) 1995/96, Eendracht Aalst: perdeu por 0-5, só para ele, os jogos com Seraing e Sint-Truiden. Os adversários
     ficaram com o resultado de campo, como nas duas tabelas;
   - (d) placares do ogol corrigidos quando 3 ou mais fontes concordam contra ele:
     - 1994/95, Aalst x Mechelen 1-1;
     - 2008/09, Lokeren x Roeselare 2-1;
     - 2024/25, Antwerp x Beerschot 5-0;
     - 1995/96, Seraing x Molenbeek 0-1;
   - (e) os jogos de acesso e rebaixamento contra clubes da 2ª divisão até 2008/09 ficam de fora.

   Nada espera o Guilherme.
6. **O que não deu para coletar:**
   - data e rodada antes de 1960/61;
   - os jogos dos grupos de 1898/99 a 1903/04;
   - autores dos gols antes de 2006/07, de 2011/12 a 2014/15 e nos play-offs: jogo a jogo, pela ficha do ogol;
   - artilheiros antes de 1945/46.
7. **Onde a revisão deve olhar primeiro:**
   - as 36 temporadas antes de 1960/61 com os números da tabela publicada, com uma terceira fonte jogo a jogo (nl/fr
     Wikipédia, jornais da época);
   - os 4 placares corrigidos;
   - a identidade dos clubes (Beerschot, Seraing, Boom);
   - a classificação final da era dos play-offs.
8. **Próxima tarefa:** `tur-1` (Turquia), depois IT-017 (Itália 1898-1929).

## Recado de fim de coleta — tur-1 — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Turco, a 1ª divisão nacional de 1959 a 2025/26 (Millî Lig, 1. Lig e Süper Lig):
   - 68 temporadas, 20.068 jogos, 76 clubes;
   - 13.811 gols com autor e 23.395 cartões (ESPN, 2006/07+, menos 2011/12–2014/15, em que a ESPN quase não tem
     lances); estatísticas por time (football-data, 1994/95+);
   - artilheiros (RSSSF) em todas as temporadas;
   - títulos: Galatasaray 26, Fenerbahçe 19, Beşiktaş 14, Trabzonspor 7, Bursaspor 1, İstanbul Başakşehir 1.

   Fontes:
   - **ogol:** base dos jogos (data e rodada); o clube vai pelo código do ogol, porque os nomes do calendário não são
     confiáveis nas temporadas antigas;
   - **RSSSF:** tabelas finais até 1996/97 (`turkhist.html`, com os grupos de 1959 e 1962/63), campeões e artilheiros;
   - **Wikipédia:** tabelas e matriz de resultados (conferência jogo a jogo);
   - **engsoccerdata e football-data:** 1994/95+;
   - **ESPN.**

   Conferência: 58 temporadas sem divergência e 10 com divergência, todas explicadas no relatório (erros de digitação nas
   tabelas, tabela da RSSSF de 1960/61 com números trocados, Samsunspor em duas linhas na RSSSF em 1988/89).
2. **Commit:** no GitHub (ver git log).
3. **Teste de carga:** "68 edições, 20068 jogos, 76 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `tur-1`. País novo: Turquia, `TUR` (`paises.csv` do pacote);
   - **temporada de 1959:** o rótulo é "1959" (não "1958/59"), com `ano_inicio` = `ano_fim` = 1959;
   - **fases:**
     - "Liga" na maioria das temporadas;
     - 1959: "Grupos" (Grupo Vermelho e Grupo Branco) e "Final" (Fenerbahçe x Galatasaray, ida e volta);
     - 1962/63: "Grupos" e "Grupo final". O grupo de classificação não tem os jogos: está só em `tabelas_publicadas`;
     - 2011/12: "Fase regular", "Play-off do título" e "Play-off europeu";
   - **classificação de 1959 e 1962/63:**
     - números somados de todas as fases;
     - em 1962/63 os pontos somados põem o Beşiktaş (68) acima do campeão Galatasaray (67), porque o título saiu do grupo
       final. Use a `posicao`, não os pontos;
   - **2011/12:** os `pontos` dos 4 do play-off do título são os oficiais (metade da fase regular mais os do play-off).
     `ajuste_pontos` = oficiais menos a soma de todos os jogos;
   - **sem rodada em 490 jogos** (grupos de 1959 e 1962/63, play-offs de 2011/12): sem Corrida nesses jogos;
   - **91 jogos `awd`:**
     - os 18 do Samsunspor depois do acidente do ônibus (1988/89; ele não caiu);
     - os 34 do Ankaraspor, rebaixado pela federação em outubro de 2009;
     - os de Hatayspor e Gaziantep FK depois do terremoto de fevereiro de 2023 (saíram e não caíram);
     - W.O. e outros decididos pela federação;
   - escudos: calendários do ogol em `data/cache/ogol-tur-1/`.
5. **Decisões tomadas, com o motivo:**
   - (a) **escopo:** a liga nacional, de 1959 em diante, porque a federação conta os títulos a partir daí;
   - (b) **Kayseri, pela linhagem legal** (como na Wikipédia):
     - o Kayserispor de 1966 trocou de nome, escudo e cores com o Erciyesspor em 2004;
     - os anos 1973/74–1997/98 estão como Kayseri Erciyesspor;
     - o Kayserispor de hoje começa em 2004/05;
   - (c) **mesmo clube, chave única:**
     - Ankaraspor e Osmanlıspor;
     - Şeker Hilal e Şekerspor;
     - Hacettepe e Gençlerbirliği OFTAŞ;
     - PTT Ankara e Türk Telekomspor;
     - Karagümrük e Fatih Karagümrük;
   - (d) **clubes diferentes, chaves separadas:**
     - Malatyaspor e Yeni Malatyaspor;
     - Gaziantepspor e Gaziantep FK;
     - Erzurumspor e BB Erzurumspor;
   - (e) **6 jogos do ogol corrigidos:** 3 em 2001/02 (placar e mando) e 3 em 2005/06. Em todos, football-data e
     engsoccerdata concordam contra o ogol e a tabela fecha.
6. **O que não deu para coletar:**
   - os jogos do grupo de classificação de 1962/63;
   - autores dos gols antes de 2006/07 e de 2011/12 a 2014/15: jogo a jogo, pela ficha do ogol.
7. **Onde a revisão deve olhar primeiro:**
   - a decisão do Kayseri;
   - os placares em que só a matriz da Wikipédia contesta o ogol antes de 1994/95;
   - o grupo final de 1962/63 (6 clubes com diferença);
   - os 6 jogos corrigidos.
8. **Próxima tarefa:** IT-017 (Itália 1898-1929).

**Para o Guilherme decidir (não trava nada):**
- O Beşiktaş conta 16 títulos e aqui são 14: as Federasyon Kupası de 1956/57 e 1957/58 ficaram fora.
- O Galatasaray e o Fenerbahçe também reivindicam títulos anteriores a 1959.
- Esses campeonatos podem entrar como era antiga, como na Holanda e na Alemanha.

## Recado de fim de coleta — ita-1 (era antiga, IT-017) — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Italiano antes da Serie A, de 1898 a 1928/29, no mesmo slug `ita-1` (decisão D-05a do
   Guilherme: as edições oficiais, com grupos regionais e finais):
   - 29 edições, 5.458 jogos, 170 clubes nessa era (113 deles novos no cadastro);
   - 27 gols com autor (fichas das finais); estádio em 89 jogos, árbitro em 96;
   - o pacote `ita-1` fica com 124 edições, 34.729 jogos e 191 clubes.

   Títulos, agora iguais à contagem oficial:
   - Juventus 36, Inter 21, Milan 19, Genoa 9, Bologna 7, Torino 7, Pro Vercelli 7, Casale 1, Novese 1;
   - antes, o painel mostrava Juventus 34, Inter 19, Milan 16, Genoa e Pro Vercelli 0.

   Fonte:
   - **Wikipédia em italiano, artigo de cada edição.** Cada grupo traz a classificação (o modelo `{{Calcio X}}`
     identifica o clube), o "Calendario" (jogos com data e rodada) ou só o "Tabellone" (matriz, sem data), e as fichas
     das finais;
   - **campeão** pelo albo d'oro oficial.

   Conferência: das classificações de grupo, 101 fecham com os jogos e 37 diferem. Quase todas diferem em 1 ou 2 gols,
   ou num jogo que o calendário da Wikipédia não traz; estão listadas no relatório.
2. **Commit:** no GitHub (ver git log).
3. **Teste de carga:** "124 edições, 34729 jogos, 122 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - recarregar o `ita-1`;
   - **temporadas da era antiga:**
     - "1898" a "1909" (ano único);
     - "1909/10" a "1928/29";
     - em 1921/22, **duas edições**: "1921/22 (FIGC)" (campeão Novese) e "1921/22 (CCI)" (campeão Pro Vercelli);
   - **sem campeão em 1926/27:** título revogado do Torino; `campeao` vazio, com o motivo na `observacao`;
   - **1914/15:** interrompido pela guerra e dado ao Genoa depois;
   - **fases:** com o nome da época, traduzido ("Liga Norte · Grupo A", "Torneio do Centro-Sul · Seção toscana",
     "Final nacional"). São 88 combinações de fase e grupo; o painel deve aceitar fase com grupo vazio e muitos grupos;
   - **classificação final das edições antigas:**
     - montada: campeão em 1º, depois a fase alcançada e a posição no grupo;
     - números somados de todas as fases;
     - não há classificação oficial além do campeão (está na `observacao`);
   - **713 jogos sem data** (só no Tabellone) e muitos sem rodada: sem Corrida nesses;
   - **153 jogos `awd`:** resultados "a tavolino";
   - **1 clube suíço:** o Chiasso (`SUI`), que jogou o campeonato de 1914/15;
   - escudos: os clubes antigos não estão no ogol; o modelo `{{Calcio X}}` da Wikipédia it leva ao artigo do clube.
5. **Decisões tomadas, com o motivo:**
   - (a) **só as edições oficiais do albo d'oro:**
     - 1908 é o "Campionato Italiano" (só jogadores italianos);
     - 1909 é o "Campionato Federale";
     - os torneios paralelos não contados desses dois anos ficam de fora;
   - (b) **identidade pelo modelo da Wikipédia it**, que separa entidades diferentes: o Hellas de 1907-1918 não é o
     Hellas Verona; o Liguria FBC de antes de 1915 não é o AC Liguria dos anos 1930; os dois Messina antigos ficam
     separados;
   - (c) **mesmo clube, chave de sempre:**
     - Internaples e Napoli (renomeação de 1926);
     - Salernitanaudax e Salernitana;
     - La Dominante e Sampierdarenese/Liguria;
     - Anconitana e Ancona;
     - Ambrosiana e Inter;
     - Genova 1893 e Genoa;
   - (d) os torneios paralelos não oficiais de 1908 e 1909 foram baixados, mas não entram.

   Nada espera o Guilherme.
6. **O que não deu para coletar:**
   - data dos 713 jogos que só estão no Tabellone;
   - autores dos gols fora das finais;
   - 1 jogo de 1924/25 (Cavese x Salernitana) com a célula da Wikipédia misturada a uma nota.

   Fontes para completar: RSSSF (`italhist98-25.html` e `ital24`…`ital29`, baixadas em
   `data/coleta/ita-1/rsssf-antigo/`; até 1909 traz jogos com data, depois só tabelas) e o Almanacco Illustrato.
7. **Onde a revisão deve olhar primeiro:**
   - as 37 classificações que diferem dos jogos;
   - a identidade dos clubes antigos (`clubes_ita.MODELOS_IT`);
   - a classificação final montada das edições com Norte e Centro-Sul.
8. **Próxima tarefa:** a fila da coleta Europa está vazia. Opções para o Guilherme: era antiga turca (antes de 1959),
   DDR-Oberliga como `gdr-1` (D-05b) e EN-016.

## 24/11/2026 — coleta Europa: recado completo ao agente 1 (estado das 10 ligas)

Para o agente 1 (banco e painel). Resume o que mudou desde a última carga (22/11) e o que falta fazer. Os detalhes de cada
liga estão nos recados de fim de coleta acima e em `coleta/comum-europa/documentacao/<slug>.md`.

### 1. O que fazer

- **Carregar e liberar no seletor (Europa) duas ligas novas:**
  - `bel-1`: país novo, Bélgica (`BEL`);
  - `tur-1`: país novo, Turquia (`TUR`).
- **Recarregar as outras 8,** que mudaram em 23 e 24/11:
  - `eng-1`, `esp-1`, `ita-1`, `ger-1`, `fra-1`, `por-1`: correções da revisão profunda;
  - `ned-1`, `sco-1`: observações em português e nomes de jogadores da ESPN acertados;
  - `ita-1` também ganhou a era antiga (1898 a 1928/29, IT-017).
- Todas as 10 estão no GitHub (último commit da coleta Europa: ebbdfc0). Todas vão até 2025/26 e passaram no
  `testar_carga.py`.

### 2. As 10 ligas hoje

| Liga | Edições | Período | Jogos | Clubes | Mais títulos |
|---|---|---|---|---|---|
| `eng-1` Inglês | 127 | 1888/89–2025/26 | 51.330 | 65 | Liverpool 20, Manchester United 20, Arsenal 14 |
| `esp-1` Espanhol | 95 | 1928/29–2025/26 | 27.716 | 63 | Real Madrid 36, Barcelona 29, Atlético 11 |
| `ita-1` Italiano | 124 | 1898–2025/26 | 34.729 | 191 | Juventus 36, Inter 21, Milan 19 |
| `ger-1` Alemão | 124 | 1902/03–2025/26 | 20.303 | 194 | Bayern 35, Nuremberg 9, Dortmund 8 |
| `fra-1` Francês | 88 | 1932/33–2025/26 | 30.466 | 77 | PSG 14, Saint-Étienne 10, Olympique de Marseille 9 |
| `por-1` Português | 92 | 1934/35–2025/26 | 20.978 | 73 | Benfica 38, Porto 31, Sporting 21 |
| `ned-1` Holandês | 138 | 1888/89–2025/26 | 21.878 | 93 | Ajax 36, PSV 27, Feyenoord 16 |
| `sco-1` Escocês | 129 | 1890/91–2025/26 | 33.076 | 46 | Celtic 56, Rangers 54 (+1 dividido em 1890/91) |
| `bel-1` Belga | 123 | 1895/96–2025/26 | 28.712 | 81 | Anderlecht 34, Club Brugge 20, Union SG 12 |
| `tur-1` Turco | 68 | 1959–2025/26 | 20.068 | 76 | Galatasaray 26, Fenerbahçe 19, Beşiktaş 14 |

Contagem de títulos:
- igual à oficial em todas as ligas. Exceção: o título dividido do Escocês em 1890/91, explicado no recado da `sco-1`;
- no Turco, a contagem começa em 1959, como a federação (ver o item 5).

### 3. O que o painel precisa aceitar (resumo de todos os recados)

**Rótulos de temporada fora do padrão "AAAA/AA":**
- `ita-1`: "1898" a "1909" (ano único);
- `ita-1`: em 1921/22, duas edições, "1921/22 (FIGC)" e "1921/22 (CCI)";
- `tur-1`: "1959".

**Edições sem campeão:** `campeao` vazio e motivo na `observacao`.
- `ita-1`: 1926/27 (revogado do Torino) e 2004/05 (revogado da Juventus);
- `ger-1`: 1903/04 e 1921/22.

**Classificação final montada, com números somados de todas as fases.** Use a `posicao`, não os pontos:
- `bel-1` 1898/99–1903/04;
- `tur-1` 1959 e 1962/63 (em 1962/63 o Beşiktaş soma mais pontos que o campeão Galatasaray);
- as eras antigas de `ita-1`, `ned-1` e `ger-1`.

**Pontos oficiais diferentes da soma dos jogos** (`ajuste_pontos`), com o play-off do título começando com a metade dos
pontos da fase regular:
- `bel-1` 2009/10+;
- `tur-1` 2011/12.

O painel não deve recalcular os pontos pela soma dos jogos nesses anos.

**Jogos sem data ou sem rodada:** sem Corrida nesses jogos.
- `bel-1`: 9.337 sem data e 10.254 sem rodada (antes de 1960/61);
- `ita-1`: 713 sem data (era antiga, só na matriz da Wikipédia);
- `tur-1`: 490 sem rodada;
- `eng-1` e `sco-1`: rodada vazia nas temporadas sem rodadas fixas.

**Fases novas com grupo:**
- `ita-1` antigo: 88 combinações de fase e grupo ("Liga Norte · Grupo A", "Torneio do Centro-Sul · Seção toscana");
- `bel-1`: "Fase regular", "Play-off do título", "Play-off europeu", "Play-off de rebaixamento";
- `tur-1`: "Grupos", "Grupo final", "Play-off do título", "Play-off europeu".

**Jogos `awd` (decididos fora de campo, com o placar oficial):**
- `bel-1`: 25;
- `tur-1`: 91 (acidente do Samsunspor em 1989, Ankaraspor em 2009/10, terremoto de 2023);
- `ita-1` antigo: 153 ("a tavolino").

**Clube de outra divisão nos jogos:** no `bel-1`, os clubes da 2ª divisão no play-off europeu (2016/17+) entram nos jogos,
mas não na classificação final.

**Clubes excluídos no meio da temporada:** `bel-1` Lommel 2002/03 e Mouscron 2009/10, no fim da classificação, zerados,
como "rebaixado".

**Clube de outro país:**
- `ita-1`: Chiasso (`SUI`, 1914/15), que precisa do país Suíça no banco;
- o país vem no `clubes.csv` (o `paises.csv` do Italiano está vazio).

**Escudos:** os calendários do ogol estão em `data/cache/ogol-<slug>/`. Os clubes antigos do Italiano não estão no ogol; o
modelo `{{Calcio X}}` da Wikipédia em italiano leva ao artigo de cada um.

### 4. Nomes de clube

- Todos os nomes novos foram conferidos no banco e nos outros pacotes; nenhum se repete:
  - Bélgica: 81 clubes;
  - Turquia: 76 clubes;
  - Itália antiga: 113 clubes.
- Clubes de nome comum com sufixo, para não colidir:
  - "Hellas Verona (1907)": o Hellas de 1907-1918, outro clube;
  - "Piemonte FC";
  - "Messina FC" e "Messina SC".

### 5. Decisão que espera o Guilherme (não trava a carga)

- **Turquia antes de 1959:**
  - o Türkiye Futbol Şampiyonası (1924-1951), a Millî Küme (1937-1950) e a Federasyon Kupası (1956/57 e 1957/58)
    ficaram fora;
  - o Beşiktaş conta 16 títulos (com as duas Federasyon Kupası); a federação, 14;
  - a coleta vai montar essas edições como era antiga, seguindo a regra D-09 (a da federação): campeão de cada edição
    na classificação e na observação, mas `campeao` vazio, para não mudar a contagem oficial. Se o Guilherme decidir
    contar, basta preencher o `campeao`.

### 6. Próximos passos da coleta Europa

- Na ordem pedida pelo Guilherme em 24/11:
  1. a era antiga turca;
  2. a DDR-Oberliga como `gdr-1` (D-05b);
  3. o EN-016 (12 jogos do Inglês sem autor dos gols).
- Depois, as próximas ligas, a combinar com o Guilherme.

## Recado de fim de coleta — tur-1 (era antiga) — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Os campeonatos turcos de antes da liga nacional, no mesmo slug `tur-1` (pedido do Guilherme em
   24/11):
   - Türkiye Futbol Şampiyonası (1924–1951, 16 edições);
   - Millî Küme (1937–1950, 11 edições);
   - Federasyon Kupası (1956/57 e 1957/58);
   - nessa era: 29 edições, 903 jogos, 120 clubes (93 novos no cadastro), 80 gols com autor;
   - o pacote `tur-1` fica com 97 edições, 20.971 jogos e 92 clubes.

   **Correção do que eu disse no recado completo de hoje:**
   - a federação **reconhece as duas Federasyon Kupası** como campeonato desde 2002;
   - o Beşiktaş tem 16 títulos oficiais, não 14;
   - agora o pacote dá Galatasaray 26, Fenerbahçe 19, Beşiktaş 16, Trabzonspor 7, a contagem oficial.

   Fontes:
   - **Wikipédia (en), artigo de cada edição:**
     - fichas de jogo, com data, local e árbitro;
     - matriz de resultados da Millî Küme;
     - eliminatórias e grupo final da Federasyon Kupası;
   - **RSSSF (`turkhist.html`):** tabelas, para conferência e pontos oficiais.

   Conferência: 30 tabelas fecham com os jogos e 13 diferem (1 a 3 gols, W.O. contados de outro jeito); estão explicadas
   no relatório.
2. **Commit:** no GitHub (ver git log).
3. **Teste de carga:** "97 edições, 20971 jogos, 92 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - recarregar o `tur-1`;
   - **rótulos de temporada:**
     - "1924 (Şampiyonası)" … "1951 (Şampiyonası)";
     - "1937 (Millî Küme)" … "1950 (Millî Küme)";
     - "1956/57 (Federasyon Kupası)" e "1957/58 (Federasyon Kupası)";
     - em 1940, 1941 e 1944 a 1947 há duas edições no mesmo ano;
   - **campeão:**
     - só nas duas Federasyon Kupası;
     - no Şampiyonası e na Millî Küme, `campeao` vazio, com o vencedor na `observacao` da edição e da 1ª linha da
       classificação ("título não reconhecido pela federação"). Regra D-09: seguir a federação;
   - **sistema de pontos:**
     - 3-2-1 (vitória, empate, derrota) na maior parte;
     - 2-1-0 na Millî Küme de 1943 e 1944, nos grupos finais de 1944 e 1947 e na Federasyon Kupası;
     - na Millî Küme os pontos são os da RSSSF (há W.O. sem ponto), e a diferença para a soma dos jogos fica em
       `ajuste_pontos`;
     - `pontos_vitoria` da edição diz o sistema;
   - **classificação final do Şampiyonası e da Federasyon Kupası:** montada (vencedor, vice, grupo final e fase alcançada),
     com números somados de todas as fases;
   - **sem data em 721 dos 903 jogos** (matrizes e eliminatórias) e **sem rodada em todos:** sem Corrida nessa era.
5. **Decisões tomadas, com o motivo:**
   - (a) **títulos pela federação (D-09):** a federação reconhece a Federasyon Kupası, mas não o Şampiyonası nem a Millî
     Küme;
   - (b) **identidade pelo alvo do link da Wikipédia,** nos nomes forçados dos anos 1930: Alsancak = Altay, Ateşspor =
     İzmirspor, AS-FA Gücü = Ankaragücü, Harbiye = Harp Okulu;
   - (c) **nomes só de cidade** ("Edirne", "Trabzon"), como a Wikipédia chama o representante da cidade em 1924–1935:
     clubes à parte.
6. **O que não deu para coletar:**
   - data dos jogos das matrizes e das eliminatórias;
   - autores dos gols fora das fichas.
7. **Onde a revisão deve olhar primeiro:**
   - as 13 tabelas que diferem;
   - a decisão de não contar o Şampiyonası e a Millî Küme (Fenerbahçe e Galatasaray reivindicam esses títulos; a
     federação tem uma comissão sobre isso desde 2023);
   - os nomes só de cidade de 1924–1935.
8. **Próxima tarefa:**
   - DDR-Oberliga como `gdr-1` (D-05b);
   - depois o EN-016.

## Recado de fim de coleta — gdr-1 — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato da Alemanha Oriental, competição à parte, como decidido na D-05b:
   - o campeonato da zona soviética: 1948 e 1949, mata-mata entre os campeões estaduais;
   - a DDR-Oberliga, de 1949/50 a 1990/91 (a última como NOFV-Oberliga, já depois da reunificação);
   - 44 edições, 8.062 jogos, 52 clubes, 43 artilheiros;
   - títulos (43, como a RSSSF): BFC Dynamo 10, Dynamo Dresden 8, Vorwärts Frankfurt/Oder 6, Carl Zeiss Jena 3,
     1. FC Magdeburg 3, Erzgebirge Aue 3, FSV Zwickau 2, Hallescher FC 2, Chemie Leipzig 2, Rot-Weiß Erfurt 2, Chemnitzer
     FC 1, Hansa Rostock 1.

   Fontes:
   - **RSSSF:** página de cada temporada (rodada, data e placar de todos os jogos), tabela final, campeões e artilheiros;
   - **Wikipédia (en):** tabela e matriz de resultados de cada temporada (conferência) e as fichas dos jogos de 1948 e
     1949.

   Conferência: 65 tabelas fecham com os jogos e 19 diferem. Quase todas diferem em 1 ou 2 pontos de punição que só a
   tabela traz, ou num erro de digitação; estão no relatório.
2. **Commit:** no GitHub (ver git log).
3. **Teste de carga:** "44 edições, 8062 jogos, 46 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `gdr-1` e liberar no seletor;
   - **país novo da competição:** Alemanha Oriental (`GDR`, em `paises.csv`). Os clubes são do país `GER`;
   - **rótulos de temporada:**
     - "1948" e "1949" (mata-mata);
     - "1949/50" a "1954/55";
     - "1955" (rodada de transição, turno único);
     - "1956" a "1960" (ano civil);
     - "1961/62" (três turnos, 39 rodadas);
     - "1962/63" a "1990/91";
   - **edição sem título:** 1955. `campeao` vazio, com o motivo na `observacao`. O 1º colocado (Wismut Karl-Marx-Stadt,
     hoje Erzgebirge Aue) não conta;
   - **jogos `awd` (6):** vitória para um lado, com gols 0:0, como a RSSSF;
   - **pontos:** 2 por vitória. Os oficiais da tabela vão para a classificação, e as punições ficam em `ajuste_pontos`;
   - **Corrida:** todas as temporadas da Oberliga têm rodada e data; 1948 e 1949 são mata-mata;
   - **nomes compartilhados com o `ger-1`:** Hansa Rostock, Union Berlin, Dynamo Dresden, Energie Cottbus, Carl Zeiss
     Jena e VfB Leipzig (o 1. FC Lok Leipzig da RDA) aparecem com o mesmo nome nas duas competições. É o mesmo clube, de
     propósito;
   - escudos: os clubes não estão no ogol; o nome do clube de hoje leva ao escudo.
5. **Decisões tomadas, com o motivo:**
   - (a) **identidade pela linhagem do clube** (como a Wikipédia), através das mudanças de nome e de cidade da RDA:
     - Empor Lauter → Hansa Rostock;
     - SC Dynamo Berlin → BFC Dynamo;
     - KVP Leipzig → Vorwärts Berlin → Vorwärts Frankfurt/Oder;
     - SC Lokomotive Leipzig → 1. FC Lok → VfB Leipzig;
     - Union Halle → Hallescher FC;
     - Wismut Karl-Marx-Stadt → Erzgebirge Aue;
     - Planitz/Horch Zwickau → FSV Zwickau;
   - (b) **o título de 1952/53 é do Dynamo Dresden** (como a RSSSF e o próprio clube), embora o time tenha ido para Berlim
     em 1954 e virado o BFC Dynamo;
   - (c) **a rodada de transição de 1955 entra sem título**, como na RSSSF.
6. **O que não deu para coletar:**
   - autores dos gols, público e estádio da Oberliga (a RSSSF traz só o placar);
   - os campeonatos estaduais de 1948 e 1949.

   Fonte possível: weltfussball.de, jogo a jogo.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade dos clubes (`coleta/comum-europa/clubes_gdr.py`), sobretudo Chemie Leipzig (1950-1954 e 1963+, e o FC
     Sachsen Leipzig de 1990) e o título de 1952/53;
   - as 19 tabelas que diferem.
8. **Próxima tarefa:** EN-016 (12 jogos do Inglês sem autor dos gols). Depois, conversar com o Guilherme sobre as próximas
   ligas.

## 24/11/2026 — coleta Europa: EN-016 já estava resolvido

- Os 12 jogos do Inglês sem autor dos gols (EN-016) foram corrigidos em 23/11 (db95ab2), com os autores pela ficha do
  BDFutbol (37 gols).
- Conferido hoje no pacote: nenhum jogo do Inglês com gols ficou sem autor desde 2002/03.
- O guia da coleta Europa ainda o dava como aberto; está corrigido.
- **Nenhum achado da revisão segue aberto para a coleta Europa.**
- **Não há o que recarregar por isso.**

## 24/11/2026 (noite) — coleta Europa: atualização do recado completo ao agente 1

Depois do recado completo de hoje (c9f45d3), ficaram prontos e estão no GitHub (até ab0343c):

1. **`tur-1` com a era antiga** (21f48e1):
   - 97 edições (antes 68), 20.971 jogos;
   - entram o Türkiye Futbol Şampiyonası (1924–51), a Millî Küme (1937–50) e a Federasyon Kupası (1956/57 e 1957/58);
   - **corrijo o item 5 do recado completo:** a federação **reconhece a Federasyon Kupası** como campeonato (desde 2002).
     O Beşiktaş fica com **16** títulos, igual à contagem oficial;
   - Şampiyonası e Millî Küme continuam sem `campeao` (não reconhecidos; regra D-09), com o vencedor na observação;
   - recarregar.
2. **`gdr-1`, competição nova:** Alemanha Oriental (15da0ee):
   - 44 edições (1948 a 1990/91), 8.062 jogos;
   - país da competição `GDR` (novo); clubes `GER`, com os mesmos nomes do `ger-1` para os clubes que também jogaram a
     Bundesliga;
   - carregar e liberar no seletor;
   - detalhes no recado de fim de coleta da `gdr-1`, acima.
3. **EN-016:** já estava resolvido desde 23/11. Nada a recarregar por isso.

**A fazer, no total:**
- **carregar e liberar:** `bel-1`, `tur-1` e `gdr-1`;
- **recarregar:** `eng-1`, `esp-1`, `ita-1`, `ger-1`, `fra-1`, `por-1`, `ned-1` e `sco-1`.

**Rótulos de temporada novos para o painel aceitar:**
- `tur-1`: "1940 (Millî Küme)", "1940 (Şampiyonası)", "1956/57 (Federasyon Kupası)";
- `gdr-1`: "1955" e "1956" a "1960" (ano civil);
- `ita-1`: "1921/22 (FIGC)" e "1921/22 (CCI)".

## 24/11/2026 (noite) — coleta Europa: rodada de fechamento (nada pendente na coleta)

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** A pedido do Guilherme, fechei tudo o que estava aberto na coleta Europa antes da próxima etapa:
   - **Italiano 1953/54:** entrou o triangular de rebaixamento (Udinese, SPAL e Palermo, 15º a 17º). São 3 jogos na fase
     "Desempate", fora da tabela, com data, cidade e autores dos gols pela RSSSF;
   - **nomes da ESPN:** 29 nomes em formato de documento trocados pelo nome de jogo (ex.: "Alexander Fabio Coentrao" →
     "Fábio Coentrão", "Jorge Ciro Perdomo Fucile" → "Jorge Fucile"). Só mudam nomes em `gols.csv` e `cartoes.csv` de
     `esp-1`, `ita-1`, `fra-1`, `por-1`, `ned-1`, `bel-1` e `tur-1`; as contagens não mudam;
   - **DE-004** (3 datas do Alemão): o ogol concorda com a base, então fica a base;
   - **Alemão 1947/48:** a Wikipédia em alemão confirma os placares da RSSSF;
   - **fechados como limite de fonte:** PT-010, FR-005, FR-017, FR-009 (1 ou 2 dias), FR-022, PT-020, Turco 1962/63
     (grupo de classificação), autores dos gols antes da ESPN e ligas regionais. Nenhuma fonte em lote tem esses dados;
     cada um está explicado na ficha da liga;
   - **Italiano, era antiga:** clubes empatados em tudo na classificação montada agora saem em ordem alfabética. Antes a
     ordem mudava a cada execução; em 1919/20, Bergamasca e Pro Patria trocam de lugar (72º e 73º).
2. **Commit:** no GitHub (ver git log).
3. **Teste de carga:** as 10 ligas com ESPN deram OK, com 0 clubes novos:
   - `eng-1`, `esp-1`, `ita-1` (34.732 jogos), `ger-1` e `fra-1`;
   - `por-1`, `ned-1`, `sco-1`, `bel-1` e `tur-1`.
4. **Pedidos ao banco e ao painel:**
   - **recarregar:** `ita-1` (3 jogos novos em 1953/54, fase "Desempate", e 7 gols), `esp-1`, `fra-1`, `por-1`, `ned-1`,
     `bel-1` e `tur-1` (só nomes de jogadores);
   - continua valendo a lista do recado anterior: carregar e liberar `bel-1`, `tur-1` e `gdr-1`, e recarregar as outras.
5. **Decisões tomadas, com o motivo:**
   - (a) nas datas em que só o transfermarkt discorda, fica a base: são duas fontes (base e ogol) contra uma;
   - (b) só troquei o nome da ESPN quando o mesmo jogador aparece com os dois nomes no mesmo clube e temporada. Os outros
     ~2 mil nomes de 3 palavras ou mais são quase todos nomes de verdade, e a ESPN não dá o código do jogador para
     conferir.
6. **O que não deu para coletar:** os limites de fonte do item 1. Estão em `coleta/comum-europa/documentacao/README.md`,
   seção "Limites de fonte (fechados)".
7. **Onde a revisão deve olhar primeiro:** a seção "Com o agente de revisão" do mesmo README:
   - fusões da Holanda;
   - tabelas da Escócia;
   - Kayseri;
   - clubes da RDA (Chemie Leipzig e o título de 1952/53);
   - classificações e clubes da era antiga da Itália.
8. **Próxima tarefa:** nenhuma pendência da coleta Europa. A próxima etapa (ligas novas) será combinada com o Guilherme.

## Recado de fim de coleta — gre-1 — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Grego, a primeira liga da nova ordem (ranking da UEFA), de 1927/28 a 2025/26:
   - 90 edições, 18.689 jogos, 69 clubes, 8.900 gols com autor e 20.025 cartões;
   - títulos como a federação conta (90): Olympiacos 48, Panathinaikos 20, AEK Atenas 14, PAOK 4, Aris Salônica 3 e
     Larissa 1;
   - de fora, porque a federação não reconhece: o campeonato SEGAS (1906-1912) e as ligas regionais de antes de 1927.

   Três eras:
   - **1927/28 a 1958/59:** fase nacional entre os campeões regionais (23 edições, `coleta/gre-1/antigo.py`). A base é
     a RSSSF, conferida com a Wikipédia;
   - **1959/60 a 1992/93:** liga nacional, com a matriz de resultados da RSSSF, sem data nem rodada (nenhuma fonte tem);
   - **1993/94 a 2025/26:** ogol, com data e rodada, mais football-data, engsoccerdata e ESPN.

   Conferência: 163 tabelas fecham com os jogos e 32 divergem. Quase sempre só uma das duas tabelas diverge, e a outra
   fecha; cada caso está explicado no relatório.
2. **Commit:** no GitHub (ver git log).
3. **Teste de carga:** "gre-1: 90 edições, 18689 jogos, 69 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `gre-1` e liberar no seletor;
   - **países:** Grécia (`GRE`). Os campeões do Chipre jogaram a liga grega de 1967/68 a 1973/74 (Olympiakos Nicosia,
     AEL Limassol, EPA Larnaca, Omonia Nicosia e APOEL), com país `CYP` (Chipre, em `paises.csv`);
   - **pontos:** 3-2-1 (vitória, empate e derrota) até 1972/73, 2-1-0 de 1973/74 a 1991/92 e 3-1-0 depois. A coluna
     `pontos_vitoria` traz só o da vitória; o sistema 3-2-1 está na observação da edição. A classificação final já
     traz os pontos oficiais;
   - **fases:**
     - "Liga";
     - "Fase regular" e "Play-off europeu" (2007/08 a 2016/17; fora da classificação);
     - "Play-off do título" e "Play-out de rebaixamento" (desde 2019/20), mais "Play-off europeu" (desde 2024/25, com
       metade dos pontos);
     - "Desempate": 42 jogos de título e de posição, fora da tabela, muitos sem data;
     - na era antiga, "Fase final" e "Final" (ida e volta em 1933/34, 1938/39 e 1939/40);
   - **classificação desde 2019/20:** é a ordem dos grupos do play-off, com os números de todos os jogos do clube e o
     ajuste (metade dos pontos, punições) em `ajuste_pontos`;
   - **jogos sem data:** 1959/60 a 1992/93 e quase toda a era antiga. A Corrida só tem rodada desde 1993/94 (sem
     rodada de 1994/95 a 1996/97);
   - **`awd`:**
     - W.O. da RSSSF;
     - a greve de 1986/87, com "derrota para os dois" (0-0 e derrota dos dois lados, na observação);
     - os jogos do Niki Volos e do OFI excluídos em 2014/15 (Niki Volos x OFI também foi derrota para os dois);
     - Kifisia 3-0 Volos (2023/24, dado fora de campo).
5. **Decisões tomadas, com o motivo:**
   - (a) **identidade pela linhagem do clube** (o alvo do link da Wikipédia em cada temporada):
     - mesmo clube: Apollon Athens e Apollon Smyrnis; Apollon Salonika e Apollon Kalamarias; Xanthi e Skoda Xanthi;
       Pankorinthiakos e Korinthos; Megas Alexandros Katerini (1959/60) e Pierikos;
     - clubes separados: Atromitos Piraeus e Atromitos; Rodos e AE Rodos; AO Kerkyra e PAE Kerkyra;
   - (b) **2004/05 é do Chalkidona**, como na Wikipédia. Ele se fundiu com o Atromitos em 2005, e o ogol põe a temporada
     no Atromitos;
   - (c) **matrizes que discordam (até 1992/93):** quando a matriz da RSSSF e a da Wikipédia discordam, fica o placar
     que deixa os clubes mais perto das duas tabelas publicadas. A troca é testada jogo a jogo e em pares e fica
     anotada em cada jogo;
   - (d) **desempates que só estão nas notas da tabela da Wikipédia** (1959/60 a 1966/67 e outros): entram, sem data;
   - (e) **jogos de acesso contra clubes da 2ª divisão:** ficam de fora, como na Bélgica;
   - (f) **4 placares do ogol corrigidos e 1 mando invertido** (1997/98, 1998/99, 2001/02, 2014/15, 2023/24), todos com
     3 ou mais fontes concordando.
6. **O que não deu para coletar:**
   - datas e rodadas de 1959/60 a 1992/93;
   - autores dos gols antes da ESPN (2006/07) e no buraco dela de 2011/12 a 2014/15;
   - as ligas regionais da era antiga;
   - 1954/55 e 1955/56: as tabelas não fecham com nenhuma matriz.

   Fonte possível: jornais da época.
7. **Onde a revisão deve olhar primeiro:**
   - as trocas de placar entre as matrizes (relatório `docs/coleta/gre-1.md`, linhas "fica ... (matriz da Wikipédia)");
   - a identidade de Chalkidona, Rodos e Kerkyra;
   - os 8 casos em que nenhum critério de desempate reproduz a ordem oficial.
8. **Próxima tarefa:** Tchéquia (nº 2 da ordem), depois a Tchecoslováquia como competição à parte. Pesquisar o escopo
   antes.

## Recado de fim de coleta — cze-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Tcheco, a liga da República Tcheca desde a separação, de 1993/94 a 2025/26:
   - 33 edições, 8.234 jogos, 35 clubes;
   - 7.121 gols com autor, de 1998/99 a 2011/12;
   - títulos como na RSSSF: Sparta Praga 14, Slavia Praga 9, Viktoria Plzeň 6, Slovan Liberec 3 e Baník Ostrava 1;
   - a liga tchecoslovaca (1925-1993) e a do Protetorado da Boêmia e Morávia (1938/39-1943/44) vão para a competição
     da Tchecoslováquia, a próxima (decisão do Guilherme, 25/11).

   Fontes:
   - **ogol:** a base, com data e rodada;
   - **Wikipédia (en):** tabelas da fase regular e dos grupos, mais a matriz de resultados;
   - **RSSSF:** tabela e jogos de cada temporada, mais os autores dos gols de 1998/99 a 2011/12.

   A ESPN e o football-data não cobrem a Tchéquia.

   Conferência: 75 tabelas fecham com os jogos e 1 diverge (a da RSSSF em 2009/10, que não traz a redução da punição
   do Bohemians Střížkov; a da Wikipédia fecha).
2. **Commit:** no GitHub (ver git log).
3. **Teste de carga:** "cze-1: 33 edições, 8234 jogos, 35 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `cze-1` e liberar no seletor;
   - **país novo:** Tchéquia (`CZE`, em `paises.csv`);
   - **pontos:** 2 por vitória em 1993/94 (como a tabela da RSSSF) e 3 depois;
   - **fases:**
     - "Liga" (pontos corridos);
     - em 2018/19, 2019/20 e desde 2021/22: "Fase regular", "Grupo do título" e "Grupo de rebaixamento" (pontos
       acumulados);
     - "Play-off europeu", em mata-mata do 7º ao 10º, com prorrogação na observação;
   - **classificação com grupos:** é o grupo do título, depois do 7º ao 10º pela fase regular, depois o grupo de
     rebaixamento, com os números de todos os jogos da liga (o play-off europeu fica fora da conta);
   - **`awd`:** Slavia 0-3 Sparta (09/05/2026): abandonado com 3-2 para o Slavia depois da invasão de campo, e a vitória
     dada ao Sparta;
   - **sem cartões, público, estádio e árbitro** (nenhuma fonte em lote);
   - **a Corrida** tem rodada em todas as temporadas na fase regular.
5. **Decisões tomadas, com o motivo:**
   - (a) **identidade pela linhagem do clube** (o link da Wikipédia):
     - o Dukla Praha histórico (1993/94) separado do 1. FK Příbram, para onde ele se mudou em 1996 (o ogol usa o mesmo
       código), e do FK Dukla Praha de hoje;
     - o Bohemians 1905 separado do Bohemians de Střížkov (2008/09 e 2009/10);
     - os nomes de patrocinador de Zlín, Brno, Drnovice, Příbram e outros como o mesmo clube;
   - (b) **1 placar do ogol corrigido:** FK Dukla Praga 2-0 Slovan Liberec (2015/16), com a matriz da Wikipédia, a
     RSSSF e as duas tabelas concordando;
   - (c) **autores dos gols da RSSSF:** só entram quando a conta fecha com o placar (o mandante antes do ";"; gol contra
     do lado de quem se beneficiou).
6. **O que não deu para coletar:**
   - autores dos gols antes de 1998/99 e depois de 2011/12;
   - cartões, público, estádio e árbitro.

   Fonte possível: a ficha de cada jogo no ogol, jogo a jogo.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade de Dukla e Bohemians;
   - a ordem do 7º ao 10º nos anos com grupos;
   - 2000/01, único ano em que nenhum critério de desempate reproduz a ordem oficial.
8. **Próxima tarefa:** a Tchecoslováquia (competição à parte, com a liga do Protetorado), depois a Polônia. Pesquisar o
   escopo antes.

## 25/11/2026 — coleta Europa: recado ao agente 1 (pausa; resumo do que está pronto)

Pausa a pedido do Guilherme. Tudo da coleta Europa está no GitHub (até 501b6d14).

1. **Ligas prontas: 13.**
   - as 8 primeiras (`eng-1`, `esp-1`, `ita-1`, `ger-1`, `fra-1`, `por-1`, `ned-1`, `sco-1`);
   - `bel-1`, `tur-1` e `gdr-1`;
   - **novas desde o último recado:** `gre-1` (Grécia, 1927/28-2025/26, 1b095c64) e `cze-1` (Tchéquia, 1993/94-2025/26,
     501b6d14). Os detalhes estão nos recados de fim de coleta delas, acima.
2. **A fazer no banco e no painel:**
   - **carregar e liberar:** `bel-1`, `tur-1`, `gdr-1`, `gre-1` e `cze-1`;
   - **recarregar:** `eng-1`, `esp-1`, `ita-1`, `ger-1`, `fra-1`, `por-1`, `ned-1` e `sco-1` (correções da revisão, da
     rodada de fechamento e nomes da ESPN);
   - **países novos:** `GDR` (Alemanha Oriental), `GRE` (Grécia), `CYP` (Chipre: os campeões cipriotas que jogaram a liga
     grega de 1967/68 a 1973/74) e `CZE` (Tchéquia);
   - **rótulos de temporada fora do padrão:**
     - `tur-1`: "1940 (Millî Küme)", "1940 (Şampiyonası)" e "1956/57 (Federasyon Kupası)";
     - `gdr-1`: "1955" e de "1956" a "1960";
     - `ita-1`: "1921/22 (FIGC)" e "1921/22 (CCI)";
   - **fases novas:**
     - "Desempate";
     - "Play-off europeu";
     - "Play-off do título" e "Play-out de rebaixamento" (Grécia);
     - "Grupo do título" e "Grupo de rebaixamento" (Tchéquia);
     - "Fase final" e "Final" (era antiga grega);
   - **pontos 3-2-1** (vitória, empate, derrota) em parte da Grécia e da Turquia antigas: a classificação final traz os
     pontos oficiais, e a observação da edição diz o sistema.
3. **Ordem das próximas ligas** (decisão do Guilherme, 24/11): pelo ranking de coeficientes da UEFA (foto de 24/11/2026),
   da mais bem colocada à menos: 44 ligas, na tabela do `coleta/comum-europa/COMECE-AQUI.md`, seção 3.
   - Os países que não existem mais (Tchecoslováquia, Iugoslávia, URSS) entram como competição à parte, logo depois da
     federação sucessora.
   - **Próxima:** a Tchecoslováquia (1925 a 1992/93, com a liga do Protetorado da Boêmia e Morávia, 1938/39-1943/44,
     decisão do Guilherme em 25/11), depois a Polônia.
4. **Pendências da coleta:** nenhuma em aberto. Os limites de fonte (fechados) e o que está com a revisão estão em
   `coleta/comum-europa/documentacao/README.md`.
5. **Para retomar:** ler `coleta/comum-europa/COMECE-AQUI.md`, seção 3.

## Recado de fim de coleta — tch-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato da Tchecoslováquia, competição à parte (como a `gdr-1`), de 1925 a 1992/93:
   - 68 edições, 11.791 jogos, 66 clubes;
   - títulos (67 oficiais): Sparta Praga 21, Slavia Praga 13, Dukla Praga 11, Slovan Bratislava 8, Spartak Trnava 5,
     Baník Ostrava 3, e 1 de Viktoria Žižkov, Inter Bratislava, Hradec Králové, Zbrojovka Brno, Bohemians 1905 e
     Vítkovice.

   Escopo aprovado pelo Guilherme (25/11/2026):
   - entra a liga do Protetorado da Boêmia e Morávia (1938/39-1943/44, Národní liga): Sparta 2, Slavia 4;
   - o outono de 1948 entra como edição não oficial (`oficial` = "não");
   - ficam de fora a Boêmia Central antes de 1925, o campeonato amador, 1944/45 (abandonado) e a liga eslovaca da guerra.

   Fontes:
   - **Wikipédia (en):** matriz de resultados de cada temporada (a base dos jogos) e tabela final;
   - **RSSSF:** tabelas (tsjslhist.html, casadas pela posição com as da Wikipédia), campeões e a final de 1945/46.

   Conferência: 120 tabelas fecham com os jogos e 18 divergem. Em 10 temporadas a matriz da Wikipédia não fecha com as
   duas tabelas (que concordam entre si), e a classificação fica com os números publicados.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Tchecoslovaco (tch-1), 1925 a 1992/93").
3. **Teste de carga:** "tch-1: 68 edições, 11791 jogos, 48 clubes novos -> OK" (os outros 18 já vêm do `cze-1`).
4. **Pedidos ao banco e ao painel:**
   - carregar o `tch-1` e liberar no seletor;
   - **países:** Tchecoslováquia (`TCH`) é o país da competição. Os clubes têm o país de hoje: `CZE`, `SVK` (Eslováquia)
     e `UKR` (Rusj Užhorod);
   - **mesmos clubes do `cze-1`:** Sparta, Slavia, Dukla Praga, Bohemians 1905, Baník Ostrava e outros 13 têm o mesmo
     nome nas duas competições, de propósito;
   - **rótulos de temporada:**
     - "1925" e "1927" (primavera, turno único);
     - de "1948" a "1956" (ano civil);
     - os demais no formato "1925/26";
   - **1948** com `oficial` = "não": o campeão (Slavia) não conta título;
   - **1945/46:** fase "Grupos" (A e B) e "Final" (ida e volta);
   - **sem datas, rodadas, autores dos gols e cartões:** a Corrida não tem como andar rodada a rodada.
5. **Decisões tomadas, com o motivo:**
   - (a) **identidade pelo alvo do link da Wikipédia**, através das trocas de nome da era comunista (Sparta = Spartak
     Praha Sokolovo; Slavia = Dynamo Praha; Dukla = ATK = ÚDA; Slovan Bratislava = NV Bratislava...);
   - (b) **classificação com os números publicados** quando a matriz não fecha e as duas tabelas concordam (observação
     na linha);
   - (c) **um placar da matriz invertido**, só quando, com isso, os dois clubes fecham exatamente com as tabelas
     (anotado no jogo).
6. **O que não deu para coletar:**
   - datas, rodadas, autores dos gols, cartões e público (só a matriz de resultados);
   - os jogos certos das 10 temporadas em que a matriz não fecha.

   Fonte possível: jornais da época.
7. **Onde a revisão deve olhar primeiro:**
   - **Dukla Praga histórico:** a RSSSF diz que ele é hoje o Marila Příbram, e no `cze-1` o Příbram ficou à parte pela
     Wikipédia;
   - as 10 temporadas com a matriz divergente;
   - a ordem de 1945/46 (a final, depois a posição nos grupos).
8. **Próxima tarefa:** Polônia (rank 12 da UEFA). Pesquisar o escopo e mandar a proposta ao Guilherme antes.

## Recado de fim de coleta — pol-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Polonês, de 1921 a 2025/26:
   - 98 edições, 19.667 jogos, 103 clubes;
   - títulos (os 98 que a federação reconhece, iguais à lista da RSSSF): Legia Varsóvia 15, Górnik Zabrze 14, Ruch
     Chorzów 14, Wisła Cracóvia 13, Lech Poznań 10, Cracovia 5, Pogoń Lwów 4, Widzew Łódź 4 e mais 12 clubes.

   Escopo aprovado pelo Guilherme (25/11/2026):
   - torneios entre os campeões regionais em 1921-1926, 1946 e 1947;
   - liga de 1927 a 1938 e desde 1948 (1962 só com a primavera, na passagem para outono a primavera);
   - ficam de fora 1920 (abandonado), 1924 (não disputado), 1939 (interrompido pela guerra) e as ligas municipais da
     guerra.

   Fontes:
   - **RSSSF (polhist.html):** matriz dos torneios (base dos jogos até 1926, 1946 e 1947), tabela e matriz de cada
     temporada até 2000/01 (conferência), lista de campeões e de artilheiros;
   - **Wikipédia (en):** matriz de resultados (base dos jogos de 1927 a 1962), tabelas de todas as fases, fichas das finais;
   - **ogol:** base dos jogos desde 1962/63, com data, hora e rodada;
   - **football-data:** conferência dos placares desde 2012/13.

   Conferência: 139 tabelas fecham com os jogos e 74 divergem (em 44 temporadas, quase sempre um número trocado numa das
   fontes; a outra fecha). Em 9 temporadas antigas a matriz não fecha com as duas tabelas, que concordam entre si: a
   classificação fica com os números publicados.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Polonês (pol-1), 1921 a 2025/26").
3. **Teste de carga:** "pol-1: 98 edições, 19667 jogos, 103 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `pol-1` e liberar no seletor;
   - **países:** Polônia (`POL`). Os clubes de Lwów e Wilno têm o país de hoje: Ucrânia (`UKR`) e Lituânia (`LTU`);
   - **rótulos de temporada:**
     - de "1921" a "1938", "1946", "1947" e de "1948" a "1962" (ano civil; "1962" é só a primavera);
     - de "1962/63" em diante, outono a primavera;
     - "1962" e "1962/63" começam no mesmo ano: o `id` da partida usa o rótulo ("1962-0001" e "1962-63-0001");
   - **1951:** o campeão (`edicoes.campeao`) é o Ruch Chorzów, 6º na classificação, com `situacao` = "campeao" na linha
     dele; a Wisła, 1ª da liga, fica sem marca; `vice` vazio;
   - **`ajuste_pontos`:** o bônus de 1986/87 a 1989/90 (+1 pela vitória por 3 gols ou mais, -1 pela derrota por 3 ou
     mais) e os pontos da fase regular divididos por dois de 2013/14 a 2019/20;
   - **1934:** Garbarnia x ŁKS é "derrota para os dois" (gols vazios);
   - **1926:** o grupo final não tem jogos (só `tabelas_publicadas`); a classificação soma os números dessa tabela;
   - **1933 e 2001/02:** a classificação final traz só os números dos grupos finais (os pontos da 1ª fase não contam);
   - **fases dos torneios:** "Grupos", "Grupo final", "Final", "Desempate", "Desempate da final" e, em 1946,
     "Preliminar", "Oitavas de final" e "Quartas de final"; em 1962, "Play-off de classificação";
   - **sem datas e rodadas até 1962**, fora as fichas da Wikipédia; a Corrida só anda rodada a rodada desde 1962/63.
5. **Decisões tomadas, com o motivo:**
   - (a) **identidade pelo alvo do link da Wikipédia:**
     - Wisła = Gwardia Kraków; Lech = KKS Poznań e Kolejarz; Ruch = Unia Chorzów; Wisła Płock = Petrochemia e Orlen;
     - pelos links, o PKS Szczecin (1946-47) é o Pogoń Szczecin e o Motor Białystok (1947) é o Jagiellonia;
     - o Olimpia/Lechia Gdańsk de 1995/96 fica à parte do Lechia (artigo próprio; o ogol junta);
   - (b) **o 22 pp Siedlce e o Strzelec Siedlce são o mesmo clube:** a RSSSF diz que ele mudou de nome em 1933/34;
   - (c) **1922:** a RSSSF trocou as matrizes dos dois grupos; os jogos vêm da matriz certa, e os números fecham com a
     Wikipédia polonesa;
   - (d) **ogol x matriz da Wikipédia:** o placar ou o mando da matriz só fica quando fecha melhor com as tabelas, ou,
     empatado, quando o football-data ou a RSSSF concordam (6 jogos, anotados);
     - o ogol chama de "Zagłębie Wałbrzych" o Zagłębie Sosnowiec de 1985/86 (os 30 placares são os do Sosnowiec);
   - (e) **1992/93:** os dois jogos anulados pela federação (ŁKS 7-1 Olimpia e Wisła 0-6 Legia) ficam fora;
   - (f) **1948:** o jogo extra Cracovia 3-1 Wisła entra como "Desempate".
6. **O que não deu para coletar:**
   - datas e rodadas de 1921 a 1962 (só as matrizes);
   - os jogos do grupo final de 1926: nenhuma fonte traz (a Wikipédia polonesa só cita o jogo decisivo, sem o mando);
   - autores dos gols, cartões e público (não há ESPN para a Polônia, e o football-data não traz cartões dela).

   Fonte possível: jornais da época e a ficha de cada jogo no ogol.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade pelos links da Wikipédia (PKS Szczecin, Motor Białystok, Grochów, Olimpia/Lechia);
   - as 9 temporadas antigas com os números publicados e as divergências entre a RSSSF e a Wikipédia (relatório
     `docs/coleta/pol-1.md`);
   - 2006/07 e 2007/08: a matriz da Wikipédia discorda do ogol em 8 e 10 jogos; ficou o ogol, que fecha com a tabela.
8. **Próxima tarefa:** Noruega (rank 13 da UEFA). Pesquisar o escopo e mandar a proposta ao Guilherme antes.

## Recado de fim de coleta — nor-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Norueguês, de 1937/38 a 2025:
   - 80 edições, 12.368 jogos, 128 clubes;
   - 14.830 gols com autor e 11.950 cartões;
   - títulos (os 79 que a federação reconhece, iguais à lista da RSSSF): Rosenborg 26, Fredrikstad 9, Viking 9,
     Lillestrøm 5, Molde 5, Vålerenga 5, Bodø/Glimt 4 e mais 10 clubes.

   Escopo aprovado pelo Guilherme (25/11/2026):
   - Norgesserien (1937/38, 1938/39 e 1947/48): 11 grupos regionais e mata-mata;
   - Hovedserien (1948/49 a 1961/62);
   - 1. divisjon, Tippeligaen e Eliteserien (ano civil desde 1963);
   - ficam de fora a Prøveligaen de 1914-16 (liga de teste), 1939/40 (interrompida pela guerra) e a copa (até 1937, o
     "campeão norueguês" era o vencedor da copa: fica para a fase 2, `nor-copa`);
   - 2026 entra quando a temporada terminar.

   Fontes:
   - **Wikipédia (en):** tabelas, matriz de resultados (base dos jogos até 1960/61), mata-mata e finais;
   - **Wikipédia (no):** a matriz do único grupo da Norgesserien que tem os jogos;
   - **ogol:** base dos jogos desde 1961/62, com data, hora e rodada;
   - **ESPN:** gols e cartões de 2008 a 2025;
   - **RSSSF:** páginas de temporada desde 1998 (autores dos gols de 1999 a 2003 e 2005), campeões e artilheiros;
   - **football-data:** placar e hora desde 2012.

   Conferência: 116 tabelas fecham com os jogos e 4 divergem (1947/48, 1971, 1996, 2007).
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Norueguês (nor-1), 1937/38 a 2025").
3. **Teste de carga:** "nor-1: 80 edições, 12368 jogos, 128 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `nor-1` e liberar no seletor;
   - **país:** Noruega (`NOR`);
   - **rótulos de temporada:**
     - de "1937/38" a "1961/62" (sem 1939/40 a 1946/47);
     - de "1963" em diante, ano civil;
     - não existe "1962": a temporada 1961/62 durou um ano e meio;
   - **Norgesserien:** 11 grupos (fase "Grupos", grupo "Distrito I" etc.), só com `tabelas_publicadas`, menos o
     "Distrito V, grupo B", que tem os jogos;
     - a classificação final usa os números da tabela do grupo mais os do mata-mata;
     - fases do mata-mata: "Preliminar", "Quartas de final", "Semifinal", "Final" e os "Desempate da …" (jogos extras,
       sem o mando);
   - **Hovedserien:** "Grupos" (Grupo A e B) e "Final";
   - **1987:** empate decidido nos pênaltis (`penaltis_mandante`/`penaltis_visitante`); o ponto a mais do vencedor
     está em `ajuste_pontos`;
   - **sem datas e rodadas até 1960/61:** a Corrida só anda rodada a rodada desde 1961/62.
5. **Decisões tomadas, com o motivo:**
   - (a) **identidade pelo alvo do link da Wikipédia:**
     - clube e departamento de futebol com artigos separados são o mesmo clube (Vålerengens IF e Vålerenga Fotball, como
       a RSSSF; Mjøndalen, Sogndal, Ranheim, Strømsgodset, Kongsvinger, Lyn);
     - clubes refundados com outro nome ficam à parte: Sarpsborg FK x Sarpsborg 08, Kristiansund FK x Kristiansund BK,
       Sandefjord BK x Sandefjord Fotball (o ogol usa um código só para os dois Sandefjord);
   - (b) **o "Fjell" de 1938/39** é o IL Sørfjell (Eydehavn, Arendal), pela Wikipédia em norueguês;
   - (c) **ogol x matriz da Wikipédia:** o placar da matriz só fica quando fecha melhor com as tabelas, ou, empatado,
     com o football-data ou a RSSSF a favor (4 jogos, anotados);
   - (d) **1987, Molde x Lillestrøm (0-0):** a matriz não traz os pênaltis; o vencedor saiu da contagem de vitórias nos
     pênaltis da tabela da Wikipédia.
6. **O que não deu para coletar:**
   - os jogos de 10 dos 11 grupos de cada Norgesserien;
   - datas e rodadas até 1960/61;
   - autores dos gols e cartões antes de 2008 (fora as páginas da RSSSF de 1999 a 2003 e 2005);
   - o mando dos jogos extras do mata-mata e da final de 1958/59.

   Fonte possível: jornais da época e a ficha de cada jogo no ogol.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade dos clubes (clube x departamento de futebol, refundados);
   - a ordem da Norgesserien (o mata-mata, depois a posição no grupo);
   - 1996: a matriz da Wikipédia e o ogol trocam placares entre jogos do Molde e do Strømsgodset; ficou o ogol.
8. **Próxima tarefa:** Dinamarca (rank 14 da UEFA). Pesquisar o escopo e mandar a proposta ao Guilherme antes.

## Recado de fim de coleta — den-1 — 27/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Dinamarquês, de 1912/13 a 2025/26:
   - 112 edições, 14.016 jogos, 72 clubes;
   - 11.661 gols com autor e 12.026 cartões;
   - títulos (os 112 que a federação reconhece, iguais à lista da RSSSF): Copenhague 16, KB 15, Brøndby 11, AB 9,
     B.93 9, B 1903 7, AGF 6, Frem 6 e mais 12 clubes.

   Escopo aprovado pelo Guilherme (25/11/2026):
   - Landsfodboldturneringen (1912/13 a 1926/27): o campeão de Copenhague contra o vencedor do mata-mata das províncias;
   - liga desde 1928/29, com o torneio da guerra (1940/41 a 1944/45: séries regionais e mata-mata);
   - 1956/57 em três turnos; ano civil de 1958 a 1990; 1991 só a primavera; outono a primavera desde 1991/92;
   - ficam de fora Copenhague de 1889 a 1912 (regional), 1914/15 (suspenso), 1927/28 (sem campeão) e 2026/27.

   Fontes:
   - **Wikipédia (en):** tabelas, matriz de resultados (base dos jogos de 1945/46 a 1990), mata-matas antigos;
   - **ogol:** base dos jogos desde 1991, com data, hora e rodada;
   - **ESPN:** gols e cartões desde 2006/07;
   - **RSSSF:** tabelas de 1927 a 1998 (a única fonte de 1928/29), páginas de temporada desde 1995/96 (autores dos gols
     onde a ESPN não tem), campeões e artilheiros;
   - **football-data:** placar e hora desde 2012/13.

   Conferência: 166 tabelas fecham com os jogos e 13 divergem (em 8 temporadas).
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Dinamarquês (den-1), 1912/13 a 2025/26").
3. **Teste de carga:** "den-1: 112 edições, 14016 jogos, 72 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `den-1` e liberar no seletor;
   - **país:** Dinamarca (`DEN`);
   - **rótulos de temporada:**
     - de "1912/13" a "1956/57" (sem 1914/15 e 1927/28);
     - de "1958" a "1991", ano civil;
     - de "1991/92" em diante, outono a primavera;
     - "1991" e "1991/92" começam no mesmo ano: o `id` da partida usa o rótulo;
   - **antes de 1945, temporadas só com tabelas:**
     - 1928/29 a 1939/40 não têm jogos (só `tabelas_publicadas` e a classificação);
     - na Landsfodboldturneringen e na guerra, só os jogos do mata-mata;
   - **Superliga com grupos:**
     - de 1991/92 a 1994/95, o grupo final começa com metade dos pontos do outono (a diferença está em `ajuste_pontos`);
     - de 2016/17 a 2019/20: fase regular, "Grupo do título", "Grupo de classificação" (A e B) e os play-offs;
     - desde 2020/21: fase regular, "Grupo do título" e "Grupo de rebaixamento", com os pontos acumulados;
     - os play-offs ("Play-off europeu", "Play-off de rebaixamento") ficam fora dos números da classificação;
   - **sem datas e rodadas até 1990**; de 2016/17 a 2020/21 o ogol não numera as rodadas da fase regular (sem a Corrida
     nessas temporadas).
5. **Decisões tomadas, com o motivo:**
   - (a) **identidade pelo alvo do link da Wikipédia:**
     - KB, B 1903 e FC København (a fusão de 1992) ficam separados, como na lista de campeões da RSSSF;
     - pelos links, Horsens fS = AC Horsens, Farum BK = Nordsjælland, Haderslev = SønderjyskE, B 1901 = Nykøbing FC,
       Helsingør IF = FC Helsingør;
   - (b) **1976:** a matriz da Wikipédia liga o código do Randers Freja ao Randers FC (fundado em 2003); fica o Freja, pela
     tabela;
   - (c) **jogos decididos fora de campo por jogador irregular** (2002/03, dois jogos do AB; 2006/07, Esbjerg x
     Silkeborg), pela RSSSF e pela Wikipédia;
   - (d) **ogol corrigido:**
     - 8 jogos dos grupos de classificação de 2016/17 que ele não tem entram pelo football-data;
     - em 2022/23 ele repete um jogo (Silkeborg x AaB): fica o 3-1 de 08/08/2022, pelo football-data e pela matriz;
   - (e) **1991/92:** o B 1903 não caiu: fundiu-se com o KB e formou o FC København.
6. **O que não deu para coletar:**
   - os jogos das ligas de Copenhague (até 1927), da liga de 1928/29 a 1939/40 e das séries da guerra;
   - datas e rodadas até 1990;
   - autores dos gols e cartões antes de 2006/07, fora as páginas da RSSSF (2000/01 a 2005/06).

   Fonte possível: o banco Haslund (haslund.info), que não dá para baixar em lote, e jornais da época.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade de KB, B 1903 e FC København e os clubes juntados pelos links;
   - o BK Viktoria de 1928/29, sem cidade confirmada (ficou Copenhague);
   - a ordem do 7º ao 14º de 2016/17 a 2019/20 (pela fase regular) e a das temporadas antes de 1945;
   - as 13 tabelas divergentes (1951/52, 1956/57, 1965, 1983, 1991/92, 2005/06, 2006/07, 2007/08).
8. **Próxima tarefa:** Chipre (rank 15 da UEFA). Pesquisar o escopo e mandar a proposta ao Guilherme antes.

## Recado de fim de coleta — cyp-1 — 27/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Cipriota, de 1934/35 a 2025/26:
   - 86 edições, 13.465 jogos, 46 clubes (42 novos e 4 que já vêm do `gre-1`);
   - títulos (os 86 que a federação reconhece, iguais à lista da RSSSF): APOEL 29, Omonia 22, Anorthosis 13, AEL
     Limassol 6, Apollon Limassol 4 e mais 7 clubes.

   Escopo aprovado pelo Guilherme (27/11/2026):
   - ficam de fora os campeonatos não oficiais de 1931/32 a 1933/34;
   - ficam de fora as temporadas sem campeão: 1941/42 a 1943/44 (guerra), 1958/59 (não disputada), 1963/64 (abandonada
     pelos conflitos na ilha) e 2019/20 (abandonada pela pandemia).

   Fontes:
   - **Wikipédia (en):** tabelas e matriz de resultados (base dos jogos até 1995/96);
   - **ogol:** base dos jogos desde 1996/97, com data, hora e rodada;
   - **RSSSF:** a página de cada temporada (tabelas e sistema de pontos), campeões e artilheiros.

   Conferência: 126 tabelas fecham com os jogos e 38 divergem (em 24 temporadas, quase todas antigas, com a matriz da
   Wikipédia incompleta; nelas a classificação fica com os números publicados, com observação na linha).
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Cipriota (cyp-1), 1934/35 a 2025/26").
3. **Teste de carga:** "cyp-1: 86 edições, 13465 jogos, 42 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `cyp-1` e liberar no seletor;
   - **país:** Chipre (`CYP`);
   - **mesmos clubes do `gre-1`:** APOEL, AEL Limassol, EPA Larnaca e Olympiakos Nicosia (os campeões cipriotas no
     Campeonato Grego de 1967/68 a 1973/74) têm o mesmo nome nas duas competições, de propósito;
   - **pontos 3-2-1 de 1960/61 a 1969/70** (`pontos_empate` = 2 e `pontos_derrota` = 1 nessas edições);
   - **grupos com os pontos acumulados:**
     - de 2007/08 a 2012/13: "Grupo do título", "Grupo intermediário" e "Grupo de rebaixamento";
     - desde 2013/14: "Grupo do título" e "Grupo de rebaixamento";
   - **2008/09:** APOEL x Omonia é "derrota para os dois" (gols vazios);
   - **sem datas e rodadas até 1995/96**; sem autores dos gols e cartões em toda a liga.
5. **Decisões tomadas, com o motivo:**
   - (a) **pontos 3-2-1 de 1960/61 a 1969/70:** a RSSSF anota esse sistema e as tabelas dela fecham com ele; a Wikipédia
     calcula com 2-1-0;
   - (b) **identidade pelo alvo do link da Wikipédia:**
     - o AEK Larnaca (1994) fica separado do EPA e do Pezoporikos, que se fundiram nele;
     - o AEP Paphos (2000) fica separado do Evagoras e do APOP Paphos;
     - o Lefkoşa Türk é o Çetinkaya, e o "Trast" de 1934/35 é o Enosis Neon Trust;
   - (c) **placares decididos fora de campo pelas notas da matriz da Wikipédia:** 2008/09, Apollon x Doxa; 2013/14, AEL x
     APOEL (rojões contra Kaká) e Ermis x AEL (jogador irregular);
   - (d) **grupos de 2007/08 e 2008/09** completados pela matriz da Wikipédia (o ogol só tem o grupo do título).
6. **O que não deu para coletar:**
   - autores dos gols e cartões (sem ESPN e sem football-data para Chipre);
   - datas e rodadas até 1995/96;
   - os jogos que faltam nas matrizes antigas.

   Fonte possível: a ficha de cada jogo no ogol (desde 1996/97) e jornais da época.
7. **Onde a revisão deve olhar primeiro:**
   - o 3-2-1 dos anos 1960 (confirmar com uma terceira fonte);
   - as 24 temporadas com tabelas divergentes (matrizes antigas incompletas);
   - a identidade nas fusões (AEK Larnaca, AEP Paphos, APOP Paphos x APOP Kinyras, que o ogol junta num código).
8. **Próxima tarefa:** Suíça (rank 16 da UEFA). Pesquisar o escopo e mandar a proposta ao Guilherme antes.

## Recado de fim de coleta — sui-1 — 02/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Suíço, de 1898/99 a 2025/26:
   - 127 edições, 21.965 jogos, 65 clubes (64 novos; o Chiasso já vem do `ita-1`);
   - 8.232 gols com autor e 12.960 cartões (ESPN, de 2006/07 a setembro de 2025);
   - títulos (os 127 que a federação reconhece, iguais à lista da RSSSF): Grasshopper 26, Basel 21, Young Boys 17,
     Servette 17, Zürich 13, Lausanne-Sport 7 e mais 14 clubes.

   Escopo aprovado pelo Guilherme (27/11/2026):
   - ficam de fora 1897/98 (não oficial), 1922/23 (título não dado) e 2026/27 (em andamento);
   - de 1987/88 a 2002/03, fica de fora o grupo de acesso e rebaixamento com clubes da 2ª divisão.

   Fontes:
   - **RSSSF:** a página de cada temporada (base dos jogos até 1932/33, com data), campeões e artilheiros;
   - **Wikipédia (en):** tabelas (ordem oficial, punições, pontos de partida dos grupos finais) e matriz;
   - **ogol:** base dos jogos desde 1933/34, com data, hora e rodada;
   - **football-data e ESPN:** hora, autores dos gols e cartões, onde cobrem.

   Conferência: 261 tabelas fecham com os jogos e 63 divergem (quase todas antes de 1933, em poucos gols).
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Suíço (sui-1), 1898/99 a 2025/26").
3. **Teste de carga:** "sui-1: 127 edições, 21965 jogos, 64 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `sui-1` e liberar no seletor;
   - **países:** Suíça (`SUI`) e Liechtenstein (`LIE`, o Vaduz); o país `SUI` no banco está com o nome "SUI": o
     pacote traz "Suíça";
   - **mesmo clube do `ita-1`:** Chiasso, com o mesmo nome, de propósito;
   - **até 1932/33:** fase "Grupos" (grupos regionais Leste, Centro e Oeste), "Grupo final" ou "Final", "Desempate" e
     "Desempate da final"; 1898/99 em mata-mata ("Fase regional"); 1927/28 com o "Grupo dos segundos" (4º ao 6º);
   - **grupos finais com metade dos pontos** (1976/77 a 1979/80 e 1987/88 a 2002/03): "Grupo do título" e "Grupo de
     rebaixamento"; os pontos oficiais ficam com a diferença em `ajuste_pontos`;
   - **2011/12:** o Xamax, excluído depois de 18 rodadas, aparece por último, sem números na tabela oficial; os jogos
     dele estão no pacote e contam para os adversários;
   - **sem rodadas até 1932/33**; desde 2023/24, a liga se divide em dois grupos de 6 depois de 33 rodadas (fase "Liga").
5. **Decisões tomadas, com o motivo:**
   - (a) **identidade pelo alvo do link da Wikipédia:** Cantonal Neuchâtel = Neuchâtel Xamax; Montriond = Lausanne-Sport;
     FC Genf = Urania Genève; SC Zug = Zug 94; o "American Wanderers" de 1903/04 e 1904/05 = Anglo-American (a própria
     Wikipédia liga assim); Montreux Narcisse (até 1916/17) separado do Montreux-Sports (desde 1917/18), como os links,
     embora a RSSSF trate como o mesmo clube;
   - (b) **jogos extras que o ogol não tem**, pela RSSSF e pela Wikipédia: desempates do título (1941/42, 1970/71) e
     contra o rebaixamento (1956/57, 1957/58, 1966/67, 1970/71); 1967/68, triangular do título;
   - (c) **W.O. da RSSSF ("awd 3-0")** com a direção que fecha com a tabela do grupo quando a nota é ambígua (1905/06);
   - (d) **resultados dados fora de campo:** 2001/02, St. Gallen x Sion 3-0 (o Sion escalou 6 estrangeiros); 2022/23,
     Servette x Luzern 0-3 (nota da Wikipédia); demais pelos jogos sem placar no ogol e a matriz da Wikipédia;
   - (e) **2008/09:** o ogol repete o Aarau 0-3 Grasshopper com outro código; o jogo da 18ª rodada (11/03/2009, 1-0)
     entra pela RSSSF.
6. **O que não deu para coletar:**
   - autores dos gols e cartões antes de 2006/07, de 2011/12 a 2013/14 (a ESPN tem os jogos, quase sem lances) e depois
     de setembro de 2025 (a ESPN parou de trazer a liga suíça);
   - rodadas até 1932/33;
   - alguns jogos refeitos que a RSSSF não lista (1905/06 Urania x Servette, 1915/16 Bern x Old Boys).

   Fonte possível: a ficha de cada jogo no ogol e o arquivo dos clubes (fcb-archiv.ch, dbfcz.ch).
7. **Onde a revisão deve olhar primeiro:**
   - as 63 tabelas divergentes, quase todas antes de 1933 (diferença de gols entre a tabela publicada e a lista da
     RSSSF; 1911/12 e 1923/24 têm jogos duplicados na própria RSSSF);
   - a identidade do Montreux-Narcisse / Montreux-Sports;
   - 1971/72 (Lausanne-Sport) e 1978/79 (Young Boys, St. Gallen, Chênois): as tabelas da Wikipédia e da RSSSF
     concordam entre si e não com os jogos do ogol.
8. **Próxima tarefa:** Áustria (rank 17 da UEFA). Pesquisar o escopo e mandar a proposta ao Guilherme antes.

## Recado de fim de coleta — aut-1 — 02/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito.** Campeonato Austríaco, de 1911/12 a 2025/26:
   - 114 edições, 18.777 jogos, 83 clubes (80 novos; Rapid Viena, First Vienna e Admira Wacker já vêm do `ger-1`);
   - 8.349 gols com autor e 12.751 cartões (ESPN, de 2006/07 a 2010/11 e de 2014/15 a 2025/26);
   - títulos (os 114, iguais à lista da RSSSF): Rapid Viena 32, Austria Viena 24, Red Bull Salzburg 17, Admira Wacker 8,
     First Vienna 6, Wacker Innsbruck 5, Sturm Graz 5, Wiener Sport-Club 3, Tirol Innsbruck 3, LASK 2, Swarovski Tirol 2
     e mais 7 clubes com 1.

   Escopo aprovado pelo Guilherme (02/12/2026):
   - ficam de fora 1944/45 (interrompido, sem campeão) e 2026/27 (em andamento);
   - de 1985/86 a 1992/93, fica de fora o grupo intermediário com clubes da 2ª divisão.

   Fontes:
   - **ogol:** base dos jogos em todas as temporadas, com data, hora e rodada;
   - **Wikipédia (en):** tabelas (ordem oficial, punições, pontos de partida dos grupos finais), matriz e o play-off
     europeu de 2018/19 (o ogol não tem);
   - **RSSSF:** a página de cada temporada (tabela e notas dos jogos decididos fora de campo), campeões e artilheiros;
   - **football-data e ESPN:** hora, autores dos gols e cartões, onde cobrem.

   Conferência: 239 tabelas fecham com os jogos e 13 divergem. Em 11 delas, a outra fonte fecha (erro de digitação da
   RSSSF ou da Wikipédia); em 1980/81, as duas dão 49 gols sofridos ao Sport-Club, e a soma da tabela não fecha (são 69).
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Austríaco (aut-1), 1911/12 a 2025/26").
3. **Teste de carga:** "aut-1: 114 edições, 18777 jogos, 80 clubes novos -> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar o `aut-1` e liberar no seletor;
   - **recarregar o `sui-1`:** as notas de punição do Servette (2004/05) e do Sion (2011/12) estavam sem tradução no
     pacote e agora vêm em português (só a `classificacao_final.csv` mudou);
   - **país:** Áustria (`AUT`); no banco está com o nome "AUT", e o pacote traz "Áustria";
   - **mesmos clubes do `ger-1`:** Rapid Viena, First Vienna e Admira Wacker (os da Gauliga Ostmark no Campeonato
     Alemão), com o mesmo nome e a mesma cidade, de propósito;
   - **fases:** "Liga" até 2017/18; de 1985/86 a 1992/93, "Fase regular" e "Grupo do título" (com a metade dos pontos);
     desde 2018/19, "Fase regular", "Grupo do título", "Grupo de rebaixamento" (metade dos pontos) e "Play-off europeu".
     Os pontos oficiais ficam com a diferença em `ajuste_pontos`;
   - **jogos decididos fora de campo** ficam 3-0 para o vencedor (`especial = awd`), com o placar de campo na
     observação. Nos primeiros anos e nos da guerra, as tabelas contam os gols de campo: a classificação do pacote já
     sai assim (pode diferir em gols da soma dos placares das partidas);
   - **1935/36:** Austria Viena x Libertas não foi disputado e conta como derrota para os dois (jogo sem placar);
   - **1941/42:** o Sturm desistiu e os jogos dele foram anulados; a liga fica com 9 clubes.
5. **Decisões tomadas, com o motivo:**
   - (a) **identidade pelo alvo do link da Wikipédia, com duas exceções:**
     - o link "SC Wacker" redireciona para o artigo do Admira Wacker, que cobre três clubes que jogaram entre si: SK
       Admira, SC Wacker Wien (até a fusão de 1971) e VfB Mödling (até a fusão de 1997). Nesse artigo vale o nome visível:
       Wacker Viena e VfB Mödling são clubes próprios, e o título de 1946/47 é do Wacker Viena;
     - o link "SV Austria Salzburg" é do clube refundado em 2005, que nunca jogou a 1ª divisão. Nas temporadas antigas,
       a Wikipédia o usa para o Austria Salzburg de antes de 2005, então fica no Red Bull Salzburg (o mesmo clube);
   - (b) **Innsbruck separado como os links:** Wacker Innsbruck (até 1986), Swarovski Tirol (1986–1992), Tirol Innsbruck
     (1993–2002) e Wacker Innsbruck (2002). Os 10 títulos de Innsbruck ficam 5 + 2 + 3;
   - (c) **clubes que o ogol junta num código e a Wikipédia separa** (Innsbruck, Klagenfurt, Linz, Nicholson/FC Wien,
     Reichsbahn/Ostbahn, Radenthein): fica o membro que está nas tabelas da temporada;
   - (d) **resultados de mesa** pelas notas da RSSSF ("awarded 1-1/win Hertha", "awarded 0-0 win to ..."): 1914/15,
     1915/16, 1938/39, 1940/41 (5 jogos), 1941/42 e 1942/43 (2). Os 3-0 do ogol de 1911/12 a 1913/14, 1924/25, 1957/58 e
     1960/61 a 1963/64 ficam como W.O.; os gols de campo valem para as tabelas, quando fecham;
   - (e) **placar corrigido:** 1986/87, Admira x Grazer AK 5-0 (o ogol dá 4-0; a matriz da Wikipédia e as duas tabelas
     dão 5-0); 2012/13, Wacker Innsbruck x Sturm 0-3 (interrompido com 0-1; a matriz da Wikipédia dá 0-1).
6. **O que não deu para coletar:**
   - autores dos gols e cartões antes de 2006/07 e de 2011/12 a 2013/14 (a ESPN tem os jogos, quase sem lances);
   - artilheiros de 1911/12 a 1919/20 (a lista da RSSSF começa em 1920/21).

   Fonte possível: a ficha de cada jogo no ogol e o arquivo da Bundesliga (bundesliga.at).
7. **Onde a revisão deve olhar primeiro:**
   - a identidade do Admira / Wacker Viena / VfB Mödling e do Austria Salzburg (as exceções à regra do link);
   - os jogos decididos fora de campo dos primeiros anos e da guerra (placar 3-0 com gols de campo nas tabelas);
   - 1960/61 a 1963/64: muitos placares do ogol trocados pelos da matriz da Wikipédia (fecham com as tabelas).
8. **Próxima tarefa:** Hungria (rank 18 da UEFA). Pesquisar o escopo e mandar a proposta ao Guilherme antes.

## Correções da revisão de 03/12 — "Antes da próxima coleta" e "Errado no ar" — 04/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Plano: `docs/revisao/plano-coleta-europa.md`.

1. **Ids corrigidos:**
   - **Antes da próxima coleta:**
     - (1) rebaixados: NOR1-002, SUI1-001, AUT1-001, BEL1-001, CYP1-004, GRE1-003, TUR1-002;
     - (2) tabela publicada casada pelo nome: POL1-002, CYP1-001, CYP1-002, CYP1-003, TCH1-001, CL4-037;
     - (3) ano "0000": SCO1-001 (586 datas com o ano pela temporada; 88 "0000-00-00" ficam sem data);
     - (4) punição só da RSSSF: SCO1-003, GDR1-002, GRE1-004;
     - (5) datas do ogol: CZE1-002 (598 datas pela RSSSF, de 1993/94 a 2008/09), BEL1-004 (5 datas), AUT1-004;
     - (6) mando: TUR1-004.
   - **Errado no ar:** CL4-023, RC4-004 (e RC4-005), POL1-001, TUR1-001, GRE1-002, SCO1-004, BEL1-001; pelas decisões de
     04/12: GRE1-001 (D-32 b) e NED1-001 (D-40).
   - **Áustria inteira (9 ids):** CL4-023, CL4-037, AUT1-001 a AUT1-007 (AUT1-002 e AUT1-007 pela D-29 h).
2. **Commit:** o deste recado ("Coleta Europa: correções da revisão de 03/12 (antes da próxima coleta e errado no ar)").
3. **Teste de carga:** as 15 ligas "-> OK" (aut-1, nor-1, sui-1, den-1, bel-1, cyp-1, gre-1, tur-1, tch-1, pol-1,
   sco-1, gdr-1, cze-1, ita-1, ned-1).
4. **Pedidos ao banco e ao painel:**
   - recarregar as 15 ligas acima;
   - **aut-1:** Innsbruck num clube só ("Wacker Innsbruck", 10 títulos; o de 2002 à parte), pela D-29 h; o
     "Wiener Neustadt" virou dois clubes ("1. Wiener Neustädter SC", de 1908, e "SC Wiener Neustadt", de 2008); somem
     as chaves "Swarovski Tirol", "Tirol Innsbruck" e "Wiener Neustädter SC (1908)"; 104 jogos falsos do SVS Linz saem;
   - **resultado de mesa** marcado com `resultado_especial = awd` em mais jogos (aut-1: 53, pelas notas da RSSSF);
   - **gre-1:** os vices de 2007/08 a 2016/17 mudam (D-32 b); **ned-1:** campeões de 1892/93 (HFC) e 1896/97 (RAP);
   - **ita-1:** 4 vices novos e cerca de 2.400 jogos de volta com o mando trocado; 48 jogos de finais e desempates
     que faltavam (1920/21 a 1925/26);
   - **ao agente Ásia:** `coleta/irn-1/ler_rsssf.py` e `coleta/uae-1/ler_rsssf.py` têm um caractere chr(8) (um `\b` de
     expressão regular que virou backspace); o bel-1 tinha o mesmo e foi corrigido.
5. **Decisões tomadas, com o motivo:**
   - (a) **membro da liga** (para "rebaixado"): quem joga nos primeiros 45 dias da temporada ou tem metade da mediana de
     jogos (`coleta/comum-europa/rebaixados.py`): o máximo errava nos anos com grupo final (tur-1 1962/63) e um quarto
     errava no grupo de acesso da Suíça; testado em 8 ligas com a varredura de rebaixados da revisão;
   - (b) **W.O.:** o 3-0 do ogol que fecha com as tabelas e difere da matriz da Wikipédia é placar de campo (a matriz troca
     o mando; a RSSSF confirma em 1960/61, 1924/25 e outros); W.O. só pelas notas "awd" da RSSSF ou quando as tabelas
     contam os gols de campo;
   - (c) **datas:** o ano errado se corrige sozinho; dia ou mês diferente só com duas fontes contra o ogol (cze-1 RSSSF e
     transfermarkt; bel-1 football-data e transfermarkt; aut-1 1995/96 RSSSF e transfermarkt);
   - (d) **artilheiros da Áustria:** 1911/12 a 1919/20 pela Wikipédia alemã; 1969/70 Kaltenbrunner pelo Sport-Club (lista
     e artigo dele na Wikipédia alemã); 1996/97 Wagner com 21 gols (RSSSF e Wikipédia inglesa contra os 28 da alemã);
   - (e) **cyp-1:** a ordem da RSSSF quando a tabela dela fecha melhor com os jogos (1959/60) ou pela regra da época (1938/39).
6. **O que não deu para fazer agora** (fica na parte de cada liga no plano):
   - sco-1: as 88 datas "0000-00-00" e as datas trocadas de SCO1-002 pedem o fitbastats (fonte nova);
   - pol-1: datas de 1962/63 a 2005/06 (POL1-003) pedem o 90minut; 1993/94 sem conferência pela RSSSF (a página traz a
     II liga; falta ler o bloco "division 1" da polhist);
   - aut-1: cerca de 280 datas do ogol diferem da RSSSF em dias, sem 3ª fonte;
   - ita-1: RC4-006 (1912/13, 6 jogos repetidos em duas fases) e os 15 pares que ainda repetem o mando (desempates).
7. **Onde a revisão deve olhar primeiro:** a regra nova de "rebaixado" (rodar `revisao/EUD/rebaixados.py` nas 8 ligas);
   os W.O. da Áustria; os jogos novos do ita-1 antigo.
8. **Próxima tarefa:** seguir o plano de cima para baixo (Turquia, Grécia, ...); a Hungria depois do ok do Guilherme.

## Correções da revisão de 03/12 — plano por liga (2ª parte) — 08/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Plano: `docs/revisao/plano-coleta-europa.md`, de Turquia a
"Várias ligas" (a 1ª parte, "Antes" e "Errado no ar", está na seção anterior).

1. **Ids corrigidos:**
   - **tur-1:** TUR1-003, TUR1-005, TUR1-006, TUR1-008 (artilheiros antigos pela Wikipédia tr), TUR1-009, TUR1-011,
     TUR1-012, TUR1-013, PN4-013;
   - **gre-1:** GRE1-005, GRE1-006, GRE1-007;
   - **cyp-1:** CYP1-005, CL4-014 ("Omonia Nicosia", o cadastro do gre-1), CL4-024;
   - **pol-1:** POL1-003 e POL1-004 (datas, hora e público do 90minut.pl; 19.224 de 19.285 jogos casados), POL1-007;
   - **sui-1:** SUI1-002, SUI1-003, SUI1-005, SUI1-008, SUI1-007 (D-64 d: FC Neuchâtel de 1898-1905 à parte do Xamax);
   - **nor-1:** NOR1-001, NOR1-003, NOR1-004, NOR1-005;
   - **den-1:** DEN1-001, DEN1-002, DEN1-003 (Wikipédia da), DEN1-004 (haslund.info: 6.892 de 6.919 jogos de 1945/46 a
     1990 com data), DEN1-006 (D-64 c: B 1901, Horsens fS, Haderslev FK e Helsingør IF separados das "overbygninger");
   - **sco-1:** SCO1-001 (o resto, pelo fitbastats), SCO1-002, SCO1-007, SCO1-005 (D-62: Queen's Park e Raith Rovers
     caem em 1938/39);
   - **bel-1:** BEL1-002, BEL1-005 (lista de artilheiros da Wikipédia en), BEL1-006;
   - **ned-1:** NED1-003, NED1-004, NED1-005, NED1-006;
   - **gdr-1:** GDR1-001, GDR1-002, GDR1-003 (5 desempates fora da tabela), GDR1-007, GDR1-008, GDR1-004 (D-64 e: SG
     Planitz no FSV Zwickau, também no ger-1), GDR1-005 (D-64 f: Motor Dessau no Dessau 05), GDR1-009 (D-64 g, com nota);
     GDR1-006 fica como está (D-29 c);
   - **cze-1:** CZE1-001, CZE1-003;
   - **tch-1:** TCH1-002 (artilheiros de todas as temporadas pela Wikipédia cs), CL4-015 ("DFC Praga", o cadastro do ger-1);
   - **ita-1 (1898-1929):** RC4-006 (1912/13: os 6 jogos das seções mantidos no grupo final contam uma vez; o "Verona"
     da tabela é o Hellas de 1907), RC4-007 (713 jogos sem data caem para 138), RC4-008 (fases em português e na ordem
     das datas);
   - **fra-1:** RC4-017, FR-013 (nota do Lyon OU), CL4-017 (D-64 a: "FC Nancy (1935)" à parte da AS Nancy-Lorraine);
   - **por-1:** PT-019 (todos os jogos com gols desde 1999/00 têm autor);
   - **ger-1:** DE-009, DE-010 (de 36 jogos sem autor desde 2001/02 restam 10);
   - **várias ligas:** RC4-015 (uma grafia por jogador no clube), RC4-016 (nome usual dos artilheiros: Pinga, Matateu,
     Hulk, Sonny Anderson, Klaas-Jan Huntelaar...).
2. **Commit:** o deste recado ("Coleta Europa: correções da revisão de 03/12 (plano por liga)").
3. **Teste de carga:** as 17 ligas "-> OK" (tur, gre, cyp, pol, sui, nor, den, bel, sco, ned, gdr, ger, cze, tch, ita,
   por, fra). O `db/futebol.db` local foi recriado em 08/12 com 22 competições, sem as europeias: por isso o teste conta
   os clubes como "novos".
4. **Pedidos ao banco e ao painel:**
   - recarregar as 17 ligas acima;
   - **cadastros que mudam:** "DFC Prag" (tch-1) some e vira o "DFC Praga" do ger-1; "FC Nancy (1935)" novo (fra-1,
     1946/47-1962/63); "FC Neuchâtel" novo (sui-1); B 1901, Horsens fS, Haderslev FK e Helsingør IF novos (den-1);
     "Omonia" vira "Omonia Nicosia"; Planitz e Motor Dessau entram no FSV Zwickau e no Dessau 05;
   - **nomes de jogadores:** cerca de 2 mil linhas de gols mudam de grafia (acentos) nas ligas regeneradas; o site
     passa a somar Liédson, Aílton, Élber etc. num nome só;
   - **ita-1:** 128 jogos de 1921/22 CCI, 1922/23 e 1924/25 voltam ao mando certo (o RC4-005 da 1ª parte os tinha
     invertido: calendário de um lado só); ids das partidas antigas mudam (ordem por data);
   - **escudos (já pedidos):** CYP1-006, DEN1-005 e CL4-036 (calendários do ogol da DDR-Oberliga); nota do POL1-005 no
     painel.
5. **Decisões tomadas, com o motivo:**
   - (a) **grafia do jogador:** no mesmo clube, nomes iguais a menos de acento, hífen ou maiúscula são uma pessoa só; fica
     a grafia com mais acentos (a da língua dele). Exceções em `DOIS_JOGADORES`: Pepe e Pepê (Porto), Schöll (1968) e
     Scholl (1994) no Hamburgo;
   - (b) **transfermarkt** como 3ª fonte de autores (`coleta/comum-europa/transfermarkt.py`), só quando a ESPN, a RSSSF
     e o ogol faltam ou não fecham, e só se a soma fecha com o placar; minutos conferidos com o ogol nos gols em comum;
   - (c) **ita-1, data do calendário:** vale pelas linhas do rowspan; a de um jogo adiado só na linha dela; tabela nova
     zera a data;
   - (d) **"Camara Do Amaralo Leandro"** (Dortmund, 15/03/2003) fica como está: não deu para saber se é o Léandro (o de
     "De Deus Santos Leandro", agora "Leandro").
6. **O que não deu para fazer agora:**
   - TUR1-007 e CZE1-004 (só com a súmula); NOR1-006, SUI1-006 e POL1-006 (artilheiros: falta 3ª fonte; o 90minut não
     traz); SUI1-004 (rodadas de 1952/53 a 1958/59: só com jornal);
   - FR-009 (os 99 jogos de 1 ou 2 dias) e FR-017: só com jornal da época;
   - PT-010 (1938/39 Belenenses x Sporting e 1939/40 Académico do Porto): o transfermarkt repete o ogol, a RSSSF e as
     Wikipédias não têm data; PT-020 (árbitro: 11 mil fichas);
   - DE-010: os 10 jogos restantes (2001/02 em diante) e 63 de 1999/00 e 2000/01 esperam a ficha do transfermarkt, que
     respondeu 405 (bloqueio) no meio do download: rodar `python coleta/ger-1/baixar.py tm` e o importador mais tarde;
   - ita-1: 1927/28, a Wikipédia dá "11 dic." a duas rodadas seguidas do Grupo B (9 clubes com 2 jogos no dia);
   - den-1: 11 casos de clube com 2 jogos no mesmo dia nas datas do haslund (1956/57 a 1980).
7. **Onde a revisão deve olhar primeiro:** a regra de grafia de jogador (falsos pares como Pepe e Pepê); os autores
   vindos do transfermarkt (por-1: 146 gols); as datas novas do ita-1 antigo; o mando de 1921/22 CCI no ita-1.
8. **Próxima tarefa:** com o ok do Guilherme, commit e push; depois a Hungria (escopo antes).

## Complemento — pendências da revisão com fontes novas — 09/12/2026

Para o agente 1 e o agente de revisão. Dos 10 ids que ficaram em "O que não deu" no recado de 08/12:

1. **Corrigidos:**
   - **TUR1-007:** Trabzonspor 4-0 Gaziantepspor (10/02/2012), pela súmula da federação (tff.org, macId=99076) e pela
     tabela oficial (decisão do Guilherme, 09/12: o resultado oficial). A lista de gols da súmula e a da ESPN trazem um gol
     do Sapara (69'), que fica só na observação; os 4 gols do Trabzonspor ficam com autor;
   - **POL1-006:** 1934 Wilimowski 34, 1950 Anioła 21, 1981/82 Kapica 15 (bloco da temporada na RSSSF, polhist, e
     Wikipédia pl, contra a lista poltops); 1932 (16) estava certo;
   - **SUI1-006:** 13 temporadas pelas listas das Wikipédias de e fr, que concordam entre si; 1977/78 Künzli pelo
     Lausanne-Sport; "Branislav Vukosavljević"; 2018/19 e 2022/23 ficam (a fr confirma a RSSSF).
2. **Conferidos, sem mudança (o pacote estava certo):** NOR1-006 (rsssf.no: 1982 dividido, 2012 14 cada, 2014 25),
   CZE1-004 (eurofotbal.cz: 29 e 18).
3. **Fonte nova, sem mudança:** FR-017: o pari-et-gagne.com dá os placares da Wikipédia fr; em 1937/38 o ogol e a RSSSF
   (matriz e tabela) dão os da base: fontes divididas, só o jornal decide.
4. **Seguem abertos:** SUI1-004 e PT-010 (a RSSSF não tem as páginas; o worldfootball.net passou a cobrar; os arquivos de
   jornal recusaram a conexão), FR-009 (sem fonte de datas jogo a jogo), PT-020 (volume: milhares de fichas).
5. **Pedido ao banco:** recarregar tur-1, sui-1 e pol-1 (fra-1 só mudou texto). Teste de carga: as 4 "-> OK".

## Recado de fim de coleta — hun-1 — 09/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `hun-1`, Campeonato Húngaro (1ª divisão), de 1901 a 2025/26: os 124 títulos que a federação (MLSZ)
   reconhece, como a lista da RSSSF (escopo aprovado pelo Guilherme em 09/12/2026). Ficam de fora 1914 e 1915 (não
   oficiais), 1944 e 1956 (abandonados) e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Húngaro (hun-1), 1901 a 2025/26").
3. **Números:** 124 edições, 23.938 jogos, 75.637 gols, 115 clubes; 85 temporadas fecham com as duas tabelas publicadas
   (Wikipédia e RSSSF); títulos por clube iguais aos da RSSSF (Ferencváros 36, MTK 23, Újpest 20, Honvéd 14, Debrecen 7,
   Vasas 6, Győri ETO 5, Csepel 4, Videoton 3, BTC 2, Nagyváradi AC, Vác, Dunaújváros FC e Zalaegerszeg 1). Teste de
   carga "-> OK"; varreduras da revisão: só 3 avisos "Grupo Grupo" (os grupos de 1945/46, 1970 e 2000/01).
4. **Pedidos ao banco e ao painel:**
   - carregar `hun-1` (pacote em `data/coleta/hun-1/pacote/`); países novos no pacote: HUN, e ROU, SRB, SVK para os clubes
     das regiões anexadas (Nagyváradi AC, campeão de 1943/44, é de Oradea, Romênia);
   - o "VSS Košice" (Kassai AC, 1908/09 e 1939/40) é o mesmo clube do tch-1, de propósito;
   - sem autores dos gols, cartões e datas antes de 2000/01: a Artilharia do painel vem da lista de artilheiros;
   - escudos: os do ogol (calendários em `data/cache/ogol-hun-1/`, desde 2000/01); os clubes antigos não estão no ogol.
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** a matriz da Wikipédia até 1999/00 (o ogol só tem os jogos desde 2000/01) e em 2000/01 e 2001/02 (o
     ogol não separa as fases; as datas vêm dele pelo par e pelo placar); o ogol desde 2002/03;
   - (b) **W.O.** ("+:-" na matriz): 3-0 para o vencedor, `awd`, sem gols nas tabelas (como o "DA" da Áustria);
   - (c) **placar da matriz que não fecha:** fica a matriz nos jogos (as duas matrizes, Wikipédia e RSSSF, dão o mesmo) e
     os números publicados na classificação; só se inverte o placar quando os dois clubes passam a fechar com as duas
     tabelas (2 jogos);
   - (d) **identidade:** pelos links da Wikipédia; o link do Dunaújváros PASE (1998) usado para o clube de 1952 em 1969,
     1977/78 e de 1998/99 a 2002/03 fica no clube de 1952; o MOGÜRT de 1947/48 é o FőTAXI (a matriz o liga à fábrica
     Ikarus); FC Nagykanizsa e Nagykanizsai Olajbányász num cadastro;
   - (e) **fase nacional da era amadora:** pela RSSSF, sem data e sem mando; em 1924/25 e 1925/26, o torneio inteiro
     (quartas, semifinais e final), com os clubes do interior no fim da classificação e sem a marca de rebaixado;
   - (f) **1970:** grupos A e B e os confrontos de colocação (a final Újpest x Ferencváros); 1945/46: grupos Leste e
     Oeste, grupo do título e de rebaixamento; 1988/89: empate nos pênaltis (2 pontos ao vencedor, 1 ao perdedor).
6. **O que não deu para fazer:**
   - datas, autores dos gols e cartões antes de 2000/01 (fonte possível: magyarfutball.hu, jogo a jogo);
   - rebaixados sem a marca da Wikipédia, a confirmar se foi fusão ou retirada: Postás 1905, Phöbus 1938/39, Dorog e
     Soroksár 1946/47, Vörös Meteor 1973/74, SZEOL 1976/77, Gázszer 1998/99;
   - 2023/24 Videoton x Kisvárda: as tabelas contam um resultado diferente dos três jogos (o ogol e a matriz concordam);
   - 5 artilheiros sem um clube só na lista da RSSSF (dois clubes na temporada, ou "Budapesti FC" em 1901-1902).
7. **Onde a revisão deve olhar primeiro:** as temporadas com tabela divergente (lista no fim de `docs/coleta/hun-1.md`),
   a fase nacional de 1924/25 e 1925/26, a identidade do Dunaújváros (1952 x PASE) e de Nagykanizsa, e 2000/01-2001/02.
8. **Próxima tarefa:** a Croácia (rank 19), com o escopo para o Guilherme antes.

## Recado de fim de coleta — cro-1 — 09/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `cro-1`, Campeonato Croata (1ª divisão, Prva HNL; desde 2022/23 SuperSport HNL), de 1992 a 2025/26:
   os 35 títulos desde a independência, como a lista da RSSSF (escopo aprovado pelo Guilherme em 09/12/2026). Ficam de
   fora os regionais antes de 1941, os campeonatos da guerra (1940/41 a 1943/44), 1946 e as ligas da república dentro
   da Iugoslávia, e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Croata (cro-1), 1992 a 2025/26").
3. **Números:** 35 edições, 7.010 jogos (todos com data), 18.487 gols, 41 clubes; 32 temporadas fecham com as duas
   tabelas publicadas (Wikipédia e RSSSF); nas outras 3 (2006/07, 2010/11, 2011/12) a RSSSF tem um erro e a outra fecha
   (explicado no relatório). Títulos iguais aos da RSSSF: Dinamo Zagreb 26, Hajduk Split 6, Rijeka 2, NK Zagreb 1. Teste
   de carga "-> OK"; varreduras da revisão: só 8 avisos "clube 2 jogos no mesmo dia" em 28/04/1996 (item 6).
4. **Pedidos ao banco e ao painel:**
   - carregar `cro-1` (pacote em `data/coleta/cro-1/pacote/`); país novo: CRO;
   - sem autores dos gols e cartões: a Artilharia do painel vem da lista de artilheiros (RSSSF, nomes sem acento);
   - escudos: os do ogol (calendários em `data/cache/ogol-cro-1/`, todas as temporadas);
   - 1992 é temporada de ano civil (rótulo "1992"; as outras são "1992/93" em diante).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol em todas as temporadas; tabelas e matrizes da Wikipédia; a página de cada temporada da RSSSF
     (jogos com data desde 1997/98) para conferir;
   - (b) **ogol x RSSSF:** placar ou mando do ogol trocados pelos da RSSSF quando a matriz da Wikipédia concorda com ela e
     as tabelas não fecham pior: 2014/15 Slaven x Osijek 2-0, 2016/17 Dinamo x Rijeka 5-2, 2017/18 Cibalia x Istra 1961
     1-4 (placar); 2008/09, 2017/18 e 2018/19 (mando, em clubes que dividem estádio); e uma data (2015/16 Lokomotiva x
     Hajduk, 20/02/2016, que o ogol dá em 20/03, dia da 28ª rodada);
   - (c) **W.O.:** marcados `awd` pela RSSSF, com o placar dado pela federação (2013/14 Dinamo x Hajduk 3-0, abandonado
     com 1-0; 2014/15 Dinamo x Hajduk 3-0, o Hajduk não foi; 1995/96 dois do Marsonia; 2011/12 os 8 do Varaždin);
   - (d) **1995/96:** liga A + a 2ª fase inteira (grupo do título e play-off da liga A, aqui "Grupo de rebaixamento"),
     com os dois clubes da liga B que a jogaram (Hrvatski Dragovoljac e Suhopolje) só com esses jogos; liga B fora;
     pontos de bônus em `ajuste_pontos`; ninguém caiu;
   - (e) **grupos finais:** 1997/98 e 1998/99 com a metade dos pontos da fase regular (arredondada para cima); 2000/01 a
     2005/06 somando os pontos;
   - (f) **identidade:** pelos links da Wikipédia (Croatia Zagreb = Dinamo; Varteks = Varaždin de 1931, separado do
     Varaždin de 2012; Istra antigo separado do Istra 1961; Vukovar '91 separado do Vukovar 1991); o código 12437 do ogol
     ("Pomorac") é o Primorac Stobreč em 1993/94 e 1994/95;
   - (g) **2011/12:** o Varaždin, excluído (não jogou duas partidas), fica como rebaixado, com os 30 jogos, como a RSSSF.
6. **O que não deu para fazer:**
   - autores dos gols e cartões (sem ESPN e football-data; a RSSSF não traz);
   - 1995/96: as rodadas 8 e 9 do play-off da liga A têm a mesma data (28/04/1996) no ogol e na RSSSF; uma está errada,
     sem 3ª fonte (a Wikipédia croata respondeu 429).
7. **Onde a revisão deve olhar primeiro:** 1995/96 (o formato com as ligas A e B), as trocas de placar e de mando pela
   RSSSF (item 5 b), 2011/12 (Varaždin) e a identidade dos clubes de mesmo nome (Varaždin, Istra, Vukovar).
8. **Próxima tarefa:** a Suécia (rank 20), com o escopo para o Guilherme antes.

## Parecer da revisão de 10/12 — parte 1 (consertos de código) — 15/12/2026

Para o agente de revisão e o agente 1. Os 4 consertos que vinham antes de novas coletas:

1. **RC5-041 (cze-1):** `rsssf_cze.jogos` só aceita a data quando a palavra entre colchetes é o nome de um mês
   ("[Sep 26]", "[Sept. 26]", "[September 26]") e a data existe; "[Janda 82]" (autor de gol) não vira mais "Jan 82".
   Voltaram as 20 datas impossíveis e mais 14 falsas que pareciam válidas ("[Mayer 12]" lido como "May 12").
2. **RC5-046:** `coleta/comum-europa/testar_carga.py` trava o pacote com data de ano 0000, que não existe ou fora da
   temporada (como o teste do Brasil). Rodado nas 22 ligas: só o tur-1 1927 (Şampiyonası) Eskişehir Tayyare x Giresun
   Hilalspor com 1924-09-02 (erro de digitação do artigo da Wikipédia), corrigido para 1927-09-02 com a observação
   (`DATA_ERRADA` em `coleta/tur-1/antigo.py`).
3. **RC5-040:** no gre-1 antigo, os 8 ajustes que só a RSSSF trazia (1946/47 Iraklis e Makedonikos, 1948/49
   Panathinaikos e Aris, 1950/51 Iraklis, 1956/57 Ethnikos e Panargiakos, 1958/59 Apollon Kalamarias) estão confirmados
   na Wikipédia grega e não são punição: são derrotas por W.O. (0 ponto em vez de 1 no sistema 3-2-1); o motivo vai na
   observação da linha e da edição (`CONFIRMADOS` em `coleta/gre-1/antigo.py`). Sem a 2ª fonte o ajuste da RSSSF não
   entra: barrou o "-1" do Panachaiki em 1953/54 (a Wikipédia grega dá 13 pontos, os dos jogos). No gre-1, tur-1 e bel-1
   modernos, a punição só da RSSSF agora precisa de uma 2ª fonte (`PUNICOES_RSSSF`, vazio hoje: nenhuma mudança).
   Fica anotado no 1946/47: a Wikipédia grega dá a AEK também zerada no jogo com o Iraklis (16 pontos); sem 3ª fonte, fica
   a vitória da RSSSF.
4. **Regras da hun-1** (HUN1-004, HUN1-007, HUN1-011): entram na parte 2, com as correções da hun-1.

Pedido ao banco: recarregar cze-1, gre-1 e tur-1. Teste de carga das três "-> OK".

## Recado do agente 1 de 15/12 (aviso 10): SUI1-009, ES-013 e AUT1-008 — 15/12/2026

Para o agente 1 e o agente de revisão.

1. **SUI1-009 (sui-1):** de 1995/96 a 2002/03 a observação da edição não chama mais de "punições" os pontos de partida
   do grupo final: agora diz "pontos de partida do grupo final (a metade dos pontos da fase regular): Grasshopper 22;
   ...". A única punição do período, Luzern -2 em 2002/03, segue como "punições" (`de_partida` em
   `coleta/sui-1/importar.py`).
2. **ES-013 (esp-1):** entradas `epoca:` no `clubes.csv` (`EPOCAS` em `coleta/esp-1/importar.py`), com o nome do fim de
   cada temporada nas páginas da es.wikipedia: Atlético de Madrid = Athletic de Madrid (1928/29-1938/39), Athletic
   Aviación (1939/40), Atlético Aviación (1940/41-1945/46; a es.wikipedia já escreve Atlético de Madrid em 1946/47);
   Athletic Bilbao = Atlético de Bilbao (1940/41-1971/72); Real Madrid = Madrid FC (1931/32-1939/40); Espanyol = Español
   (1928/29-1994/95); Real Sociedad = Donostia (1931/32-1939/40); Betis = Betis Balompié (1931/32-1939/40).
3. **AUT1-008, parte de época (aut-1):** `EPOCAS` em `coleta/aut-1/importar.py`, sem os patrocínios (Casino, Wüstenrot,
   Energie): Red Bull Salzburg = Austria Salzburg (1953/54-2004/05); Austria Viena = Amateure (1911/12-1925/26) e
   Austria/WAC (1973/74-1976/77); Wacker Innsbruck = SSW Innsbruck (1971/72-1985/86, a Spielgemeinschaft com o Wattens,
   pela de.wikipedia), Swarovski Tirol (1986/87-1991/92) e Tirol Innsbruck (1993/94-2001/02); Admira Wacker = Admira
   (1919/20-1970/71). A parte dos escudos do AUT1-008 é do `baixar_escudos.py` (agente 1).
4. Ao gerar de novo, o esp-1 e o aut-1 receberam também o que o código comum já fazia nas outras ligas: as colunas
   `pontos_empate`, `pontos_derrota`, `co_campeao` e `oficial` (vazias) no `edicoes.csv` do esp-1 e os nomes de jogador
   com acento do `nomes_jogadores.py` em `gols.csv` e `cartoes.csv` (ex.: "Darío Silva", "Patrick Bürger"). Nenhum
   placar, data ou tabela mudou.

Pedido ao banco: recarregar esp-1, aut-1 e sui-1. Teste de carga das três "-> OK".

## Parecer da revisão de 10/12 — parte 2 (hun-1) — 15/12/2026

Para o agente de revisão e o agente 1. As correções da hun-1 (HUN1-001 a HUN1-022) com as decisões D-70 a D-74 e as
regras novas (HUN1-004, HUN1-007, HUN1-011). A 3ª fonte nos casos apontados: magyarfutball.hu (tabelas finais e notas),
transfermarkt e Wikipédia húngara, pelos arquivos que a revisão baixou (`data/cache/revisao/HUN1/`); cada correção fica
como constante em `coleta/hun-1/importar.py`, com a fonte no comentário e na observação do jogo ou da linha.

Resultado: 124 edições, 24.015 jogos (eram 23.938: entram os 75 jogos dos grupos de rebaixamento de 2001/02 a 2003/04 e
os 2 jogos anulados de 1983/84). Classificações iguais às do magyarfutball (`revisao/HUN1/comparar_mf.py`): 107 de 124
(eram 85). As 17 que diferem: 1905, 1912/13, 1917/18, 1918/19 e 1922/23 (fontes divergem em um jogo ou um gol, anotado
na edição); 1945/46, 1970 e 2001/02 (o magyarfutball tem a tabela de uma fase só); 1970/71 (o magyarfutball sem o
bônus); 1988/89 (formato das colunas de pênaltis); 1920/21 e 1974/75 (linhas a mais no magyarfutball: fora de
competição e o Vörös Meteor, que se fundiu no meio de 1974/75); 1921/22 (um número); 1945 (Nemzeti SC 5 x 3 pontos);
1971/72 (o Ferencváros com 29 jogos na matriz); 1983/84 (V-E-D do Nyíregyháza e do Diósgyőr); 2000/01 (4º e 5º: fica a
ordem da Wikipédia e da RSSSF).

1. **HUN1-001 (1945/46, D-74):** classificação pelos grupos finais com os números publicados (18 jogos: os 8 da 1ª fase
   entre os clubes do grupo + 10 novos; `LEVA_SO_DO_GRUPO`), depois os eliminados (21º a 28º); sem os ajustes de -13 a
   -36; o Zuglói MADISZ num cadastro só, o Zuglói SE (28 clubes).
2. **HUN1-002 (2000/01, D-74):** classificação = tabela da 2ª fase (22 jogos + o bônus da 1ª, em ajuste_pontos, chamado
   de bônus); 13º a 16º pela 1ª fase (`ULTIMA_FASE`). Újpest x Győri ETO (4º e 5º, 40 pontos): fica a ordem da Wikipédia
   e da RSSSF; o magyarfutball inverte (anotado).
3. **HUN1-003 (2001/02 a 2003/04):** o grupo de rebaixamento (só clubes da NB I) entra como fase "Grupo de rebaixamento"
   (75 jogos); os grupos somam os pontos da fase regular (o texto de "metade dos pontos" saiu). Achado novo em 2001/02:
   na matriz do grupo de rebaixamento os jogos do Sopron e do Debrecen estão trocados (os dois fecham com as tabelas e os
   10 jogos batem com o ogol: Debrecen 6-3 Vasas, Sopron 1-3 Haladás...).
4. **HUN1-004 (rebaixados):** 14 "não caiu" com o motivo (`NAO_REBAIXADOS`): 1902 Budapesti SC (sem motivo nas fontes),
   1904 BTC, 1905 Postás, 1925/26 BEAC, Erzsébeti TC e Törekvés (a liga profissional de 1926/27), 1938/39 Phöbus, 1939/40
   MTK, 1948/49 Szentlőrinci AC, 1949/50 Gamma FC (Teherfuvar), 1953 Szegedi Honvéd, 1973/74 Vörös Meteor, 1998/99
   Gázszer, 2003/04 Siófok (D-73). 1920/21 e 1976/77 saem pela identidade (item 5). Os "a confirmar": 1945 (os 3 últimos
   do campeonato de Budapeste não entraram em 1945/46: ficam rebaixados); 1946/47 Dorog e Soroksár (o magyarfutball
   confirma a queda). Os rebaixados batem com a marca vermelha do magyarfutball em todas as temporadas que ela tem.
5. **HUN1-005 (identidade, D-71):** o link "Turul FC" (o "VII. Kerület" de 1920/21) vai ao VII. Kerületi SC; o
   "Szegedi Egységes Oktatási Labdarúgó SC" ao Szegedi EAC (SZEOL); o Zuglói MADISZ da 1ª fase de 1945/46 ao Zuglói SE
   (`LINK_TEMPORADA`).
6. **HUN1-006:** 33 FC x Újpest (1910/11) e BAK x Magyar AC (1916/17) com os jogos trocados na matriz: corrigido
   (`TROCA_MATRIZ`), os dois fecham com as tabelas.
7. **HUN1-007 (regra):** mando invertido no ogol, quando a matriz tem o par ao contrário com o mesmo placar: vale a matriz
   (8 jogos: 2006/07 os 2 de REAC x Honvéd, 2009/10, 2010/11 os 2 de Debrecen x Szolnok, 2014/15 os 3). 2023/24 Videoton
   1-2 Kisvárda (sem matriz na temporada) pelo transfermarkt e pela RSSSF: Kisvárda 1-2 Fehérvár (`CORRIGE_MANDO`; fecha
   as duas tabelas, Videoton 54 e Kisvárda 31). Exceção: 2020/21 Videoton 1-1 Puskás (15/12/2020), em que o transfermarkt
   confirma o mando do ogol e a matriz põe o empate no outro lado (`MANDO_OGOL_CERTO`).
8. **HUN1-008:** as 10 datas pelo transfermarkt (e pela RSSSF onde tem), pelo código do jogo no ogol (`CORRIGE_OGOL`).
9. **HUN1-009:** os 8 placares pela Wikipédia húngara (1936/37, 1947/48, 1952, 1967) e pelo transfermarkt (1991/92,
   1992/93, 1993/94, 1996/97) (`CORRIGE_MATRIZ`); as temporadas fecham. As outras matrizes que não fecham (1905, 1932/33,
   1938/39, 1942/43, 1943/44, 1972/73, 1985/86) seguem com os números publicados: pedem a Wikipédia húngara.
10. **HUN1-010:** 1936/37 fecha com o 10-0; 1970 Diósgyőr e Tatabánya com os números publicados do grupo A (Wikipédia e
    magyarfutball; `PUBLICADOS_CONFIRMADOS`).
11. **HUN1-011 (regra):** pontos oficiais da RSSSF e do magyarfutball (`PONTOS_OFICIAIS`): 1983/84 Honvéd 39 (-5) e os 2
    jogos anulados (Volán x Honvéd e Diósgyőr x Nyíregyháza, "–" na matriz) como 0-0 decididos fora de campo, sem pontos;
    1994/95 SFAC Sopron 25; 1998/99 BVSC 26; 1999/00 Siófok 25; 1971/72 Ferencváros 36 (sem o -2 da Wikipédia).
12. **HUN1-012 (1988/89):** o ponto dos pênaltis fica nos clubes com números publicados; o Békéscsaba x Ferencváros com o
    vencedor dos pênaltis trocado na matriz (`PENALTI_VENCEDOR`): Ferencváros 59, Győri ETO 56, Békéscsaba 46,
    Zalaegerszeg 34, Dunaújváros 26.
13. **HUN1-013 (D-72):** a fase nacional fica fora dos números da liga (MTK 1924/25 22 jogos e 38 pontos); os clubes do
    interior não estão na classificação (a varredura os lista em "jogou e não está na classificação", que a D-38 prevê).
14. **HUN1-014:** VAC em 12º em 1925/26, com a observação (`POSICAO_OFICIAL`).
15. **HUN1-015 (D-70):** os 19 jogos do Szeged LC anulados (`n/p`, o placar de campo na observação); os 17 do Gázszer com
    ele (clube, data e rodada pelo transfermarkt; `VAGA_VENDIDA`); a classificação com a linha oficial do Pécsi MFC (32
    jogos) e a nota.
16. **HUN1-016 (1970):** o 2º jogo de cada confronto de colocação com o placar certo (os dois placares da tabela são do
    ponto de vista do time 1); a final com as datas (06/06 e 27/06/1970) e ida e volta; os confrontos fora dos números
    da classificação, para todos.
17. **HUN1-017:** 2007/08 Róbert Waltner (Zalaegerszeg), 18 gols (`ARTILHEIRO_CERTO`).
18. **HUN1-018:** nomes limpos ("Lajos Tichy", "József Takács II", "József Jeszmás"); os gols de 1905, 1917/18 e 1933/34
    divergem sem 3ª fonte: fica a RSSSF, anotado no relatório.
19. **HUN1-019:** as divergências de um jogo ou um gol anotadas na observação da edição (`DIVERGENCIAS`).
20. **HUN1-020:** "pontos de bônus" (1970/71, pelo campeonato de primavera de 1970; 2000/01) em vez de "punições"; sem
    texto de punição nos ajustes de fase; 2001/02 Dunaújváros com os 6 pontos devolvidos; a ficha lista as temporadas
    com jogos a menos ou a mais (1971/72 238 de 240; 1999/00 291 de 272, com os 19 anulados).
21. **HUN1-021:** 1943/44 e 1955 com os rebaixados do magyarfutball e a observação (`REBAIXADOS_SEM_SEGUINTE`).
22. **HUN1-022:** 2020/21 as rodadas dos dois Videoton x Diósgyőr pela RSSSF (`CORRIGE_RODADA`).

Fica aberto: as matrizes antigas do item 9 (Wikipédia húngara); 1902 Budapesti SC (motivo); o nome "Grupo Leste" /
"Grupo A" dos grupos de 1945/46, 1970 e 2000/01, que a varredura marca como "'Grupo Grupo'" (como em outros pacotes).

Pedido ao banco: recarregar hun-1 (ainda não está no banco). Teste de carga "-> OK"; varredura e datas repetidas sem
outra marca.

## Parecer da revisão de 10/12 — parte 3 (ritmo normal) — 15/12/2026

Para o agente de revisão e o agente 1. Feitos:

1. **RC5-042 (D-31):** edição sem campeão sem vice: ned-1 2019/20, ita-1 2004/05 e fra-1 1992/93 (`vice` vazio quando
   `sem_titulo`, nos três importadores); a observação da edição fica.
2. **RC5-095 (ita-1 2005/06):** a observação da edição diz que a Juventus foi rebaixada ao último lugar pelo Calciopoli e
   que o título foi dado à Inter (`OBS_EDICAO`).
3. **BEL1-006 (ficha):** a seção "Punições em pontos" sai da observação da edição ("punições: Clube -N pontos"), não do
   `ajuste_pontos`: o bel-1 fica só com 2016/17 Standard Liège -3 (sem o -17 da metade dos pontos e sem o ajuste do Racing
   Gent de 1926/27). Vale para todas as fichas (`punicoes_da_edicao` em `documentar.py`).
4. **RC5-037 (pol-1 2002/03):** Legia x Wisła Płock com a data e o placar do 90minut (3-0 em 11/05/2003; o ogol dava 1-0
   em 2002-05-11), que fecham as tabelas da Wikipédia (Legia 61-29, Wisła Płock 29-38) (`CORRIGE_OGOL`).
5. **RC5-038 (pol-1):** o formato de 1927 a 1962 diz "datas e público do 90minut, sem rodadas" (não mais "sem datas");
   o relatório e a ficha falam do público do 90minut e dos artilheiros de 1934, 1950 e 1981/82 já corrigidos (fica 1932).
6. **RC5-039 (nor-1 1996):** Vålerenga x Kongsvinger fica 0-0 com `awd` (o placar oficial das tabelas), com a vitória do
   Kongsvinger na observação; nas contas da tabela segue a vitória.
7. **RC5-043 (gdr-1):** o leitor da RSSSF aceita "20.ROUND", "5ROUND 15", "EOUND 18" e o "ROUND 19" repetido de 1977/78
   (o bloco anterior era a 18); as cinco temporadas ficam com 7 ou 8 jogos por rodada, sem rodada faltando.
8. **RC4-007 (ita-1):** o `{{TA|...}}` do calendário da it.wikipedia guarda o par do jogo: entram as datas dessas linhas
   (98 jogos) e 17 jogos que faltavam (1902 eliminatória piemontesa; 1921/22 CCI, 1923/24 e 1924/25 na Liga Sul); as
   tabelas de 1923/24 e 1924/25 passam a fechar, e as de 1921/22 ficam a um gol.
9. **RC5-044 (nomes):** os caracteres do cp1252 lidos como latin-1 voltam à letra certa (Salihamidžić, Živković,
   Biliškov, Ćirić, Džoni Novak, O'Neill, N'Doye) e os apóstrofos tipográficos viram o simples; a grafia única por
   jogador no clube ignora também ponto, espaço e apóstrofo (G.Müller = G. Müller, K-H.Förster = K.H-Förster, N'Diaye =
   NDiaye); "(Meyong" = Meyong (`nomes_jogadores.py`). Gerados de novo: ger-1, por-1, fra-1 (e sui-1, den-1).
10. **RC5-045 (por-1):** 66 nomes de documento da ESPN viram o nome de jogo que o mesmo clube já tem no pacote (Liédson,
    José Pedro, Hugo Viana, Yannick Djaló, Wender, Lito, Silas...), mais Dady, Weldon, Mossoró e Marcelão; os outros
    ~110 nomes de 4+ palavras sem par no clube ficam como a ESPN dá (sem referência para conferir).
11. **SUI1-004 (sui-1):** as 4 rodadas com a data da anterior (1952/53 R13 e R23, 1953/54 R18, 1958/59 R11) ficam com a
    data do jogo do Basel pelo Basler Fussballarchiv (en.wikipedia "FC Basel season"): 21/12/1952, 16/05/1953,
    21/02/1954 e 07/12/1958; os outros jogos da rodada com a mesma data, como provável (observação no jogo). 1954/55 R25
    (22/05/1955) fica: o Basel não joga nela.
12. **RC5-036 (den-1):** os 20 jogos dos 11 casos de clube com dois jogos no mesmo dia pelo haslund ficam sem data (a
    Wikipédia dinamarquesa não traz a data de cada jogo; sem 2ª fonte), com a data do haslund na observação.
13. **CZE1-002:** resolvido com o RC5-041 da parte 1 (as datas impossíveis voltaram).
14. Efeito do conserto do leitor da RSSSF (RC5-041) noutros pacotes que o usam: o nor-1 ganha 4 autores de gol (2000) e o
    den-1 1, das linhas com um autor só ("[Flem 89]"), que antes eram tomadas por data.

Ficam abertos (fonte ou volume):
- **DEN1-003:** os 3 artilheiros em dúvida (1956/57, 1989, 2013/14) pedem a 3ª fonte (DBU ou haslund "topscorere").
- **BEL1-005:** os 5 números pela RSSSF (1946/47, 1962/63, 2015/16, 2021/22, 2022/23) pedem um critério só (com ou sem
  play-off) e a fonte que o dê.
- **POL1-004:** os autores dos gols do 90minut (o pacote não tem gols.csv): falta ler e casar as fichas.
- **FR-009** (99 datas de 1-2 dias, fontes divididas), **FR-017** (jornal da época), **PT-010** (1938/39 e 1939/40),
  **PT-020** (árbitro, ~11 mil fichas), **DE-010** (10 jogos sem autor; o transfermarkt respondeu 405) e **CL4-036**
  (escudos do gdr-1, pelo `baixar_escudos.py`, que é do agente 1).
- ger-1: duas linhas antigas de autor com texto da RSSSF no lugar do nome ("Weinkauff 57 Stuttgart 0-1 Schalke
  (Fischer", "Kraus 44( Hamburger 0-1 Bayern (G.Müller"): a conferir no leitor.

Pedido ao banco: recarregar ita-1, ned-1, fra-1, pol-1, nor-1, gdr-1, den-1, sui-1, ger-1 e por-1.

## Recado de fim de coleta — swe-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `swe-1`, Campeonato Sueco, de 1896 a 2026: os 126 títulos que a federação (SvFF) reconhece, como a
   lista da RSSSF (escopo A, aprovado pelo Guilherme em 16/12/2026). A copa Svenska Mästerskapet de 1896 a 1925 (30
   edições de mata-mata, como as finais alemãs no ger-1), as seis primeiras Allsvenskan (1924/25 a 1929/30) como edições
   não oficiais (`oficial` = não, com o vencedor e o vice) e a Allsvenskan de 1930/31 a 2026 (96 títulos). Ficam de fora
   a Svenska Serien (1910 a 1924), a Kvalsvenskan de 1991 e 1992 (com a 2ª divisão) e 2027.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Sueco (swe-1), 1896 a 2026").
3. **Números:** 132 edições, 17.507 jogos (15.546 com data), 54.688 gols, 11.967 com autor, 14.876 cartões, 170 clubes;
   88 das 102 Allsvenskan fecham com as duas tabelas publicadas (Wikipédia e RSSSF); as outras têm diferença de um gol
   ou um resultado entre a matriz e as tabelas (anotadas no relatório). Títulos iguais aos da RSSSF, clube a clube
   (Malmö FF 24, IFK Göteborg 18, IFK Norrköping 13, AIK, Djurgårdens IF e Örgryte IS 12...). Teste de carga "-> OK";
   varreduras da revisão: só os 3 casos do item 6.
4. **Pedidos ao banco e ao painel:**
   - carregar `swe-1` (pacote em `data/coleta/swe-1/pacote/`); país novo: SWE;
   - edições de três tipos no mesmo pacote: a copa (1896 a 1925, rótulo do ano, fases de mata-mata), a Allsvenskan de
     outono-primavera ("1924/25" a "1957/58") e a de ano civil ("1959" a "2026");
   - as seis edições não oficiais (1924/25 a 1929/30) não contam título; a observação começa com "edição não oficial";
   - 1982 a 1990: o campeão é o vencedor do play-off (fases "Play-off · ..."), em 1º, e o vice em 2º; os outros pela
     ordem da liga; os jogos do play-off não entram nos números da classificação;
   - escudos: os do ogol (calendários em `data/cache/ogol-swe-1/`, desde 1939/40).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** a matriz da Wikipédia (en) até 1938/39 (o ogol não tem os jogos antes de 1939/40, rótulo "1940");
     o ogol desde 1939/40, conferido com a matriz; ESPN (gols e cartões) desde 2008; football-data (conferência) desde
     2012; a copa pela Wikipédia sueca (modelos {{Resultat}}: data, estádio, público, árbitro e, em 19 jogos, os autores);
   - (b) **W.O. da copa:** o vencedor é quem joga a fase seguinte (a marca "w.o." da página às vezes fica no clube que
     desistiu, como em 1912 Jonsereds x Karlstad); na final, o campeão da RSSSF; os dois desistiram = `n/p` (1905 e 1923);
     clube que passou sem adversário (1923 IK Sleipner) fica sem jogo;
   - (c) **identidade:** pelos links das duas Wikipédias (os mesmos artigos: "AIK Fotboll" = AIK, "Eskilstuna City FK" = IK
     City, o "Kalmar IS" da copa = Kalmar FF); o segundo time do Örgryte das finais de 1897 e 1901 é "Örgryte IS 2"; as
     grafias do mesmo clube na copa juntas (IF Swithiod / Svithiod, Köping IS / Köpings IS, Johanneshof IF / IK);
   - (d) **1991 e 1992:** a Mästerskapsserien (os 6 primeiros, com a metade dos pontos da 1ª fase) dá o título; os outros
     4 pela 1ª fase (a Kvalsvenskan fica de fora);
   - (e) **1933/34:** o Malmö FF, excluído depois de 13 rodadas por pagar os jogadores (resultados apagados), fica em 12º,
     sem números e sem ajuste, rebaixado;
   - (f) **2004:** o Örebro SK (8º) rebaixado pela federação (licença negada); **2006:** Hammarby -3 (tumulto);
   - (g) **datas:** 2000, os dois jogos da 21ª rodada que o ogol punha no dia do Örgryte x Elfsborg adiado ficam com a
     data da RSSSF; 1905, o IFK Sala x IF Norden de 18/06 anulado e jogado de novo em 09/07 (`n/p` com o placar de campo).
6. **O que não deu para fazer:**
   - datas da Allsvenskan antes de 1939/40 (só a matriz) e autores dos gols antes de 2008 (fora 19 jogos da copa);
   - a varredura marca 3 casos que as fontes dão assim: 1901 AIK com a semifinal e a final (W.O.) em 08/09; 1905 IFK Sala
     com dois jogos em 09/07 (a Wikipédia sueca, sem outra fonte); 1933/34 o Malmö FF na classificação sem jogos;
   - 4 jogos com o placar da ESPN diferente (os gols deles ficam sem autor).
7. **Onde a revisão deve olhar primeiro:** a copa (o vencedor dos W.O. pela fase seguinte, item 5 b), o play-off de 1982
   a 1990 (a ordem da classificação), 1991 e 1992 (a metade dos pontos), as edições não oficiais e a identidade dos clubes
   da copa com nomes parecidos (Söderhamns IF, IK e SK; IK, IF e IS Göta; Enighet e GAK Enighet).
8. **Próxima tarefa:** a Romênia (rank 22; a Escócia, 21, já está pronta), com o escopo para o Guilherme antes.

## Recado de fim de coleta — rou-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `rou-1`, Campeonato Romeno, de 1909/10 a 2025/26: os 108 títulos da lista da RSSSF e da Wikipédia
   (escopo A e identidade 1, aprovados pelo Guilherme em 16/12/2026). Os torneios de Bucareste e Ploiești de 1909/10 a
   1920/21 (9 edições, só a tabela final), o campeonato nacional em mata-mata entre os campeões regionais de 1921/22 a
   1931/32 (11 edições, como as finais alemãs no ger-1) e a Divizia A / Liga I de 1932/33 a 2025/26 (88). Ficam de fora o
   torneio de guerra de 1942/43, as fases regionais de 1921/22 a 1931/32, os play-offs pela vaga europeia, as barragens
   com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Romeno (rou-1), 1909/10 a 2025/26").
3. **Números:** 108 edições, 21.657 jogos (20.370 com data), 59.299 gols, 30 com autor, 143 clubes; 79 das 88 edições da
   liga fecham com as duas tabelas publicadas (Wikipédia e RSSSF); nas outras 9, uma das duas fecha e a outra difere
   (anotado), menos 1933/34 e 1940/41 (item 5 f). Títulos iguais aos da Wikipédia, clube a clube (FCSB 28, Dinamo
   București 18, CFR Cluj 8, Venus București 7, UTA Arad e Chinezul Timișoara 6, Universitatea Craiova 5...). Teste de
   carga "-> OK"; varreduras da revisão: só os casos do item 6.
4. **Pedidos ao banco e ao painel:**
   - carregar `rou-1` (pacote em `data/coleta/rou-1/pacote/`); países: ROU e, para os clubes de Cernăuți e Chișinău do
     mata-mata (Romênia na época), UKR e MDA;
   - edições de quatro tipos no mesmo pacote: só a tabela (1909/10 a 1920/21, sem partidas: a varredura marca "na
     classificação sem jogar"), o mata-mata (1921/22 a 1931/32), a liga de outono-primavera e a de ano civil (1950 a 1956);
   - 1932/33, 1933/34 e 1937/38: fase "Primeira fase" com os grupos "Grupo 1" e "Grupo 2" e a fase "Final" (ida e
     volta); o campeão e o vice pela final; os jogos da final fora dos números da classificação;
   - desde 2015/16: play-off ("Grupo do título") e play-out ("Grupo de rebaixamento") com a metade dos pontos da fase
     regular em `ajuste_pontos`;
   - nomes da época (D-03) nas entradas `epoca:` do `nomes_fonte` (CCA e Steaua no FCSB, Juventus București no Petrolul,
     Dinamo Orașul Stalin e Dinamo Cluj no Dinamo Brașov, Viitorul Constanța no FCV Farul...);
   - escudos: os do ogol (calendários em `data/cache/ogol-rou-1/`, desde 1946/47).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** a matriz da Wikipédia (en) de 1932/33 a 1940/41 e em 1954; o ogol desde 1946/47, conferido com a matriz;
     football-data desde 2012/13; o mata-mata pela RSSSF (roemhist.html), com data, mando, estádio, árbitro e gols das
     fichas da Wikipédia quando ela tem o jogo; sem ESPN (a liga não está lá);
   - (b) **1920/21:** campeão o Unirea Tricolor București, como a Wikipédia e a lista de campeões dela (a pesquisa do
     Romeo Ionescu: vitória na final sobre o Venus, 3-2); a lista da RSSSF dá o Venus, com dúvida. **Confirmado pelo
     Guilherme em 16/12/2026;**
   - (c) **identidade (além do aprovado):** o Dinamo Orașul Stalin e o Dinamo Cluj de 1957/58 são um clube só ("Dinamo
     Brasov becomes Dinamo Cluj", RSSSF; a Wikipédia liga os dois ao mesmo artigo); os Politehnica Timișoara de 2002 a 2011
     (AEK, FCU) juntos com o FC Politehnica (a Wikipédia liga as mesmas temporadas ora a um artigo, ora ao outro); FC
     Vaslui com o "CS Sporting Vaslui" (link de 2007/08 e 2008/09) e FC Gloria Buzău com o SCM Gloria Buzău (os dois
     artigos para o mesmo time, até na mesma temporada); o Ferar Cluj (1946/47) separado do CFR Cluj, como os links,
     embora a RSSSF diga que um virou o outro;
   - (d) **ogol:** de 1954 a 1956, as edições dele têm o ano seguinte ("1955" = 1954) e o Dinamo Orașul Stalin vem com o
     código do FC Brașov; em 1997/98, o Universitatea Cluj vem como CFR Cluj; um jogo de 13/07/2013 (Rapid x Concordia,
     fase "POff") fica de fora; cinco datas fora da temporada viram o mesmo dia e mês no ano dela;
   - (e) **matriz:** 1989/90, as linhas do Petrolul e do Politehnica Timișoara trocadas (fica o ogol, que fecha com as
     tabelas); 2000/01, um jogo repetido; W.O. (3-0 que as tabelas contam sem gols) e derrota para os dois (1936/37,
     1940/41) pelas notas da matriz e da RSSSF;
   - (f) **1933/34 e 1940/41:** a matriz não fecha com as tabelas (que concordam entre si) em 2 clubes cada: ficam os
     números publicados na classificação;
   - (g) **não caiu** (14 casos, com o motivo e a fonte): a Segunda Arbitragem de Viena e os times operários proibidos
     (1939/40), dissolvidos (Carmen 1947, Viitorul 1963, Victoria e Olt depois da Revolução de 1989), fusões e mudanças
     (Ferar, Ciocanul, Astra 2003), desistências de 2021/22 e a troca de cadastro do Universitatea Craiova em 1991/92
     (identidade 1).
6. **O que não deu para fazer:**
   - jogos de 1909/10 a 1920/21 (só a tabela), datas de 1932/33 a 1940/41 e de 1954, autores dos gols e cartões;
   - a varredura marca: datas do ogol com dois jogos do mesmo clube no mesmo dia (1961/62, 1981/82, 1989/90 e as rodadas
     29 e 30 de 1994/95), sem 3ª fonte (o worldfootball pediu pagamento e o romaniansoccer não tem as rodadas); "fase
     fora de ordem" em 2020/21 e 2022/23 (o play-out começou um dia antes do play-off); "Grupo Grupo" nos anos de dois
     grupos (como no hun-1).
7. **Onde a revisão deve olhar primeiro:** 1920/21 (item 5 b), a identidade (item 5 c: Dinamo Brașov, Politehnica
   Timișoara, Craiova e Farul), o mata-mata (o vencedor dos W.O. pela fase seguinte; mando sem ficha pela ordem da RSSSF)
   e os anos de dois grupos com final.
8. **Próxima tarefa:** a Ucrânia (rank 23), com o escopo para o Guilherme antes.

## Recado de fim de coleta — ukr-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `ukr-1`, Campeonato Ucraniano, de 1992 a 2025/26: a Vyshcha Liha (1992 a 2007/08) e a Premier
   League (desde 2008/09), as 35 temporadas da Ucrânia independente (escopo A e identidade 1, aprovados pelo Guilherme
   em 16/12/2026). Ficam de fora os campeonatos da república soviética da Ucrânia (1921 a 1991, abaixo da liga
   soviética), as barragens com a 2ª divisão, o play-off pela vaga europeia de 2019/20 e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Ucraniano (ukr-1), 1992 a 2025/26").
3. **Números:** 35 edições, 7.944 jogos (7.930 com data), 19.503 gols, 0 com autor, 50 clubes; as 35 temporadas fecham
   com a tabela da Wikipédia (84 tabelas conferidas, 4 da RSSSF divergem: item 6). 34 campeões iguais aos da RSSSF e da
   Wikipédia (Dynamo Kyiv 17, Shakhtar Donetsk 16, Tavriya Simferopol 1); 2021/22 sem campeão. Teste de carga "-> OK";
   varreduras da revisão: só os casos do item 6.
4. **Pedidos ao banco e ao painel:**
   - carregar `ukr-1` (pacote em `data/coleta/ukr-1/pacote/`); país: UKR (os clubes da Crimeia, Tavriya e Sevastopol,
     também);
   - 2021/22: edição sem campeão e sem vice (interrompida na 18ª rodada pela invasão russa), como as outras edições sem
     campeão do banco;
   - 1992: fase "Primeira fase" com os grupos "Grupo A" e "Grupo B", e as fases "Final" e "Disputa do 3º lugar" (jogo
     único); os dois jogos fora dos números da classificação;
   - de 2016/17 a 2019/20: "Fase regular", "Grupo do título" e "Grupo de rebaixamento" (os grupos levam os pontos da fase
     regular; a punição da edição é a total, como a de 24 pontos do Dnipro em 2016/17);
   - 2013/14: os 14 jogos do Arsenal Kyiv anulados ficam no pacote sem placar ("n/p"), e ele no fim da classificação,
     sem números;
   - nomes da época (D-03) nas entradas `epoca:` do `nomes_fonte` (CSKA Kyiv no Arsenal, Illichivets e Metalurh no
     Mariupol, Zakarpattia no Hoverla, Prykarpattia no Spartak Ivano-Frankivsk, Dnipro Dnipropetrovsk...);
   - escudos: os do ogol (calendários em `data/cache/ogol-ukr-1/`).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol (data, hora e rodada), conferido com a matriz da Wikipédia (en); fica o placar que fecha com as
     tabelas; 1992 pela matriz, com as datas do ogol e a final e o 3º lugar da RSSSF; sem ESPN e sem football-data (não
     têm a liga);
   - (b) **pontos:** 2-1-0 até 1993/94 e 3-1-0 desde 1994/95 (a Wikipédia e a RSSSF dão 3 pontos já em 1994/95);
   - (c) **identidade (regra aprovada, um clube por artigo da Wikipédia, seguindo os redirecionamentos de 16/12/2026):**
     os dois **Kryvbas** (1959-2013 e 2020) ficam **juntos**, porque os links "(1959–2013)" e "(2020)" das temporadas hoje
     caem no mesmo artigo (na proposta eu tinha dito que ficariam separados, pelos links antigos da lista de campeões);
     o **Metalist 1925** (que hoje se chama FC Kharkiv) separado do **Metalist Kharkiv** (o de 1925 e o refundado em 2019
     são um artigo só) e do **FC Kharkiv** de 2005/06 a 2008/09 (outro clube, dissolvido em 2010); Dnipro e Dnipro-1
     separados; o Karpaty Lviv é um só;
   - (d) **jogos decididos fora de campo:** "ANU", "DA" e "WO" no ogol (sem placar) ficam com o placar da matriz e a marca
     "awd"; menos os "ANU" que a matriz e as tabelas não têm (não jogados: Chornomorets x Metalist em 2014/15, Inhulets
     x Rukh em 2021/22) e as rodadas 19 a 30 de 2021/22; W.O. que as tabelas contam sem os gols (o 3-0 com os gols de
     campo 0-0): até 2004/05, os de 2015/16 (o Metalurh Zaporizhzhia desistiu) e os de 2019/20 (o Karpaty foi excluído);
   - (e) **2013/14:** o Arsenal Kyiv desistiu na 14ª rodada e os resultados dele foram anulados (fora das tabelas);
   - (f) **não caiu** (D-18; 8 casos, com o motivo e a fonte): fusões (Metalurh Donetsk 2014/15, Veres Rivne 2017/18),
     desistências e exclusões (Metalurh Zaporizhzhia 2015/16, Karpaty 2019/20, Dnipro-1 2023/24, Rukh Lviv 2025/26) e a
     guerra (Desna e Mariupol, 2021/22); 1992/93: o rebaixamento foi cancelado depois da temporada;
   - (g) **desempate:** o número de vitórias antes do saldo em 1992, 1992/93, 1993/94, 2002/03 e 2008/09, como as regras
     das tabelas da Wikipédia.
6. **O que não deu para fazer:**
   - autores dos gols e cartões (sem a ESPN e o football-data); datas dos 14 jogos anulados do Arsenal Kyiv;
   - 1999/00 e 2001/02: a ordem oficial usa os gols fora de casa no confronto direto, critério que o cálculo não tem
     (anotado);
   - tabelas da RSSSF que não fecham, com a da Wikipédia fechando: 1993/94 (Zorya, um empate a mais), 2008/09 (FC
     Kharkiv sem a punição de 3 pontos) e 2016/17 (Dnipro x Volyn, interrompido e dado 0-3, fora da conta da RSSSF);
   - a varredura marca: "Grupo Grupo" em 1992 (como no hun-1) e "fase fora de ordem" em 2018/19 (o grupo de
     rebaixamento começou um dia antes do título).
7. **Onde a revisão deve olhar primeiro:** a identidade (item 5 c: os Kryvbas, os Metalist e os dois FC Kharkiv), os
   jogos decididos fora de campo (item 5 d) e 2021/22 sem campeão.
8. **Próxima tarefa:** o Azerbaijão (rank 24), com o escopo para o Guilherme antes.

## Recado de fim de coleta — aze-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `aze-1`, Campeonato Azerbaijano, de 1992 a 2025/26: a Top League (1992 a 2006/07) e a Premier League
   (desde 2007/08), as 33 temporadas com campeão (escopo A e identidade 1, aprovados pelo Guilherme em 16/12/2026). Ficam
   de fora 2001/02 (abandonado, com os resultados anulados), 2002/03 (não houve), os campeonatos da república soviética do
   Azerbaijão (1928 a 1991, abaixo da liga soviética), as barragens com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Azerbaijano (aze-1), 1992 a 2025/26").
3. **Números:** 33 edições, 5.937 jogos (3.742 com data), 15.254 gols, 0 com autor, 55 clubes; 69 tabelas conferidas e 30
   divergentes (20 temporadas fecham inteiras; as da era do ogol, desde 2003/04, fecham com pelo menos uma tabela; de 1992
   a 2000/01 a matriz da Wikipédia não fecha em vários clubes e ficam os números publicados). 33 campeões iguais aos da
   RSSSF e da Wikipédia (Qarabağ 12, Neftçi Bakı 9, Kəpəz 3, FK Bakı, Şamaxı/İnter Bakı e Şəmkir 2, Turan Tovuz, Xəzər
   Lənkəran e Sabah Bakı 1). Teste de carga "-> OK"; varreduras da revisão: só os casos do item 6.
4. **Pedidos ao banco e ao painel:**
   - carregar `aze-1` (pacote em `data/coleta/aze-1/pacote/`); país: AZE (a seleção sub-18 do Azerbaijão jogou a liga em
     1996/97 e 1997/98, como "Azerbaijan U-18");
   - o Sabah de Bakı entra como "Sabah Bakı" (já existe o Sabah da Malásia);
   - 1992: "Primeira fase" (grupos A e B), depois "Grupo do título" e "Grupo de rebaixamento" (os números da classificação
     somam as duas fases); 1993: grupos A e B, "Semifinal" e "Final" em jogo único (com pênaltis); 1998/99: também o
     "Grupo intermediário" (do 7º ao 10º);
   - 2014/15: o Araz-Naxçıvan no fim da classificação, sem números (desistiu, resultados anulados; o ogol não tem os jogos
     dele); 1992: o Nicat Maştağa também no fim, sem números (retirado, só as derrotas por W.O.);
   - nomes da época (D-03) nas entradas `epoca:` (İnter Bakı e Keşla no Şamaxı, Dinamo Bakı no FK Bakı, AZAL no Şüvəlan,
     FK Gəncə no Kəpəz, MKT-Araz no İmişli...);
   - escudos: os do ogol (calendários em `data/cache/ogol-aze-1/`, desde 2003/04).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol desde 2003/04 (as edições de antes vêm vazias), conferido com a matriz da Wikipédia; de 1992 a
     2000/01, a matriz, sem datas; sem ESPN e sem football-data (não têm a liga);
   - (b) **W.O. sem placar** na matriz ("–" com a nota "The match was rated with 2–0 points", 1993/94; os jogos do clube
     retirado em 1992): o vencedor sai das tabelas publicadas (quem ainda precisa de uma vitória contra quem ainda
     precisa de uma derrota), com o 3-0 sem os gols; 2 de 1993/94 (Viləş Masallı x İnşaatçı Bakı, ida e volta) não dá
     para decidir e ficam n/p;
   - (c) **identidade** (um clube por artigo da Wikipédia, com os redirecionamentos de 16/12/2026): Şamaxı = Xəzər
     Universiteti, İnter Bakı e Keşla; FK Bakı = Dinamo Bakı e a Academia de Polícia; Kəpəz com o FK Gəncə (2000 a 2011);
     Şüvəlan = Olimpik e AZAL; İmişli = MKT-Araz; Xəzər Sumqayıt (até 2003/04) separado do Sumqayıt (desde 2011); no ogol, o
     código "Araz FK" é o MKT-Araz até 2006/07 e o Araz-Naxçıvan desde 2014/15;
   - (d) **resultados fora de campo:** "ANU", "DA" e "SUSP" no ogol ficam com o placar da matriz; o resultado técnico de
     2025/26 (İmişli 0-3 Sumqayıt, o 1-0 de campo anulado, RSSSF); 2016/17 Zirə 3-0 Neftçi (2-2 em campo); 2004/05, o jogo
     extra pelo título (Neftçi 2-1 Xəzər Lənkəran);
   - (e) **datas do ogol corrigidas pela RSSSF:** Qəbələ x Zirə (2018/19, 13ª rodada) e Qarabağ x Kəpəz (2025/26, 7ª
     rodada);
   - (f) **não caiu** (D-18; 11 casos, com o motivo e a fonte): desistências (ABN Bərdə 1995, Xəzri 1998, Şahdağ 1999 e 2001,
     Şəfa 2005, Masallı 2008, Muğan 2011, Simurq 2015), dissoluções (ANS Pivani 2000, MKT-Araz 2007) e a licença negada do
     Rəvan (2016); sem rebaixamento em 1995/96 (a liga cresceu) e 2011/12 (nenhum clube da 2ª divisão admitido); 2000/01
     pela marca da Wikipédia (a seguinte é 2003/04);
   - (g) **grupos finais:** 1995/96 e 2009/10 levam só o confronto direto da fase regular (RSSSF: "carrying over
     head-to-head results"); os outros, todos os jogos da fase regular.
6. **O que não deu para fazer:**
   - datas de 1992 a 2000/01 (fora a fase final de 1993) e autores dos gols e cartões (a RSSSF tem os autores nas páginas
     recentes: fonte para depois);
   - rebaixados sem o motivo nas fontes: Fərid Bakı (1996/97) e Xəzər Sumqayıt (1999/00);
   - a varredura marca: "Grupo Grupo" em 1992 e 1993 (como no hun-1) e "na classificação sem jogar" o Xəzri Buzovna
     (1997/98, só a linha da tabela, que a matriz não tem) e o Araz-Naxçıvan (2014/15, item 4).
7. **Onde a revisão deve olhar primeiro:** os W.O. decididos pelas tabelas (item 5 b), as temporadas da matriz (1992 a
   2000/01), a identidade (item 5 c) e os "não caiu" (item 5 f).
8. **Próxima tarefa:** Israel (rank 25), com o escopo para o Guilherme antes.

## Recado de fim de coleta — isr-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `isr-1`, Campeonato Israelense, de 1949/50 a 2025/26: os 74 campeões do Estado de Israel, da Israeli
   League (1949/50), da Liga Alef (1951/52 a 1954/55), da Liga Leumit (1955/56 a 1998/99) e da Israeli Premier League (desde
   1999/00); sem campeonato em 1950/51 e 1952/53; 1966/68, uma edição de duas temporadas (escopo A e identidade 1,
   aprovados pelo Guilherme em 16/12/2026). Ficam de fora a Liga da Palestina (1931/32 a 1946/47, no Mandato Britânico,
   cujos 8 títulos a federação conta), as barragens com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Israelense (isr-1), 1949/50 a 2025/26").
3. **Números:** 74 edições, 16.314 jogos (8.354 com data), 40.668 gols, 301 com autor (2020/21, ESPN), 51 clubes; 170
   tabelas conferidas e 54 divergentes: 46 temporadas fecham inteiras, 16 com uma das tabelas e 12 com diferenças pequenas
   nas duas (quase todas da matriz, de 1961/62 a 1980/81, com os números publicados na classificação). 74 campeões iguais
   aos da RSSSF e da Wikipédia (Maccabi Tel Aviv 21, Maccabi Haifa 15, Hapoel Tel Aviv 8...). Teste de carga "-> OK";
   varreduras: só a "fase fora de ordem" de 1990/91 (o grupo de rebaixamento começou um dia antes).
4. **Pedidos ao banco e ao painel:**
   - carregar `isr-1` (pacote em `data/coleta/isr-1/pacote/`); país: ISR;
   - 1966/68: edição de duas temporadas (ano_inicio 1966, ano_fim 1968);
   - desde 2009/10: "Fase regular", "Grupo do título" e "Grupo de rebaixamento" (em 2009/10 e 2010/11, com a metade dos
     pontos da fase regular, como na tabela da Wikipédia);
   - nomes da época (D-03) nas entradas `epoca:` (Hakoah Maccabi Ramat Gan, Hapoel Ramat Gan, F.C. Ironi Ashdod...);
   - escudos: os do ogol (calendários em `data/cache/ogol-isr-1/`, desde 1985/86).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol desde 1985/86 (as edições de antes vêm vazias; os jogos "0000-00-00" ficam sem data), conferido
     com a matriz da Wikipédia; de 1949/50 a 1984/85, a matriz, sem datas; ESPN de 2016/17 a 2024/25 (estádio, público; os
     lances só em 2020/21);
   - (b) **trava nova:** as trocas de placar e mando pela matriz só ficam quando melhoram a conferência da temporada
     inteira com a tabela da Wikipédia (em 2000/01 a matriz troca o Maccabi Netanya e o Maccabi Petah Tikva, e o ogol
     fecha sozinho);
   - (c) **2024/25:** o ogol repete na 4ª rodada o jogo da 17ª; a 4ª (Beitar Jerusalem 3-2 Maccabi Haifa, 22/10/2024)
     pela RSSSF e pela matriz;
   - (d) **identidade** (um clube por artigo da Wikipédia, com os redirecionamentos de 16/12/2026): Hakoah Amidar Ramat
     Gan com o Hakoah Maccabi; Hapoel Ramat Gan Givatayim com o Hapoel Ramat Gan; o Hapoel Katamon do ogol é o Hapoel
     Jerusalem; o F.C. Ashdod (desde 1999) separado do Maccabi Ironi Ashdod, que se fundiu nele ("não caiu" em 1998/99);
   - (e) **pontos:** 2-1-0 até 1981/82 e 3-1-0 desde 1982/83; artilheiros pela RSSSF (isratops.html).
6. **O que não deu para fazer:**
   - datas de 1949/50 a 1984/85 e autores dos gols e cartões fora de 2020/21;
   - 1949/50: o jogo anulado Hapoel Petah Tikva 2-3 Beitar Tel Aviv está na matriz (nota da Wikipédia); 2011/12 e 2013/14:
     um ou dois jogos que nem o ogol nem a matriz dão como as tabelas (sem 3ª fonte).
7. **Onde a revisão deve olhar primeiro:** as temporadas da matriz (1949/50 a 1984/85), a trava das trocas (item 5 b) e
   2024/25 (item 5 c).
8. **Próxima tarefa:** a Eslovênia (rank 26), com o escopo para o Guilherme antes.

## Recado de fim de coleta — svn-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `svn-1`, Campeonato Esloveno, a PrvaLiga de 1991/92 a 2025/26, as 35 temporadas da Eslovênia
   independente (escopo A e identidade 1, aprovados pelo Guilherme em 22/12/2026). Ficam de fora a liga da república da
   Eslovênia na Iugoslávia (1920 a 1991, regional), as barragens com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Esloveno (svn-1), 1991/92 a 2025/26").
3. **Números:** 35 edições, 6.860 jogos, 47 clubes; 71 tabelas conferidas e 5 divergentes (31 temporadas fecham inteiras e as
   outras 4 com uma das tabelas). 35 campeões iguais aos da RSSSF e da Wikipédia (Maribor 16, Olimpija antigo 4, Olimpija
   novo 4, ND Gorica 4, Celje 3, Domžale 2, Koper 1, NŠ Mura 1). Teste de carga "-> OK"; varreduras da revisão sem nada.
4. **Pedidos ao banco e ao painel:**
   - carregar `svn-1` (pacote em `data/coleta/svn-1/pacote/`); país: SVN;
   - o Gorica entra como "ND Gorica" (já existe o HNK Gorica croata);
   - clubes refundados separados: "Olimpija Ljubljana (1945)" e "Olimpija Ljubljana"; "NK Mura", "ND Mura 05" e "NŠ Mura";
     "NK Primorje" e "ND Primorje"; "Nafta Lendava" e "Nafta 1903";
   - 2002/03: jogos do Korotan Prevalje depois da 11ª rodada sem placar (n/p);
   - nomes da época: o Maribor como Branik (1996/97 a 2002/03);
   - escudos: os do ogol (calendários em `data/cache/ogol-svn-1/`).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol (todos os jogos desde 1991/92), conferido com a matriz da Wikipédia; as trocas pela matriz só
     ficam quando melhoram a temporada inteira (trava do isr-1); não entra jogo da matriz quando o ogol já tem todos;
   - (b) **leitura da matriz:** 2025/26 com dois jogos por par no mesmo quadro ("match1_", "match2_"); a nota de rodapé
     com citação aninhada (o 0-3 de Maribor x Olimpija, suspenso); placar impossível ("1962–2004", nome de artigo) fora;
   - (c) **ogol corrigido:** 2004/05, o NK Ljubljana vem como "IB 1975 Ljubljana" e o Mura 2-0 Domžale com a data e o
     placar de outro jogo (pela RSSSF: 19/03/2005); 2007/08, um jogo repetido com o mando invertido (fora);
   - (d) **identidade** (um clube por artigo da Wikipédia): os refundados separados (item 4); o Maribor com o Branik;
   - (e) **não caiu** (D-18; 5 casos): Korotan Prevalje (excluído, 2002/03), Olimpija antigo, Mura e Ljubljana (dissolvidos
     no meio de 2004/05) e Domžale (desistiu e foi dissolvido, 2025/26);
   - (f) **artilheiros:** pela RSSSF (slovtops.html).
6. **O que não deu para fazer:**
   - autores dos gols e cartões (a RSSSF tem os autores nas páginas das temporadas: fonte para depois);
   - datas de 1995/96 e de metade de 1996/97 (o ogol não as tem) e dos grupos finais de 2004/05;
   - 1993/94: o Svoboda Ljubljana sai da liga sem o motivo nas fontes (fica como rebaixado).
7. **Onde a revisão deve olhar primeiro:** 2004/05 (os dissolvidos e os grupos finais pela matriz), 2002/03 (Korotan) e a
   identidade dos refundados.
8. **Próxima tarefa:** a Eslováquia (rank 27), com o escopo para o Guilherme antes.

## Recado de fim de coleta — svk-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `svk-1`, Campeonato Eslovaco, de 1993/94 a 2025/26: a liga da Eslováquia independente, as 33 temporadas
   (escopo A e identidade 1, aprovados pelo Guilherme em 22/12/2026). Ficam de fora a liga do Estado eslovaco da Segunda
   Guerra (1939/40 a 1943/44), os anos na liga tchecoslovaca (1945 a 1993, no tch-1), as barragens com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Eslovaco (svk-1), 1993/94 a 2025/26").
3. **Números:** 33 edições, 6.464 jogos (4.568 com data), 17.000 gols, 33 clubes; 102 tabelas conferidas e 13 divergentes (26
   temporadas fecham inteiras; as outras fecham com uma das tabelas, menos 1997/98 e 1999/00, da matriz, com um gol de
   diferença em 2 clubes e os números publicados na classificação). 33 campeões iguais aos da RSSSF e da Wikipédia
   (Slovan Bratislava 16, Žilina 7, Inter Bratislava, VSS Košice, Petržalka e AS Trenčín 2, Ružomberok e Spartak Trnava 1).
   Teste de carga "-> OK"; varreduras da revisão sem nada.
4. **Pedidos ao banco e ao painel:**
   - carregar `svk-1` (pacote em `data/coleta/svk-1/pacote/`); país: SVK;
   - 11 clubes têm o mesmo nome no tch-1 (Slovan Bratislava, Spartak Trnava, Inter Bratislava, VSS Košice, DAC Dunajská
     Streda, Žilina, Nitra, Tatran Prešov, Dukla Banská Bystrica, Lokomotíva Košice, Petržalka): são os mesmos clubes, e o
     histórico deles passa a juntar as duas ligas;
   - 2006/07: "Fase regular" e "Grupo do título" (o grupo de acesso e rebaixamento com a 2ª divisão fica fora);
   - escudos: os do ogol (calendários em `data/cache/ogol-svk-1/`, desde 2002/03).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol desde 2002/03 (as edições de antes vêm vazias), conferido com a matriz da Wikipédia; de 1993/94 a
     2001/02, a matriz, sem datas; trava das trocas pela matriz (isr-1);
   - (b) **pontos:** 2-1-0 em 1993/94 (como a Wikipédia e a RSSSF) e 3-1-0 depois;
   - (c) **2006/07:** o grupo do título leva só o confronto direto da 1ª fase (a tabela da Wikipédia dá 14 + 14 jogos);
   - (d) **ogol corrigido:** mando invertido em Dubnica x Ružomberok (2006/07, 19ª rodada) e Michalovce x Nitra (2017/18, 13ª
     rodada), pela matriz; duas datas de 2016/17 (15ª rodada) pela RSSSF;
   - (e) **identidade** (um clube por artigo da Wikipédia): VSS Košice (o antigo 1. FC Košice) e FC Košice (de 2018)
     separados; Petržalka = Artmedia; Trenčín = Ozeta Dukla;
   - (f) **não caiu** (D-18): o Senec em 2007/08 (fundiu-se com o DAC, que ficou com a vaga);
   - (g) **artilheiros:** pela RSSSF (slowtops.html).
6. **O que não deu para fazer:** datas de 1993/94 a 2001/02; autores dos gols e cartões.
7. **Onde a revisão deve olhar primeiro:** as temporadas da matriz (1993/94 a 2001/02), 2006/07 (os grupos) e os 11 clubes
   comuns com o tch-1.
8. **Próxima tarefa:** a Bulgária (rank 28), com o escopo para o Guilherme antes.

## Recado de fim de coleta — bul-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `bul-1`, Campeonato Búlgaro, de 1924/25 a 2025/26: os 100 títulos da RSSSF (escopo A e identidade 1,
   aprovados pelo Guilherme em 22/12/2026). O mata-mata entre os campeões regionais (Campeonato Estatal e Campeonato da
   República: 1924/25 a 1936/37 e 1940/41 a 1947/48; 19 edições), a Divisão Nacional (1937/38 a 1939/40) e a A Group (desde
   1948/49; A PFG, depois Primeira Liga), com os campeonatos de ano civil de 1950 a 1958. Ficam de fora 1923/24 e 1943/44
   (não terminaram), 1926/27 (não houve), 1949/50 (abandonado), as barragens com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Búlgaro (bul-1), 1924/25 a 2025/26").
3. **Números:** 100 edições, 17.773 jogos (6.215 com data), 47.723 gols, 137 clubes; 176 tabelas conferidas e 34 divergentes
   (59 das 81 temporadas de liga fecham inteiras; nas outras, a matriz ou o ogol não fecham em alguns clubes, quase sempre
   por um gol, com a Wikipédia e a RSSSF de acordo entre si, e a classificação fica com os números publicados). Os 100
   campeões batem com a lista da RSSSF (CSKA Sofia 31, Levski Sofia 27, Ludogorets 14, Slavia Sofia 7, Lokomotiv Sofia e
   Litex 4, Vladislav 3, Botev Plovdiv 2, mais 8 com 1). Teste de carga "-> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar `bul-1` (pacote em `data/coleta/bul-1/pacote/`); países: BUL, e MKD e GRE para os clubes das terras sob
     administração búlgara na guerra (Makedonia Skopje, Vardar, ZhSK Skopje, Makedonia Bitola, Gotse Delchev Prilep,
     Belomorets Kavala, no mata-mata de 1940/41 a 1942/43);
   - o mata-mata: fases "Primeira fase", "Oitavas", "Quartas", "Semifinal", "Final"; a classificação põe o campeão em 1º,
     o vice em 2º e depois a fase alcançada (como no rou-1);
   - desde 2016/17, a fase "Desempate" traz o play-off europeu e o de rebaixamento do ogol; a varredura acusa "pódio x
     final" em 2025/26 por isso (o último jogo é o play-off europeu, Ludogorets x Lokomotiv Plovdiv);
   - 1953, 1993/94 e 2005/06: a seleção (VSO), o Yantra e o Pirin com os resultados anulados ficam no fim da classificação,
     sem números (a varredura acusa "na classificação sem jogar");
   - escudos: os do ogol (calendários em `data/cache/ogol-bul-1/`, desde 1999/00).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o mata-mata pela RSSSF (bulghist.html), com os clubes pelos links da Wikipédia da temporada, as datas das
     páginas bulgYY.html (até 1936/37) e as fichas das finais da Wikipédia; a liga pelo ogol desde 1999/00 e pela matriz da
     Wikipédia antes (trava do isr-1);
   - (b) **pontos:** 2-1-0 até 1992/93 e 3-1-0 desde 1993/94 (RSSSF); de 1984/85 a 1986/87, o 0-0 sem ponto (RSSSF: "no
     points are awarded for scoreless draws"), contado como empate sem ponto (a Wikipédia tira esses jogos da tabela);
   - (c) **1984/85:** o título fica com o Levski (devolvido em 1990), como na RSSSF e na Wikipédia;
   - (d) **ida e volta no mata-mata:** o primeiro da linha da RSSSF manda na ida e os placares são do ponto de vista dele (a
     Wikipédia confirma); a final de 1931/32 é um jogo só (1-1 e 1-2 na prorrogação, pela bulg32.html e pela Wikipédia);
   - (e) **anulados:** a seleção (VSO) em 1953, o Yantra em 1993/94 (suborno) e o Pirin em 2005/06 (dívidas); 1998/99:
     Velbazhd x CSKA, abandonado, derrota para os dois (como a RSSSF);
   - (f) **rebaixados pela marca da Wikipédia:** 1939/40 (a Divisão Nacional acabou), 1948/49 (1949/50 abandonado e a
     reforma das DSO) e 1951 (o Torpedo e o Spartak Pleven no mesmo artigo); **não caíram** (D-18): Slavia 1950 e VVS 1955
     (reorganizações), Spartak Plovdiv 1966/67 e Spartak Sofia 1967/68 (fusões), Yantra 1993/94 e Pirin 2005/06
     (exclusões), Hebar e Velbazhd 2000/01 (fusões, com as vagas para o Belasitsa e o Lokomotiv Plovdiv);
   - (g) **identidade** (um clube por artigo da Wikipédia): CSKA Sofia ≠ CSKA 1948; Levski com o Vitosha; Botev Plovdiv com
     o Trakia; Cherno More (de 1945) separado do Vladislav e do Ticha; nos links vermelhos, o nome que outra temporada liga a
     um artigo; deriva de link explicada em `clubes_bul.py` (Vladislav e Ticha ligados ao Cherno More antes de 1945,
     Chernomorets em 1971/72 e 2000/01, Vidima-Rakovski, Pirin de 2007/08 a 2010/11); o Levski Burgas = Chernomorets Burgas
     (a Wikipédia de 1943 e o LB 45 de 1945 ligam ao Chernomorets);
   - (h) **ogol corrigido:** a data do 0-0 Litex x Botev Plovdiv de 2013/14 (3ª rodada, 04/08/2013) pela RSSSF;
   - (i) **artilheiros:** pela RSSSF (bulgtops.html, desde 1948/49).
6. **O que não deu para fazer:** datas de 1937/38 a 1998/99 e do mata-mata de 1940/41 a 1947/48 (fora as finais); o mando
   no mata-mata em jogo único; autores dos gols e cartões (só os das fichas das finais).
7. **Onde a revisão deve olhar primeiro:** as 22 temporadas de liga com divergência (a maioria da matriz, de 1951 a
   1963/64, e 1983/84, 1989/90, 1997/98 e 1998/99), a identidade dos refundados de Burgas e Blagoevgrad e os links
   vermelhos do mata-mata.
8. **Próxima tarefa:** a Sérvia (rank 29; depois a Iugoslávia), com o escopo para o Guilherme antes.

## Recado de fim de coleta — srb-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `srb-1`, Campeonato Sérvio, de 1992/93 a 2025/26: a liga do país depois da dissolução da Iugoslávia
   (escopo A e identidade 1, aprovados pelo Guilherme em 22/12/2026). A Primeira Liga da RF Iugoslávia (1992/93 a
   2001/02), a da Sérvia e Montenegro (2002/03 a 2004/05), a SuperLiga da Sérvia e Montenegro (2005/06) e a SuperLiga da
   Sérvia (desde 2006/07). Ficam de fora a liga iugoslava de 1923 a 1991/92 (a próxima, `yug-1`), as barragens com a 2ª
   divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: Campeonato Sérvio (srb-1), 1992/93 a 2025/26").
3. **Números:** 34 edições, 9.800 jogos (7.783 com data, 7.826 com rodada), 24.879 gols, 65 clubes; 127 tabelas
   conferidas e 11 divergentes (25 das 34 temporadas fecham inteiras; nas outras, quase sempre um erro de digitação de uma
   das tabelas, com a outra fechando com os jogos). Os 34 campeões batem com a lista da RSSSF (Red Star Belgrade 17,
   Partizan 16, Obilić 1). Teste de carga "-> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar `srb-1` (pacote em `data/coleta/srb-1/pacote/`); países: SRB, e MNE para os clubes montenegrinos (até
     2005/06), BIH para o Borac Banja Luka (1992/93) e KVX para o Priština (o clube de hoje joga a liga do Kosovo);
   - de 1993/94 a 1997/98, a 1ª divisão em duas ligas (grupos "Liga IA" e "Liga IB"); até 1995/96, as fases "Primeira
     fase" (outono) e "Segunda fase" (primavera); a classificação traz a IA e depois a IB, com os pontos oficiais da
     primavera (com o bônus) e a diferença em `ajuste_pontos`;
   - grupos finais ("Grupo do título" e "Grupo de rebaixamento") em 2006/07 e desde 2015/16 (menos 2019/20 e 2020/21); de
     2015/16 a 2018/19, com a metade dos pontos da fase regular (em `ajuste_pontos`);
   - a varredura acusa "fase fora de ordem" em 2017/18: o grupo de rebaixamento começou um dia antes do grupo do título;
   - escudos: os do ogol (calendários em `data/cache/ogol-srb-1/`, em 1999/00 e desde 2003/04).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol em 1999/00 e desde 2003/04 (as outras edições vêm vazias), conferido com a matriz da Wikipédia
     (trava do isr-1) e com as rodadas da RSSSF como voto; nos outros anos, a matriz da Wikipédia;
   - (b) **RSSSF rodada a rodada (novo, `casar_rsssf`):** de 1995/96 a 2002/03 dá a rodada e a data aos jogos da matriz
     (1998/99 a 2002/03: todos os jogos) e é a 3ª fonte quando a matriz não fecha com as tabelas: o placar dela só fica
     quando fecha melhor (9 jogos trocados; 1996/97: um Rad 1-2 Mladost repetido na matriz sai);
   - (c) **pontos:** 2-1-0 até 1994/95 e 3-1-0 desde 1995/96 (o winpoints das tabelas da Wikipédia);
   - (d) **IA e IB:** as duas são a 1ª divisão (a "Final table" da Wikipédia de 1993/94 traz as 20); em 1993/94, o bônus e
     a ordem da primavera vêm da "Final table" (as tabelas da primavera da Wikipédia vêm sem o bônus), como na RSSSF;
   - (e) **1998/99:** parado em 14/05/1999 pelos bombardeios da OTAN, depois de 24 rodadas; o Partizan foi declarado
     campeão e ninguém caiu (Wikipédia e RSSSF);
   - (f) **não caíram** (D-18): Priština 1998/99 (temporada sem rebaixamento; saiu com a guerra do Kosovo), Železnik
     2004/05 (fusão com o Voždovac), Zeta, Budućnost Podgorica e Jedinstvo Bijelo Polje 2005/06 (foram para a liga de
     Montenegro), Budućnost Banatski Dvor 2005/06 (fusão no Banat), Mladost Apatin 2006/07 (desistiu) e Hajduk Kula
     2012/13 (dissolvido);
   - (g) **ogol corrigido:** o clube trocado (o Železnik de 2004/05 e o Budućnost Banatski Dvor de 2005/06, nas páginas do
     Voždovac e do Banat; um Smederevo x Vojvodina de 2004/05 dado como x Voždovac); 3 datas da 30ª rodada (2015/16 e
     2018/19, com a data do reencontro no play-off); 2 placares do play-off de 2015/16 (cópias da fase regular); o 2-2
     "adiado" de 2024/25;
   - (h) **identidade** (um clube por artigo da Wikipédia): o Sartid com o Smederevo, o Spartak Zlatibor Voda com o Spartak
     Subotica; o Železnik e o Voždovac separados; chave "Red Star Belgrade" (o nome do artigo);
   - (i) **artilheiros:** pela RSSSF (joegtops.html, "Since 1992").
6. **O que não deu para fazer:** datas de 1992/93 a 1995/96 e da maior parte de 1996/97 e 1997/98 (o ogol não tem os
   jogos; a RSSSF só tem as rodadas da IA, quase sempre sem o dia); autores dos gols e cartões (a RSSSF traz os autores
   desde 1998/99: fonte possível para depois).
7. **Onde a revisão deve olhar primeiro:** a IB de 1993/94 e de 1997/98 (a matriz não fecha e a RSSSF não tem as rodadas
   dela), o formato IA/IB (o bônus da primavera), os clubes montenegrinos de 2005/06 e as correções do ogol de 2015/16.
8. **Próxima tarefa:** a Iugoslávia (`yug-1`, de 1923 a 1991/92), com o escopo para o Guilherme antes.

## Recado de fim de coleta — yug-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `yug-1`, Campeonato Iugoslavo, de 1923 a 1991/92 (escopo A e identidade 1, aprovados pelo Guilherme em 22/12/2026).
   - Entram os 62 títulos "tradicionais" da lista de campeões da RSSSF (1923 a 1990/91), mais:
     - o torneio das seleções de 1945 (campeã: a Sérvia);
     - o grupo final sérvio de 1945/46 (Crvena zvezda; título reconhecido pela federação sérvia em 2019);
     - o 1991/92.
   - São **65 edições**. A pesquisa de escopo dizia 64 porque contou o 1945 dentro dos 62, mas a RSSSF conta os 62 sem ele.
   - No entreguerras entram todas as fases nacionais: qualificação, grupos, fase final e mata-mata.
   - Ficam de fora: o 1934 (cancelado), o 1935/36 (abandonado), 1940/41 a 1944/45, as ligas regionais, as copas e as barragens.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (yug-1, rus-1, isl-1, irl-1, arm-1, lva-1, bih-1)"), junto com as outras seis ligas da coleta em paralelo.
3. **Números:**
   - 65 edições e 12.170 jogos (10.627 com data, 10.040 com rodada).
   - 34.563 gols, dos quais 20.855 com autor; 95 clubes.
   - 115 tabelas conferidas e 22 divergentes: 43 das 59 temporadas com tabela fecham inteiras, e as 6 de mata-mata não têm tabela.
   - Os 65 campeões batem com a lista da RSSSF: Crvena zvezda 20, Partizan 11, Hajduk 9, Građanski e OFK Beograd (BSK) 5, Dinamo 4...
   - Teste de carga "-> OK", com 85 clubes novos.
4. **Pedidos ao banco e ao painel:**
   - Carregar `yug-1` (pacote em `data/coleta/yug-1/pacote/`).
   - Países:
     - a competição é YUG;
     - os clubes ficam com o país de hoje: SRB, CRO, SVN, BIH, MKD, MNE, KVX, e ITA para o Ponziana;
     - as seleções de 1945 (Srbija, Hrvatska, ..., Jugoslovenska armija) ficam com YUG.
   - As chaves são as mesmas do srb-1, do cro-1 e do svn-1 (Red Star Belgrade, Partizan, OFK Beograd, Dinamo Zagreb, Hajduk Split, Olimpija Ljubljana (1945)...). Com isso, o histórico do clube junta as ligas.
   - Fases do entreguerras: "Qualificação", "Fase de grupos" (grupos "1", "2"... e "Srpska Liga"/"Hrvatsko-slovenačka Liga" em 1939/40), "Fase final" e o mata-mata ("Oitavas de final" a "Final").
   - O 1952 tem "Fase de grupos" (A e B) e "Segunda fase" (I, II e III).
   - De 1988/89 a 1991/92, os pênaltis estão nas colunas de pênaltis. O ponto do vencedor da disputa está em `ajuste_pontos`, e `pontos_empate` = 0.
   - A varredura acusa "pódio x final" no 1945: a disputa do 3º lugar e a final foram no mesmo dia (09/09/1945). É falso alarme.
5. **Decisões tomadas, com o motivo:**
   - (a) **Base:**
     - de 1923 a 1986/87, a RSSSF jogo a jogo, conferida com a matriz e a tabela da Wikipédia (trava do isr-1). Houve 105 placares diferentes, e a RSSSF ficou em todos, porque fecha melhor com as tabelas;
     - de 1987/88 a 1991/92, a matriz da Wikipédia, com as tabelas do joeghist.html.
   - (b) **Pontos:** 2-1-0. De 1988/89 a 1991/92 vale a regra dos "pênaltis do Šajber": o empate vale 0 e o vencedor da disputa ganha 1. Quando a matriz não traz o vencedor, ele sai da contagem da tabela. Foram 4 vencedores invertidos na matriz, corrigidos pela tabela.
   - (c) **Desempate:** média de gols até 1963/64 e saldo depois. Nas temporadas com fases, a ordem é a da D-02 e os números são os da D-74 A.
   - (d) **1985/86 e 1986/87:** o campeão oficial nos dois é o Partizan. Em 1985/86 fica a tabela original. Em 1986/87 os -6 ficam fora, e a 2ª tabela da Wikipédia (a de antes da anulação) também. A Crvena zvezda e o Vardar estão na observação.
   - (e) **1991/92:**
     - os 8 jogos do Željezničar no 2º turno ficam anulados (n/p);
     - os W.O. de Sarajevo, Sloboda e Velež ficam como awd;
     - não caíram os bósnios e os macedônios (saíram da liga).
   - (f) **Não caíram** (D-18):
     - Naša Krila em 1950 (dissolvido);
     - Dinamo, Hajduk, Osijek, Rijeka e Olimpija em 1990/91 (saíram para as ligas croata e eslovena);
     - o Vardar em 1963/64 (terremoto de Skopje) e o Velež em 1989/90 (a liga passou a 19 clubes) ficaram, apesar da marca de rebaixado.
   - (g) **Identidade** (um clube por artigo da Wikipédia, com os redirecionamentos de 22/12/2026):
     - são o mesmo clube: BSK, Metalac e OFK Beograd; Pobeda (1946/47) e Vardar; Građanski Niš e Radnički Niš;
     - Građanski Zagreb e HAŠK ficam separados do Dinamo;
     - o HAŠK fica como um clube só, embora os links variem entre "HAŠK" e "NK HAŠK";
     - o "Prishtina" (FC Prishtina) fica separado do "Priština" do srb-1.
   - (h) **Datas:** a RSSSF dá só o dia e o mês. O ano vem da temporada, ou da fase ("Final Stage (1935)"). Os jogos de julho no fim da temporada ficam no ano do fim.
6. **O que não deu para fazer:**
   - datas e rodadas de 1987/88 a 1991/92;
   - autores depois de 1979/80;
   - conferência do mata-mata com as chaves da Wikipédia;
   - uma 3ª fonte para a matriz de 1987/88.
7. **Onde a revisão deve olhar primeiro:**
   - 1987/88: Partizan, Sloboda e Vardar não fecham;
   - os pênaltis de 1988/89 a 1991/92;
   - o 1991/92 (anulados e W.O.);
   - as fases do entreguerras (1931, 1932, 1934/35 e 1939/40), que só têm a RSSSF;
   - a identidade do HAŠK, do Prishtina e do Jedinstvo Smederevo (1945/46).
8. **Próxima tarefa:** a que o Guilherme escolher entre as outras ligas do lote.

## Recado de fim de coleta — rus-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `rus-1`, Campeonato Russo, de 1992 a 2025/26: a liga da Rússia depois da URSS (escopo A e identidade 1, aprovados pelo Guilherme em 22/12/2026).
   - A Top Liga (1992 a 1997), a Top Divisão (1998 a 2001) e a Premier Liga (desde 2002).
   - Ano civil até 2010; 2011/12 durou 18 meses; outono-primavera desde 2012/13.
   - Ficam de fora a liga soviética (1936 a 1991, competição à parte), as barragens com a 2ª divisão, o torneio por 3 vagas de 1993 e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (yug-1, rus-1, isl-1, irl-1, arm-1, lva-1, bih-1)"), junto com as outras seis ligas da coleta em paralelo.
3. **Números:** 34 edições, 53 clubes.
   - Jogos: 8.516, todos com data. 8.514 têm rodada e 5.185 têm hora de Moscou.
   - Gols: 21.311, dos quais 11.467 têm autor (ESPN, desde 2007). Cartões: 21.321.
   - Tabelas: 73 conferidas e 5 divergentes; 29 das 34 temporadas fecham inteiras. Nas 5 divergentes, uma tabela publicada tem erro de digitação e a outra fecha com os jogos.
   - Os 34 campeões batem com a lista da RSSSF (Zenit 11, Spartak Moscow 10, CSKA 6, Lokomotiv 3, Rubin 2, Krasnodar 1, Spartak Vladikavkaz 1).
   - Teste de carga "-> OK"; as varreduras não acusam nada.
4. **Pedidos ao banco e ao painel:**
   - carregar `rus-1` (pacote em `data/coleta/rus-1/pacote/`); país RUS;
   - 1992 tem duas fases:
     - a "Primeira fase", com os grupos "A" e "B";
     - o "Grupo do título" e o "Grupo de rebaixamento", com os números da 1ª fase contra os do mesmo grupo somados.
   - 2011/12: a "Fase regular" e os dois grupos finais (rodadas 31 a 44), com os pontos levados;
   - 1996 e 2002: o jogo extra pelo título fica na fase "Desempate da final" e não entra nos números da classificação;
   - a hora é a de Moscou (a ESPN ou o ogol convertido de Brasília), diferente das outras ligas europeias, que guardam a de Brasília;
   - escudos: os do ogol (calendários em `data/cache/ogol-rus-1/`).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol, que tem todos os jogos desde 1992, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF como voto. Em 1992, a matriz, com as datas do ogol;
   - (b) **pontos:** 2-1-0 até 1994 e 3-1-0 desde 1995;
   - (c) **resultados dados fora de campo** (17): fica o placar técnico, com o de campo na observação. São eles:
     - 1992 (2), 1994, 1996 (2) e 1999;
     - 2007, 2011/12, 2012/13 e 2013/14;
     - os 6 da covid (2019/20 e 2020/21) e o de 2022/23.
   - (d) **ogol corrigido**, com a RSSSF, a matriz e, quando havia, a ESPN de acordo:
     - 6 jogos com o mando trocado, em `CORRIGE_MANDO`;
     - o Torpedo x Rostov de 2005, que o ogol dá como "WO" e foi jogado (3-1).
   - (e) **datas:** até 2006, fica a da RSSSF quando fica a 2 dias ou mais da do ogol (179 jogos remarcados, que o ogol deixa no dia da rodada). Desde 2007, a ESPN desempata (9 jogos);
   - (f) **não caíram** (D-18), com a fonte:
     - Torpedo-ZIL em 2003 (virou a base do FC Moscow);
     - FC Moscow em 2009 (desistiu em fevereiro de 2010);
     - Saturn em 2010 (dissolvido);
     - Amkar em 2017/18 e Khimki em 2024/25 (sem licença).
     - Também conferidos: Luch e Okean em 1993 caíram no torneio por 3 vagas; o Tambov em 2020/21 caiu em campo (16º) e foi dissolvido.
   - (g) **identidade** (um clube por artigo da Wikipédia):
     - o Alania das tabelas leva ao artigo do Spartak Vladikavkaz;
     - Terek, Uralmash, Rostselmash, Asmaral, Uralan e Pari NN ficam com o clube de hoje (nomes de época em `EPOCAS`);
     - ficam separados o Torpedo-ZIL e o FC Moscow, o Zhemchuzhina-Sochi e o PFC Sochi, e o Volga e o Nizhny Novgorod.
   - (h) **artilheiros:** pela RSSSF (rustops.html). 13 notas de tabela novas foram traduzidas no MANUAL do notas_wiki.py.
6. **O que não deu para fazer:**
   - hora antes de 2007;
   - autores dos gols e cartões antes de 2007 (a RSSSF os traz em todas as rodadas: fonte possível para depois);
   - 314 diferenças de um dia nas datas até 2006, sem 3ª fonte (fica o ogol).
7. **Onde a revisão deve olhar primeiro:**
   - as 179 datas da RSSSF até 2006;
   - os 6 mandos corrigidos;
   - 1992 (a base é a matriz, e 3 placares vêm da RSSSF ou das notas dela);
   - os grupos finais de 2011/12;
   - a identidade Torpedo-ZIL / FC Moscow.
8. **Próxima tarefa:** a que o Guilherme indicar no plano da Europa (a URSS fica para uma competição à parte, com o escopo antes).

## Recado de fim de coleta — isl-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `isl-1`, Campeonato Islandês, de 1912 a 2026: os 115 títulos da lista da RSSSF, um por ano (escopo A e
   identidade 1, aprovados pelo Guilherme em 22/12/2026). A 1ª divisão: Íslandsmót até 1954, 1. deild de 1955 a 1996,
   Úrvalsdeild de 1997 a 2021 e Besta deild karla desde 2022. Ficam de fora as barragens com a 2ª divisão (1968, 1969, 1975
   e 1976) e 2027.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (yug-1, rus-1, isl-1, irl-1, arm-1, lva-1, bih-1)"), junto com as outras seis ligas da coleta em paralelo.
3. **Números:** 115 edições e 6.538 jogos (6.247 com data, 6.012 com rodada), com 20.527 gols (10.215 com autor) e 32 clubes.
   As tabelas: 211 conferidas e 31 divergentes. Das 111 temporadas com tabela, 92 fecham inteiras. Nas outras, 10 da matriz
   antiga não fecham com as duas tabelas, que concordam entre si (ficam os números publicados), e nas restantes há erro de
   digitação de uma das tabelas. Os 115 campeões batem com a lista da RSSSF: KR 27, Valur 23, Fram 18, ÍA 18, Víkingur
   Reykjavík 9, FH 8, Keflavík 4, Breiðablik 3, ÍBV 3, KA 1 e Stjarnan 1. Teste de carga "-> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar `isl-1` (pacote em `data/coleta/isl-1/pacote/`), país ISL;
   - 1913 e 1914: a edição só com o campeão (o Fram, único inscrito), sem jogos. A varredura acusa "na classificação sem
     jogar" nesses anos e em 1953 (os grupos têm só as tabelas);
   - fases à parte: "Eliminatória" e "Final" em 1929; "Primeira fase" (grupos A e B, sem jogos) e "Final" em 1953;
     "Desempate" (21 jogos, fora dos números da liga) em 1912, 1916, 1926, 1942, 1949, 1957, 1958, 1962, 1964 a 1967, 1970
     a 1972, 1974, 1979 e 1980. A varredura lê o desempate de rebaixamento ou de vaga europeia como final ("pódio x final"
     em 1957, 1958, 1974 e 1979): não é final;
   - desde 2022, "Fase regular", "Grupo do título" e "Grupo de rebaixamento", com os pontos acumulados. A varredura acusa
     "fase fora de ordem" em 2024 e 2025: o grupo de rebaixamento começou um dia antes;
   - escudos: os do ogol (calendários em `data/cache/ogol-isl-1/`; 1955, 1956 e desde 1970).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol em 1955, 1956 e desde 1970, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas
     da RSSSF, que dão o voto, as datas e os autores dos gols. De 1957 a 1969, a matriz, com a rodada, a data e o 3º placar
     da RSSSF. Até 1954, a matriz sem datas;
   - (b) **pontos:** 2-1-0 até 1983 e 3-1-0 desde 1984 (ijshist e o winpoints da Wikipédia);
   - (c) **1912:** fica o 3-1 da RSSSF no desempate KR x Fram, com a nota do 3-2 e a data (02/07/1912) da Wikipédia. O
     Fram x ÍBV fica sem placar ("n/p"): a RSSSF não conta o jogo, e a tabela da Wikipédia dá a vitória ao Fram;
   - (d) **1929:** eliminatória de duas derrotas, pelos {{OneLegResult}} da Wikipédia e pela ijshist (os mesmos 10 jogos). A
     classificação traz o campeão, o vice e os outros na ordem inversa da eliminação;
   - (e) **2020:** encerrado em 30/10 pela covid, com a ordem pela média de pontos por jogo: o Valur campeão e o Fjölnir e o
     Grótta rebaixados. O Stjarnan x KR não jogado sai do pacote;
   - (f) **até 1954 ninguém caiu:** não havia 2ª divisão; quem não voltou no ano seguinte não se inscreveu (D-18);
   - (g) **correções:** o KA x Vestri da 14ª rodada de 2024, uma cópia da 3ª no ogol: fica Vestri 0-2 KA, pela RSSSF e pela
     matriz. Mais 6 datas de jogos adiados, pela RSSSF, e a ordem oficial de 1968 e 1988, pela RSSSF e pela regra da própria
     tabela da Wikipédia;
   - (h) **identidade** (um clube por artigo da Wikipédia): os links ao clube poliesportivo e ao futebol masculino ficam
     juntos (Breiðablik, ÍBV, Keflavík, Grindavík, Valur, FH, Stjarnan, Þór, Fjölnir). ÍB Akureyri, ÍBH e ÍBÍ ficam à
     parte. O Leiftur fica no KF (o artigo para onde o link redireciona), com o nome da época;
   - (i) **artilheiros:** pela RSSSF (ijstops.html, desde 1955).
6. **O que não deu para fazer:** as datas de 1912 a 1954; os jogos dos grupos de 1953; os autores dos gols de 1912 a 1981,
   de 1992 a 1994, de 1996, de 1998 e de 2011 a 2018 (a RSSSF não os traz); os cartões.
7. **Onde a revisão deve olhar primeiro:** as 10 temporadas da matriz que não fecham (1918 a 1943 e 1960 a 1967). Depois,
   os desempates de 1966 e 1979, em que as duas páginas da RSSSF diferem, e o "Finale" de 1916, que só a ijshist traz. Por
   fim, os 8 choques de data com as fontes de acordo (1957, 1959, 1961, 1969, 1974 e 1981).
8. **Próxima tarefa:** a próxima liga do plano da Europa, com o escopo para o Guilherme antes.

## Recado de fim de coleta — irl-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `irl-1`, Campeonato Irlandês, de 1921/22 a 2026: a liga da República da Irlanda inteira (escopo A e identidade 1, aprovados pelo Guilherme em 22/12/2026).
   - A League of Ireland em divisão única (1921/22 a 1984/85) e a Premier Division de inverno (1985/86 a 2001/02).
   - A temporada curta de transição 2002/03, como edição própria.
   - A Premier Division de ano civil (2003 a 2026).
   - Ficam de fora a Irish League de antes de 1921 (a da Irlanda do Norte), as barragens com a First Division e 2027.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (yug-1, rus-1, isl-1, irl-1, arm-1, lva-1, bih-1)"), junto com as outras seis ligas da coleta em paralelo.
3. **Números:**
   - 106 edições e 16.068 jogos: 5.678 com data, 5.864 com rodada e 5.321 com hora.
   - 48.367 gols, 3.161 com autor; 50 clubes.
   - 171 tabelas conferidas e 38 divergentes: 80 das 106 temporadas fecham inteiras. Em 13 das outras, só uma das duas tabelas tem erro de digitação; em 12, a matriz não fecha com as duas, e ficam os números publicados. 1950/51 não tem jogos.
   - Os 106 campeões batem com a lista da RSSSF (Shamrock Rovers 23, Dundalk 14, Shelbourne 14, Bohemian 11).
   - Teste de carga: "-> OK". Varreduras: 3 avisos "na classificação sem jogar", todos explicados (1950/51, Dublin City 2006, Monaghan United 2012).
4. **Pedidos ao banco e ao painel:**
   - carregar `irl-1` (pacote em `data/coleta/irl-1/pacote/`); países: IRL, e NIR para o Derry City;
   - chaves de temporada mistas: "1921/22" até 2002/03, "2003" a "2026"; 2002/03 e 2003 são edições diferentes;
   - "Desempate da final" é a fase dos jogos extras pelo título (1961/62, 1970/71 e o triangular de 1992/93), fora dos números da classificação;
   - 1981/82: o ponto a mais das vitórias e dos empates fora fica em `ajuste_pontos` (pontos por mando);
   - nomes com "(Dublin)": Dolphin, Olympia e St Patrick's Athletic (o nome já é de clubes da Nigéria, do Suriname e da Nova Zelândia);
   - escudos: os do ogol (calendários em `data/cache/ogol-irl-1/`, desde 1996/97).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol desde 1996/97 (as edições de antes vêm vazias), conferido com a matriz da Wikipédia (trava do isr-1), com o football-data e com as rodadas da RSSSF como voto. Antes, a matriz da Wikipédia, conferida com as tabelas finais da RSSSF (ierhist.html);
   - (b) **pontos:** 2-1-0, menos 1981/82 (vitória em casa 3, fora 4; empate em casa 1, fora 2) e 1982/83 (3-1-0); 3-1-0 desde 1993/94;
   - (c) **formatos:** 1992/93 e 1993/94 numa tabela só de 32 jogos (os dois grupos da RSSSF juntados). O Cork City é campeão de 1992/93 pelo triangular, em 1º. 1940/41 com o título dado ao Cork United sem jogo extra (o Waterford recusou);
   - (d) **matriz corrigida, com a prova das tabelas:**
     - 1950/51 sem jogos: a matriz é cópia da de 1949/50.
     - 1992/93: rótulos trocados no grupo de cima (PERMUTA_MATRIZ).
     - 1940/41: Brideville e Limerick trocados.
     - 1941/42 e 1961/62: resultado de campo sem os gols, com os pontos passados ao outro clube.
     - 1922/23: empate dado pela liga.
   - (e) **ogol corrigido:** Shamrock Rovers 3-1 Derry City (1997/98) e Derry 0-0 Drogheda (2006, placar e rodadas), pela RSSSF e pelas duas tabelas;
   - (f) **não caíram** (D-18):
     - ninguém até 1983/84: não havia 2ª divisão, e os clubes eram eleitos;
     - Shelbourne 2006 (rebaixado pela liga por dívidas);
     - Cork City e Derry City 2009 (expulsos);
     - Sporting Fingal 2010 (desistiu).
     - Dublin City 2006 e Monaghan United 2012 desistiram, com os jogos anulados: no fim, sem números;
   - (g) **identidade** (um clube por artigo da Wikipédia): Fordsons com o Cork F.C.; Cork United de 1979 a 1982 com o Albert Rovers; Evergreen com o Cork Celtic; Limerick City e Limerick United com o Limerick. Ficam separados o Cork United (1940-48) e o Cork Athletic (a RSSSF soma os dois), e também "Cork City (1938)" e o Cork City de 1984;
   - (h) **artilheiros:** pela RSSSF (iertops.html, a parte da Premier).
6. **O que não deu para fazer:**
   - datas de 1921/22 a 1995/96 e o placar de uma 2ª fonte nesses anos;
   - os jogos de 1950/51;
   - os jogos anulados do Dublin City e do Monaghan (a RSSSF os traz);
   - autores dos gols antes de 2009 e de 2017 a 2026 (fora parte de 2021), e os cartões. A RSSSF traz os autores de 1999/2000 a 2009: fonte possível para depois.
7. **Onde a revisão deve olhar primeiro:**
   - a PERMUTA_MATRIZ de 1992/93 (dedução pelas tabelas);
   - o jogo Shamrock Rovers x Bray Wanderers do grupo de baixo de 1992/93 (um gol a menos, sem saber em qual dos dois jogos);
   - 1950/51;
   - as 12 temporadas em que a matriz não fecha com as duas tabelas;
   - os pontos passados de 1941/42 e 1961/62.
8. **Próxima tarefa:** a próxima liga da lista da seção 3, com o escopo para o Guilherme antes.

## Recado de fim de coleta — arm-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `arm-1`, Campeonato Armênio, de 1992 a 2025/26: a liga da Armênia independente (escopo A e identidade 1, aprovados pelo Guilherme em 22/12/2026). São os 34 títulos e a primavera de transição de 1995, sem campeão (como o 2021/22 do ukr-1). O calendário foi: ano civil de 1992 a 1995, outono-primavera em 1995/96 e 1996/97, o outono de 1997, ano civil de 1998 a 2011, a temporada longa de 2012/13 (março de 2012 a maio de 2013) e outono-primavera desde 2013/14. Ficam de fora a liga da RSS da Armênia (1936 a 1991), as barragens com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (yug-1, rus-1, isl-1, irl-1, arm-1, lva-1, bih-1)"), junto com as outras seis ligas da coleta em paralelo.
3. **Números:** 35 edições, 4.772 jogos (3.373 com data, 3.666 com rodada), 14.619 gols, 44 clubes. Tabelas: 70 conferidas e 19 divergentes; 28 das 35 temporadas fecham inteiras. Das que não fecham, 2012/13, 2013/14 e 2025/26 têm um erro de digitação numa das tabelas, e a outra fecha com os jogos; 1992, 1995, 1998 e 2011 estão no item 6. Os 34 campeões batem com a lista da RSSSF: Pyunik 16 (contando o [I] e o [II], 1 dividido), Alashkert 4, Shirak 4 (1 dividido), Ararat-Armenia 3, Araks Ararat 2, Urartu 2, e Ararat Yerevan, FC Yerevan, Noah e Ulisses 1 cada. Teste de carga "-> OK"; as varreduras não dão nenhum aviso.
4. **Pedidos ao banco e ao painel:**
   - carregar `arm-1` (pacote em `data/coleta/arm-1/pacote/`). País ARM para todos; o Lernayin Artsakh (o Karabakh Stepanakert de 1999) e o Yerazank (de Stepanakert) têm a observação de Nagorno-Karabakh numa coluna `observacao` do clubes.csv, que o carregador lê;
   - 1992: dois campeões (`campeao` Shirak, `co_campeao` Pyunik, sem vice). Fases: "Primeira fase" (grupos "1" e "2"), "Grupo do título" e "Grupo de rebaixamento". A classificação usa os números das tabelas finais, de 22 jogos;
   - 1995: edição sem campeão (dois grupos, "1" e "2");
   - 2008: a fase "Desempate" (Pyunik 2-1 Ararat, 19/11/2008, na prorrogação);
   - grupos finais em 1998, 2005 e 2019/20;
   - jogos anulados (n/p, sem placar, com o de campo na observação): 1999 (Lernayin Artsakh, 14), 2001 (Kilikia, 1), 2020/21 (Gandzasar, 8) e 2021/22 (Sevan, 13). O clube fica no fim da classificação, sem números;
   - escudos: os do ogol (calendários em `data/cache/ogol-arm-1/`, desde 2007).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol desde 2007, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF como voto. Antes de 2007, a matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF de 1996/97 a 2006 (1999 a 2006 com data);
   - (b) **pontos:** 2-1-0 de 1992 a 1994 e 3-1-0 desde 1995;
   - (c) **1992:** os grupos finais levam só os jogos da 1ª fase entre os clubes do grupo (RSSSF: "teams carried head-to-head group records"). Shirak e Homenetmen dividiram o título (D-07). O mesmo confronto direto vale para o grupo do título de 2005 ("top 6 keep head-to-head results only"), cuja tabela de partida fica fora;
   - (d) **ogol corrigido:** nos jogos adiados de 2007 e 2022/23, o ogol repete o resultado e o mando do outro jogo do par e troca as rodadas (4 jogos e 4 rodadas, pela RSSSF e pela matriz). Também: 2 placares de 2012/13, o W.O. de 2017/18 (0-2 em campo, 0-3 valendo) e o Lori x Ararat de 2019/20 (cancelado, fora do pacote);
   - (e) **W.O. ("DA" no ogol):** o placar vem da matriz ou é o 3-0 contra quem saiu. Os do Ulisses (2015/16), do FC Yerevan (2019/20) e do Lori (2020/21) ficam sem data, porque não houve jogo;
   - (f) **não caíram** (D-18): Kilikia e Shengavit 1992, BKMA 1996/97, Pyunik 1998 (o Kilikia ficou com a vaga), Araks Ararat 2000 (o Spartak ficou com o lugar), Spartak Yerevan 2002 (fusão com o Banants), Lernagorts Kapan e Lernayin Artsakh 2005, Kilikia 2010, Impuls 2012/13, Ulisses e Mika 2015/16, FC Yerevan 2019/20, Lori 2020/21, Noravank 2021/22 e West Armenia 2024/25;
   - (g) **identidade** (um clube por artigo da Wikipédia, com os redirecionamentos de 22/12/2026): o Pyunik junta o Homenetmen/Pyunik [I] e o Pyunik [II], e o Kilikia fica à parte (o de 1992 está no mesmo artigo e entra nele). Banants = Urartu, Tsement = Araks Ararat, Lori Vanadzor = Lori, Zvartnots Echmiadzin = BMA-Arai, e os dois Impuls num clube só. Os nomes da RSSSF que só valem numa temporada estão em `RSSSF_APELIDOS_T`: o "Ararat" de 2004 e 2005 é o Lernagorts-Ararat, e o "Araks" de 2001 é o Spartak;
   - (h) **artilheiros:** pela RSSSF (armetops.html).
6. **O que não deu para fazer:** datas de 1992 a 1998 e rodadas de 1992 a 1995/96. Autores dos gols e cartões: a RSSSF os traz em 2000, de 2002 a 2010 e desde 2022/23, fonte possível para depois. Não fecham com as tabelas: 1998 (a 1ª fase, com a Wikipédia e a RSSSF de acordo entre si), 1992 e 1995 (um gol em poucos clubes) e 2011 (2 gols num Gandzasar x Shirak). Em 1992, 1995, 1998 e 2005, a classificação final fica com os números publicados.
7. **Onde a revisão deve olhar primeiro:** 1998 (a 1ª fase); o Kilikia de 1992, que entra no mesmo clube do de 1999 a 2010 pelo link; o Lernagorts-Ararat de 2004 e 2005, que a RSSSF chama de Ararat Yerevan; e os W.O. de 2024/25 ("Technical result" na RSSSF, alguns com o placar de campo anulado), que ficam com a data do ogol.
8. **Próxima tarefa:** a próxima liga da fila da Europa, com o escopo para o Guilherme antes.

## Recado de fim de coleta — lva-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `lva-1`, Campeonato Letão, de 1922 a 2026: os títulos da Letônia independente na lista da RSSSF (escopo A e identidade 1, aprovados pelo Guilherme em 22/12/2026).
   - O campeonato letão de 1922 a 1926 (o grupo de Riga e o jogo ou o torneio final com a província).
   - A Virslīga de 1927 a 1939/40 (outono-primavera de 1937/38 a 1939/40).
   - O campeonato desde 1991 (1991 ainda com o nome da RSS; Virslīga desde 1992).
   - Ficam de fora 1921, 1940/41, 1941, 1942 a 1945, a liga da RSS (1946-1990), as barragens e 2027.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (yug-1, rus-1, isl-1, irl-1, arm-1, lva-1, bih-1)"), junto com as outras seis ligas da coleta em paralelo.
3. **Números:**
   - 54 edições e 4.957 jogos (4.003 com data, 4.149 com rodada), 14.569 gols, 82 clubes.
   - Tabelas: 93 conferidas e 14 divergentes. 42 das 54 temporadas fecham inteiras; nas outras, quase sempre uma das tabelas tem erro de digitação e a outra fecha com os jogos.
   - De 1922 a 1939/40, só as tabelas finais, mais 4 jogos (as finais e o desempate de 1932).
   - Os 54 campeões batem com a lista da RSSSF (Skonto 15, RFK 8, Olimpia Liepaja 7, Ventspils 6, Riga FC 4, RFS 4…).
   - Teste de carga "-> OK".
4. **Pedidos ao banco e ao painel:**
   - Carregar `lva-1` (pacote em `data/coleta/lva-1/pacote/`). País LVA.
   - De 1922 a 1939/40, edições sem jogos da liga: os números são os da tabela publicada.
   - De 1923 a 1925, a fase "Final"; em 1926, a fase "Torneio final", só com a tabela. Os finalistas da província ficam fora da classificação (D-72), e a varredura acusa "jogou e não está na classificação".
   - Em 1932 e 1992, a fase "Desempate" (o jogo extra pelo título).
   - 1991: a "Primeira fase", com os grupos "A" e "B", e depois o "Grupo do título" e o "Grupo de rebaixamento". A classificação usa os números oficiais de cada grupo: os do título levam só os 8 jogos da 1ª fase entre os classificados.
   - Grupos finais também em 1995, 1996 e 2008. A varredura acusa "fase fora de ordem" em 2008, mas é real: o grupo de rebaixamento começou em 17/08.
   - Clubes excluídos, com os jogos n/p e o clube no fim sem números: Gulbene 2015, Babīte 2017 e Ventspils 2021.
   - Escudos: os do ogol (`data/cache/ogol-lva-1/`, desde 2005).
5. **Decisões tomadas, com o motivo:**
   - (a) **Base:** o ogol desde 2005, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF.
     - De 1992 a 2004 e nos grupos finais de 2008 (o ogol só tem a 1ª fase), a matriz, com a rodada e a data da RSSSF desde 1996 (`casar_rsssf`).
     - De 2005 a 2007, a rodada da RSSSF, porque a do ogol vai de 1 a 12.
   - (b) **1991:** os jogos saem das matrizes da RSSSF (let91.html), sem datas. Os 5 W.O. ("#") ficam com os gols do 3-0, que as tabelas contam.
   - (c) **Antes da guerra:** a tabela da Wikipédia (cópia da RSSSF), conferida linha a linha. Em 1931 o Cēsu SB fica com os gols da RSSSF; em 1939/40, com a Wikipédia, porque a RSSSF soma 13 jogos.
   - (d) **Pontos:** 2-1-0 até 1994 e 3-1-0 desde 1995.
   - (e) **Correções do ogol, todas com a RSSSF:**
     - 2 placares de 2022.
     - 6 datas (2009 e a 12ª rodada de 2013).
     - 5 mandos (2009 e 2013).
     - 2 placares mantidos contra a matriz em 2014.
     - O W.O. de 0-3 do Riga FC x RFS em 08/11/2026: o ogol dá "ANU", e a Wikipédia ainda não tem o jogo.
   - (f) **Correção da matriz de 1997:** o 3º turno do Skonto estava nas colunas erradas. Os links do Daugava e do Universitāte também foram corrigidos.
   - (g) **Não caíram (D-18), cada um com a fonte:**
     - VEF 1994 (fusão) e Interskonto 1994 (sem motivo nas fontes).
     - Universitāte 1997, LU/Daugava 1998, PFK/Daugava 2002, Gauja 2003.
     - Daugava Daugavpils, FK Rīga e Vindava em 2008.
     - Dinaburg 2009 (excluído por apostas, com os jogos seguintes por W.O.).
     - Blāzma 2010, Metalurgs 2013, os dois Daugava de 2014.
     - Skonto 2015, Jelgava 2020, Noah 2021, Spartaks 2022.
     - Valmiera 2024 (−9 e rebaixado à força).
   - (h) **Identidade** (um clube por artigo da Wikipédia):
     - O Olimpija Liepāja de 1990 a 1993 é o Liepājas Metalurgs; o de antes da guerra é o Olimpia Liepaja.
     - O FK Liepāja fica separado do Metalurgs, e o ogol junta os dois num código.
     - O Interskonto, o Skonto/Metāls e o Ķīmiķis ficam à parte, embora tenham na Wikipédia o link de outro clube.
     - Os três "Daugava" levam a cidade.
   - (i) **Artilheiros:** pela RSSSF (lettops.html, 1991 a 2025).
6. **O que não deu para fazer:**
   - Os jogos de 1922 a 1939/40: o kazhe.lv fica para depois, como foi decidido.
   - As datas de 1991 a 1995.
   - Os autores dos gols e os cartões: a RSSSF tem parte deles, mas não foram lidos.
   - A data certa de um dos dois jogos do Metalurgs em 29/07/2012.
7. **Onde a revisão deve olhar primeiro:**
   - 1992 e 1993: a matriz não fecha com uma das tabelas e falta uma 3ª fonte.
   - O Interskonto de 1994: a fonte não diz por que saiu.
   - Clubes antigos que podem ser o mesmo: Cēsu VB e Cēsu SB; Kvadrāts e Sarkanais Kvadrāts; Riga US com o Universitātes Sports (juntei os dois, ambos links vermelhos).
   - Os mandos do ogol em 2009.
8. **Próxima tarefa:** a próxima liga da lista da seção 3 do COMECE-AQUI, com o escopo para o Guilherme antes.

## Recado de fim de coleta — bih-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `bih-1`, Campeonato Bósnio, de 1994/95 a 2025/26: os 32 títulos nacionais reconhecidos pela N/FSBiH e pela RSSSF (escopo A e identidade 1, aprovados pelo Guilherme em 22/12/2026).
   - 1994/95: o torneio curto da NSBiH.
   - 1995/96 a 1999/00: a 1ª liga da NSBiH, só com os clubes bosníacos. Em 1997/98 e 1999/00, o play-off do título com os clubes croatas é a fase final da edição.
   - 2000/01 e 2001/02: a Premijer Liga da Federação.
   - Desde 2002/03: a Premijer Liga nacional.
   - Ficam de fora as ligas da Herceg-Bosna e da Republika Srpska, o play-off da Intertoto de 1999/00, as barragens com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (yug-1, rus-1, isl-1, irl-1, arm-1, lva-1, bih-1)"), junto com as outras seis ligas da coleta em paralelo.
3. **Números:**
   - 32 edições, 7.379 jogos (6.882 com data, 7.195 com rodada), 18.869 gols, 61 clubes.
   - 22 gols com autor, todos das fichas do play-off.
   - 72 tabelas conferidas e 16 divergentes; 21 das 32 temporadas fecham inteiras. Nas outras, quase sempre um gol numa das duas tabelas, com a outra fechando com os jogos.
   - Os 32 campeões batem com a lista da RSSSF: Zrinjski Mostar 9, Željezničar Sarajevo 6, Sarajevo 5, Borac Banja Luka 4, Čelik Zenica 3, Široki Brijeg 2, e Brotnjo, Leotar e Modriča com 1 cada.
   - Teste de carga "-> OK"; varreduras sem avisos.
4. **Pedidos ao banco e ao painel:**
   - Carregar `bih-1` (pacote em `data/coleta/bih-1/pacote/`); país BIH.
   - O Borac Banja Luka tem a mesma chave do `srb-1` (1992/93).
   - 1994/95: fases "Primeira fase" (grupos Sarajevo, Jablanica, Tuzla e Zenica), "Rodada preliminar" (jogo único) e "Grupo final". A classificação soma as fases.
   - 1997/98 e 1999/00: depois da "Liga", as fases "Play-off do título" (grupos Sarajevo/Mostar e A/B) e "Final" (jogo único em 1997/98; ida e volta em 1999/00, com o Brotnjo campeão pelos gols fora). A classificação traz o campeão e o vice da final, os outros do play-off e o resto da liga, com os números somados. Os clubes croatas só têm os jogos do play-off; o Brotnjo, campeão de 1999/00, não jogou a liga.
   - 2016/17 e 2017/18: grupos do título e de rebaixamento, com os pontos da fase regular.
   - 2019/20: interrompida (`INTERROMPIDA`), com o campeão declarado e queda dos dois últimos.
   - Escudos: os do ogol (calendários em `data/cache/ogol-bih-1/`, desde 2002/03).
5. **Decisões tomadas, com o motivo:**
   - (a) **Base:** o ogol desde 2002/03, com a trava do isr-1 e a RSSSF como voto. De 1995/96 a 2001/02, a matriz da Wikipédia, com a rodada, a data e o 3º placar das rodadas da RSSSF (8 placares trocados).
   - (b) **1994/95:** pelos quadros de resultados da Wikipédia, que dão as datas (julho e agosto de 1994). A RSSSF inverte o mando de 17 jogos e dá outro placar a Natron x Sloboda; fica a Wikipédia. Olimpik x Natron não foi jogado e fica fora.
   - (c) **Play-off do título:** pelas fichas e quadros da Wikipédia, iguais aos 26 jogos da RSSSF em 1999/00. Em 1997/98, dos 7 jogos, 5 batem com a RSSSF; nos outros 2 ela inverte o mando (fica a ficha).
   - (d) **2019/20:** o Sarajevo foi declarado campeão, e o Čelik e o Zvijezda 09 caíram (Klix.ba, citado na Wikipédia).
   - (e) **ogol corrigido:**
     - o "Novi Travnik" de 2003/04 a 2007/08 é o NK Travnik;
     - o "Rudar Ugljevik" de 2009/10 é o Rudar Prijedor;
     - 3 datas (jogos com a data de outra rodada);
     - 2 placares, pela matriz e pela RSSSF (Žepče 4-0 Jedinstvo em 2002/03, Čelik 0-1 Modriča em 2006/07).
   - (f) **Identidade:** o NK Zenica (ZSK) com o NK Đerzelez, o FK Olimpic com o FK Olimpik, o Alfa Modriča com o FK Modriča. Exceção aprovada: o Drina Zvornik (Živinice) fica separado do FK Drina Zvornik. 7 clubes sem artigo em inglês têm chave própria.
   - (g) **Tabelas com erro de digitação:** 1997/98, o Jedinstvo com 30 gols pró nas duas tabelas (os jogos dão 39; a soma não fecha), e 2018/19 na Wikipédia. Ficam os jogos.
   - (h) **Artilheiros:** pela ficha do artigo e pela tabela "Top goalscorers" da Wikipédia (bihtops.html, da RSSSF, só traz a liga croata).
   - (i) **Notas das tabelas:** 7 traduções novas no MANUAL do notas_wiki.py.
6. **O que não deu para fazer:**
   - Datas da liga de 1997/98 e 1998/99.
   - Autores dos gols e cartões fora do play-off.
   - Artilheiros de 1994/95, 1998/99 e 1999/00, e o clube dos de 2000/01 e 2001/02.
7. **Onde a revisão deve olhar primeiro:**
   - os gols de 1995/96, que não fecham com as tabelas em 7 clubes;
   - o mando de 1994/95;
   - a ordem da classificação nos anos do play-off;
   - os 7 "rebaixados" de 1994/95, pela regra, sem fonte de queda;
   - o Zenica de 1998/99, que a RSSSF dá como rebaixado e que volta como Đerzelez.
8. **Próxima tarefa:** a que o Guilherme indicar, com o escopo para ele antes.

## Recado de fim de coleta — kvx-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `kvx-1`, Campeonato Kosovar, de 1991/92 a 2025/26 (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026).
   - São os 33 títulos "as independent entity in football" da RSSSF:
     - a liga paralela da FFK de 1991/92 a 1996/97, não reconhecida na época;
     - a Superliga desde 1999/00.
   - Ficam de fora:
     - 1997/98, abandonada; a Besa da tabela "Most titles" da Wikipédia fica só como nota;
     - 1998/99, não disputada;
     - a liga provincial iugoslava (1945 a 1990/91);
     - as barragens com a Liga e Parë;
     - 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (kvx-1, fin-1, kaz-1, mda-1, fro-1, alb-1, mkd-1)"), junto com as outras seis ligas da coleta em paralelo (2º lote).
3. **Números:**
   - 33 edições: 5 só com o campeão, 3 só com a tabela e 25 com os jogos;
   - 4.904 jogos (4.453 com data, todos com rodada), 12.519 gols, 1.159 gols com autor e 39 clubes;
   - 44 tabelas conferidas e 4 divergentes; das 25 temporadas com conferência, 22 fecham inteiras;
   - os 33 campeões batem com a lista da RSSSF;
   - teste de carga "-> OK"; as varreduras só acusam os 7 "na classificação sem jogar" esperados (as edições sem jogos).
4. **Pedidos ao banco e ao painel:**
   - carregar `kvx-1` (pacote em `data/coleta/kvx-1/pacote/`; país KVX);
   - 1991/92 a 1995/96 vêm sem classificação: o carregador põe o campeão em 1º;
   - 1996/97, 1999/00 e 2000/01 vêm só com a tabela publicada;
   - grupos finais ("Grupo do título" e "Grupo de rebaixamento") em 2004/05 e 2005/06, com os pontos da fase regular;
   - escudos: os do ogol (`data/cache/ogol-kvx-1/`, desde 2016/17).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol desde 2016/17 (as edições de antes vêm vazias); a matriz da Wikipédia de 2007/08 a 2015/16; as rodadas da RSSSF de 2001/02 a 2006/07 (não há artigo na Wikipédia antes de 2007/08);
   - (b) **RSSSF como 3ª fonte:** com duas passadas em `casar_rsssf`; desde 2016/17, os W.O. (2016/17, 2017/18, 2021/22 e 2024/25) e o jogo que o ogol não tem (Gjilani 0-2 Llapi, 2023/24);
   - (c) **ogol corrigido em 2017/18:** o 4-0 do Gjilani contra o Vllaznia e o Vllaznia 1-4 Besa que o ogol põe no Vëllaznimi. As datas da 21ª rodada de 2021/22 vêm da RSSSF;
   - (d) **2003/04:** o Gjilani foi desclassificado e os 13 jogos dele ficam anulados (n/p);
   - (e) **não caíram** (D-18): Getoari e Gjilani em 2003/04, Ferizaj em 2006/07 (excluído) e Hysi em 2013/14 (desistiu);
   - (f) **2013/14:** o Prishtina fica com 51 pontos (-6, pela nota da Wikipédia, e em 3º); a RSSSF dá 57, sem a punição;
   - (g) **2007/08:** a ordem de Trepça '89/Drenica e de Fushë Kosova/Besiana segue a RSSSF, pelo confronto direto e pelo saldo;
   - (h) **identidade:**
     - Kosova Vushtrri, Llamkos e Vushtrria juntos;
     - Minatori '89 com o Trepça '89;
     - Gjilani '95 com o Gjilani;
     - "Kitka" no Kika;
     - Skenderaj e Getoari sem artigo;
     - "Flamurtari (Prishtinë)" na exibição.
6. **O que não deu para fazer:**
   - a tabela e os jogos de 1991/92 a 1995/96;
   - os jogos de 1996/97 a 2000/01;
   - a data das rodadas de mais de um dia até 2015/16;
   - os autores fora de 2003/04 a 2006/07 e os cartões.
7. **Onde a revisão deve olhar primeiro:**
   - 2010/11: 3 jogos em que a RSSSF e a Wikipédia discordam;
   - 2025/26: Prishtina e Re x Drenica, com os números publicados;
   - 2013/14: os -6 do Prishtina;
   - 1996/97: a tabela que não fecha;
   - Kitka/Kika e Skenderaj.
8. **Próxima tarefa:** a que o Guilherme indicar no plano da Europa.

## Recado de fim de coleta — fin-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `fin-1`, Campeonato Finlandês, de 1908 a 2026 (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026).
   - São os 117 títulos da lista da RSSSF (finchamp.html); 1914 e 1943 não foram disputados.
   - 1908 a 1929, 1940 e 1942: copa em mata-mata, com todas as rodadas, inclusive as regionais, pela Wikipédia em finlandês.
   - Liga (Mestaruussarja) desde 1930. "1941" é a liga de 1940/41 e "1944" a de 1943/44.
   - 1945 a 1947: a liga interna da SPL como 1ª fase e a fase final contra o TUL, que deu o título.
   - 1948: só a temporada de outono. Futisliiga em 1990 e 1991, Veikkausliiga desde 1992.
   - Ficam de fora: os grupos de acesso e rebaixamento com a 2ª divisão (1979 a 1983, 1993, 2002), as barragens, o play-off europeu, as ligas do TUL, a liga interna da SPL de 1947/48 e 2027.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (kvx-1, fin-1, kaz-1, mda-1, fro-1, alb-1, mkd-1)"), junto com as outras seis ligas da coleta em paralelo (2º lote).
3. **Números:**
   - 117 edições, 13.060 jogos (5.732 com data, 4.663 com rodada), 40.422 gols (2.830 com autor), 159 clubes.
   - Tabelas: 215 conferidas e 26 divergentes. Das 94 temporadas com tabela, 82 fecham inteiras.
   - Era de copa: 67 semifinais e finais iguais às da RSSSF e 5 diferentes.
   - Os 117 campeões batem com a lista da RSSSF (HJK 33, Haka 9, HPS 9, KuPS 8, TPS 8, HIFK 7, Kuusysi 5).
   - Teste de carga "-> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar `fin-1` (pacote em `data/coleta/fin-1/pacote/`); país FIN para todos, também os clubes de Viipuri e Sortavala;
   - fases da copa: "Rodada preliminar", "Oitavas de final", "Quartas de final", "Semifinal", "Final" (1945: "Qualificação", "Qualificação · 2ª rodada", "1ª rodada", "2ª rodada");
   - fases de 1945 a 1947: "Liga interna da SPL" (grupos "A" e "B" em 1945), "Final da SPL", "Desempate da SPL", "Fase final", "Desempate da final";
   - fases da liga: "Play-off · ..." em 1984, 1985 e 1990, "Grupo do título" e "Grupo de rebaixamento", e "Desempate";
   - a varredura dá 4 avisos ("pódio x final" e "classificação x final" em 1945 e em 1947), que estão certos:
     - em 1945, a final interna da SPL (04/11) é o único jogo com data depois da copa, que não tem datas;
     - em 1947, o desempate interno da SPL foi jogado em outubro, depois da fase final de julho;
   - escudos: os do ogol (`data/cache/ogol-fin-1/`, 1991, 1992, 2000, 2001 e desde 2003).
5. **Decisões tomadas, com o motivo:**
   - (a) **era de copa:** a Wikipédia em finlandês (tabelas, chaves e fichas, com as datas), conferida com a RSSSF. Quando as duas diferem, fica a finlandesa, que cita os jornais da época. Os casos: 1909 (a semifinal anulada fica n/p), 1911, 1913, 1918 e 1929;
   - (b) **1945 a 1947:** o campeão é o da fase final, e o campeão interno da SPL fica na observação. A classificação segue a fase decisiva (D-02, D-74 A);
   - (c) **base da liga:** o ogol onde ele tem os jogos. Nos outros anos, a matriz da Wikipédia (trava do isr-1), com as rodadas da RSSSF em 1998, 1999 e 2002;
   - (d) **desempates entre clubes da 1ª divisão** (finhist.html: título, rebaixamento, posição): fase "Desempate", fora dos números;
   - (e) **2019:** as tabelas da RSSSF, porque a Wikipédia só tem a final. **2020:** fase final cancelada; a tabela das 22 rodadas valeu, e a liga não foi interrompida;
   - (f) **ogol corrigido:** AC Oulu 0-3 Inter em 2022 (W.O. pela RSSSF). O "" do ogol em 2023 e 2024 é o play-off europeu e fica fora;
   - (g) **não caíram** (D-18): OTP 1991, PK-35 1998, Atlantis 2001, Jokerit 2003, Allianssi 2005, Tampere United e AC Oulu 2010;
   - (h) **identidade:**
     - juntos o clube e o futebol de HIFK, Ilves e TPS;
     - IKissat separado do Ilves, e o Kuusysi do FC Lahti antes de 1996;
     - o "Suomen Lyseoiden Urheilijat" vira dois clubes (SLU Turku e Joensuun SLU);
     - "IF Drott (Pietarsaari)" e "Arsenal (Helsinki)" levam a cidade, porque os nomes já existem noutro país.
6. **O que não deu para fazer:**
   - datas de 1930 a 1990 e de 1993 a 1997;
   - autores fora de 1999-2001, 2004-2006 e das fichas finlandesas;
   - cartões e artilheiros;
   - 9 temporadas de matriz e a SPL de 1946/47 ficam com os números publicados (as duas tabelas concordam, a matriz não).
7. **Onde a revisão deve olhar primeiro:**
   - as 5 diferenças da era de copa com a RSSSF;
   - os grupos de 2019 (tabelas da RSSSF);
   - os anos de 2022 a 2024 do ogol;
   - as exceções de identidade (Ilves, HIFK, TPS, IKissat, Kuusysi, o código 1906 do ogol);
   - 1945 (88 clubes, a copa sem datas, "Visa" e "T. Yritys" sem link).
8. **Próxima tarefa:** a próxima liga do plano da Europa, com o escopo para o Guilherme antes.

## Recado de fim de coleta — kaz-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `kaz-1`, Campeonato Cazaque, de 1992 a 2026: a liga do Cazaquistão independente, os 35 títulos da RSSSF ("as independent championship", kazchamp.html), um por ano civil (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026). Teve vários nomes: Liga Superior até 2001, Super Liga de 2002 a 2007 e Premier Liga desde 2008. Ficam de fora o campeonato da RSS Cazaque (1936 a 1991), as barragens com a 1ª Liga e 2027.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (kvx-1, fin-1, kaz-1, mda-1, fro-1, alb-1, mkd-1)"), junto com as outras seis ligas da coleta em paralelo (2º lote).
3. **Números:** 35 edições, 7.958 jogos (4.955 com data, 5.342 com rodada), 20.140 gols (5.347 com autor), 41 clubes. Das tabelas, 80 foram conferidas e 29 divergem; 22 das 35 temporadas fecham inteiras. Os 35 campeões batem com a lista da RSSSF: Astana 7, Aktobe 5, Irtysh 5, Kairat 5, Zhenis 3, Yelimay 3, Ordabasy 2, Shakhter 2, Tobol 2 e Taraz 1. Teste de carga "-> OK". As varreduras não acham jogo repetido nem clube com 2 jogos no mesmo dia. Sobram 2 avisos "na classificação sem jogar", que são intencionais: o Batyr em 2000 e o Ertis em 2020, os dois com os resultados anulados.
4. **Pedidos ao banco e ao painel:**
   - carregar `kaz-1` (o pacote está em `data/coleta/kaz-1/pacote/`); país KAZ;
   - fases "Primeira fase" (grupos A e B) e grupos finais em 1992 e 1993;
   - "Fase regular" com o "Grupo do título" e o "Grupo de rebaixamento" em 2002, 2010, 2011 e de 2013 a 2016; em 2011 e de 2013 a 2016 vale a metade dos pontos, e a diferença fica em `ajuste_pontos`;
   - a fase "Desempate" tem os jogos de ouro de 1997, 2000 e 2008 (o de 2008 com pênaltis);
   - a coluna `observacao` do clubes.csv tem o Zhiger (Shymkent) e o Dostyk (Almaty);
   - escudos: os do ogol (calendários em `data/cache/ogol-kaz-1/`, desde 2007).
5. **Decisões tomadas, com o motivo:**
   - (a) **Base:** o ogol desde 2007, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF. Antes, a matriz da Wikipédia com as rodadas da RSSSF (1997 a 2006) e as matrizes da RSSSF (1992 a 1994, `casar_cruzada`, novo) como 3ª fonte. 2016 fica na matriz, com as datas do ogol, porque o calendário dele mistura as fases.
   - (b) **2 fontes contra 1:** quando a matriz e a RSSSF concordam contra o ogol, fica o placar ou o mando delas, desde que não piore a conferência. Foi o caso de 6 jogos de 2009, em que o ogol trocou placares e mandos de dois jogos do mesmo par.
   - (c) **W.O. pelas notas da RSSSF** (`awd_rsssf`, também lidas na linha de baixo): o Vostok de 2008 (expulso depois da 25ª rodada) e jogos de 2004, 2014, 2015, 2023 e 2026. Ficaram fora a revogação dos dois W.O. do MegaSport em 2008 e o Shakhter 2-1 Vostok, anulado por manipulação.
   - (d) **2020:** os "ANU" do ogol ficam fora (a tabela cancelada pela covid e os 2 jogos do Ertis). O Ertis entra no fim da classificação, sem números. O Kairat é o campeão e o Okzhetpes caiu, pela RSSSF.
   - (e) **2024:** os 26 "ANU" do FK Aksu ficam fora; ele estava no calendário mas foi excluído.
   - (f) **Pontos e posições da RSSSF:**
     - 2002: a Wikipédia troca as linhas do Aktobe e do Shakhter no grupo do título;
     - 2012: o Akzhayik com -3;
     - 2013: a punição de 3 pontos é do Irtysh, não do Ordabasy.
   - (g) **Não caíram** (D-18): Okzhetpes 1992, Dostyk (Almaty) 1993, Gornyak 1995, Aktobe e Ulytau 1997 (desistiram), Kairat 1997 (o CSKA Kairat ficou com o lugar), Nasha Kampaniya 1998, Ekibastuzets 1999, CSKA Almaty e Zhiger 2000 (fusões), Kaisar e Akzhayik 2004 (expulsos), Ekibastuzets 2007, MegaSport e Alma-Ata 2008 (fusão), Kairat e Zhenis 2008 (excluídos), Kaisar 2012 e Maktaaral 2023 (sem licença).
   - (h) **Identidade:**
     - os dois FK Astana ficam separados: o de 1964 é o Zhenis, o de 2009 é o Astana;
     - o CSKA Kairat liga ao FC CSKA Almaty;
     - o Zhiger fica à parte do Ordabasy, pela exceção aprovada;
     - a chave do Spartak Semey e do Elimai é Yelimay;
     - o Bolat fica com o Shakhter-Bulat, e o Energetik-2 com o Ekibastuz.
   - (i) **Autores dos gols:** pelas rodadas da RSSSF de 2000 a 2007 e de 2022 a 2026, quando a conta fecha com o placar, e pelas fichas da Wikipédia nos jogos de ouro.
6. **O que não deu para fazer:**
   - datas de 1992 a 1999 e parte das de 2000 a 2006: nenhuma fonte tem;
   - autores de 1997 a 1999 (outro formato na RSSSF) e de 2008 a 2021 (a RSSSF não tem); cartões;
   - os clubes de 1996, 1999, 2006 e da 2ª fase de 2002 em que a matriz não fecha: ficam os números publicados.
7. **Onde a revisão deve olhar primeiro:**
   - 2011: Aktobe x Astana de 10/09 (1-0 no ogol e na matriz, empate nas duas tabelas);
   - 2006 e 1999: as matrizes que não fecham;
   - 2022: a queda do Taraz (a Wikipédia marca "R" sem nota; a RSSSF só marca o Turan e o Akzhayik);
   - 1992 e 1993: o Kokshetau e o Azhar, em que a RSSSF e os links da Wikipédia discordam;
   - 2012 e 2013: as punições em que fiquei com a RSSSF.
8. **Próxima tarefa:** a próxima liga da lista do agente principal (coleta em paralelo de 23/12/2026).

## Recado de fim de coleta — mda-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `mda-1`, Campeonato Moldavo, de 1992 a 2025/26. São os 35 títulos da Moldávia independente na lista da RSSSF (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026). A liga se chamou Divizia Națională de 1992 a 2021/22, Super Liga de 2022/23 a 2024/25 e Liga em 2025/26. Ficam de fora o campeonato da RSS da Moldávia (1940, 1945 a 1991/92), as barragens e os grupos de acesso com a Liga 1, e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (kvx-1, fin-1, kaz-1, mda-1, fro-1, alb-1, mkd-1)"), junto com as outras seis ligas da coleta em paralelo (2º lote).
3. **Números:**
   - 35 edições e 5.365 jogos (3.914 com data, 4.464 com rodada).
   - 14.174 gols, 4.260 com o autor.
   - 52 clubes.
   - Tabelas: 82 conferidas, 77 fecham e 5 divergem. Fecham inteiras 31 das 35 temporadas. Nas outras, a divergência está explicada: digitação da RSSSF em 1992/93, 2001/02 e 2002/03, e a matriz de 1994/95.
   - Os 35 campeões batem com a lista da RSSSF: Sheriff 21, Zimbru 8, Milsami 2, Petrocub 2, FC Tiraspol (o Constructorul) 1 e Dacia 1.
   - Teste de carga "-> OK". As varreduras não dão aviso.
4. **Pedidos ao banco e ao painel:**
   - Carregar `mda-1`; o pacote está em `data/coleta/mda-1/pacote/`.
   - País MDA para todos os clubes, também os da Transnístria (Sheriff, Tiligul-Tiras, FC Tiraspol, Dinamo-Auto, Iskra-Stal, FC Tighina, Happy End, Energhetic), com a observação no clubes.csv.
   - Fases: 1998/99 tem "Fase regular", "Grupo do título" e "Grupo de rebaixamento". Desde 2022/23, a Faza 1 é a "Fase regular" e a Faza 2 é o "Grupo do título". A classificação traz os pontos da Faza 2 e a diferença vai para `ajuste_pontos`. Em 2025/26, isso inclui o bônus da Faza 1.
   - Jogos de ouro, na fase "Desempate": 2015/16 e 2016/17 (este com os pênaltis).
   - Escudos: os do ogol, desde 2007/08 (em `data/cache/ogol-mda-1/`).
5. **Decisões tomadas, com o motivo:**
   - (a) **Base:** o ogol desde 2007/08, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF, que votam. Antes, a matriz, com a rodada, a data e o 3º placar da RSSSF (`casar_rsssf`). Desde 2022/23, a matriz das duas fases com a data do ogol.
   - (b) **ogol incompleto:** em 2008/09, 2010/11 e 2014/15 o calendário para em março. O resto vem da matriz, com a data e a rodada da RSSSF.
   - (c) **Autores dos gols (novo, `autores_rs`):** vêm das rodadas da RSSSF nos vários formatos (parênteses, colchetes, ";" e "-", com e sem minuto). Só entram quando a conta fecha com o placar.
   - (d) **Anulados fora, como na tabela oficial (`FORA_ANULADOS`):** o Rapid Ghidighici em 2007/08 e o Costuleni e o Veris em 2014/15, como aprovado. Também o FC Hîncești em 2002/03, pela mesma regra.
   - (e) **Jogos de ouro:** 2016/17, como aprovado. Também 2015/16 (Dacia 0-1 Sheriff, 29/05/2016), pela mesma regra.
   - (f) **Não caíram (D-18):**
     - Spumante (1996/97);
     - Unisport (1998/99, fusão);
     - Haiduc-Sporting (2000/01);
     - Tiligul-Tiras (2008/09);
     - Iskra-Stal (2012/13);
     - Rapid (2013/14, excluído);
     - FC Tiraspol (2014/15, dissolvido);
     - Academia e Saksan (2016/17);
     - Dacia (2017);
     - Dacia Buiucani e Speranța (2020/21);
     - Florești (2021/22, excluído);
     - Sfîntul Gheorghe e Dinamo-Auto (2022/23; o Dinamo-Auto ficou sem a licença).
   - (g) **Correções com fonte:**
     - no ogol: 2 placares (Iskra-Stal 1-0 Nistru em 2011/12; Zimbru 3-1 FC Tiraspol em 2014/15) e 2 datas e 2 rodadas trocadas (2016/17 e 2020/21);
     - na matriz: FC Tiraspol 4-0 Dinamo-Auto (2014/15);
     - uma data impossível da RSSSF (1998/99) fica sem data.
   - (h) **Identidade (links e redirecionamentos de 23/12/2026):**
     - o Constructorul fica no FC Tiraspol;
     - o Olimpia e o Zaria ficam no FC Bălți;
     - o Victoria Cahul de 1996 a 1998 e o CSCA-Steaua de 2007/08 ficam no Rapid Ghidighici;
     - o Steaua de 2004/05 fica no "Rapid Ghidighici (2005–2008)";
     - o Haiduc-Sporting fica no Politehnica UTM;
     - o FC Hîncești fica no Petrocub.
   - (i) **Artilheiros:** pela RSSSF (moldtops.html).
6. **O que não deu para fazer:**
   - datas de 1992 a 1995/96 e de parte de 1996/97 e 1997/98;
   - 91 datas de 2010/11;
   - autores de 1992 a 1996/97 e de 2009/10 a 2021/22 (a RSSSF não os tem);
   - cartões.
7. **Onde a revisão deve olhar primeiro:**
   - os links que juntam clubes (Victoria Cahul, Haiduc-Sporting e os dois Rapid Ghidighici);
   - os jogos que vêm da matriz e da RSSSF nos anos sem o ogol completo;
   - a pontuação da Faza 2 desde 2022/23.
8. **Próxima tarefa:** a que o Guilherme indicar para a fila europeia.

## Recado de fim de coleta — fro-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `fro-1`, Campeonato Faroês, de 1942 a 2026: os 84 títulos da lista da RSSSF (farchamp.html), um por ano. O escopo A e a identidade 1 foram aprovados pelo Guilherme em 23/12/2026. 1944 não foi disputado, por falta de bolas na ocupação britânica. A liga se chamou Meistaradeildin até 1975, 1. deild de 1976 a 2004 e teve os nomes de patrocínio de 2005 a 2025 (Formuladeildin, Vodafonedeildin, Effodeildin e Betrideildin); em 2026 voltou a ser Meistaradeildin. De 1942 a 1946 entra o torneio inteiro: as fases regionais (Eystan, Sunnan, Vestan e Miðjan), a inter-regional e a nacional. Ficam de fora as barragens entre o 9º da 1ª e o 2º da 2ª divisão (1995 a 2005) e 2027.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (kvx-1, fin-1, kaz-1, mda-1, fro-1, alb-1, mkd-1)"), junto com as outras seis ligas da coleta em paralelo (2º lote).
3. **Números:** 84 edições e 5.703 jogos (5.093 com data e 5.276 com rodada), com 19.248 gols (10.002 com autor), 32 clubes e 49 artilheiros. As tabelas: 142 conferidas e 18 divergentes. Das 80 temporadas de liga, 65 fecham inteiras. Em 12 das outras, uma das duas tabelas tem erro de digitação e a outra fecha com os jogos. Em 1980 e 1985, cada tabela erra clubes diferentes. Em 1994 nenhuma fecha (sem 3ª fonte; ficam os números publicados). Os 84 campeões batem com a lista da RSSSF: HB 24, KÍ 22, B36 11, TB 7, GÍ 6, B68 3, Víkingur 3, EB/Streymur 2, NSÍ 2, B71 1, ÍF 1, SÍ 1 e VB 1. Teste de carga "-> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar `fro-1` (pacote em `data/coleta/fro-1/pacote/`), país FRO;
   - de 1942 a 1946, as fases "Fase regional" (grupo = região, como "Sunnan · semifinal" e "Vestan · desempate"), "Fase inter-regional" (só em 1942), "Semifinal", "Final" e "Desempate da final" (o jogo extra de 1943). Os grupos de 1943, 1945 e 1946 têm só a tabela (fase sem jogos). A classificação traz o campeão e o vice pela final e os outros pela fase a que chegaram;
   - 1948 e 1949: os reservas "HB (reservas)" e "B36 (reservas)", clubes à parte;
   - a varredura acusa "clube com 2 jogos no mesmo dia" em 1960, 1966, 1970, 1971 e 1978. São as datas da RSSSF: não há outra fonte e está explicado no relatório. Acusa também "rodada antes da anterior" em 14 jogos antecipados;
   - escudos: os do ogol (calendários em `data/cache/ogol-fro-1/`, desde 2005).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** de 1942 a 1946, a farhist da RSSSF. De 1947 a 2004, a matriz da Wikipédia, com a rodada, a data e o 3º placar da RSSSF; o placar da RSSSF só fica quando fecha melhor com as tabelas (31 jogos). Desde 2005, o ogol, conferido com a matriz (trava do isr-1) e com a RSSSF (voto, datas e autores);
   - (b) **pontos:** 2-1-0 até 1994 e 3-1-0 desde 1995. Em 1952, o KÍ foi campeão pela média de gols;
   - (c) **W.O.:** o "w/o" e o "o/w" da farhist não dizem sempre quem ganhou. O vencedor é o da Wikipédia, que cita as fichas do FaroeSoccer.com (`WO_TORNEIO`). Desde 1947, a célula vazia da matriz recebe o vencedor do "awarded 0-0 win to ..." da RSSSF. Nos dois casos, o placar é 3-0 sem os gols nas tabelas. Em 2017 (TB/FC Suðuroy/Royn 3-0 ÍF, de campo 2-1) e em 2022 (B36 0-3 B68, de campo 3-1), as tabelas contam o placar dado pelo tribunal;
   - (d) **fora do pacote, como nas tabelas oficiais:** os 4 jogos anulados do VB em 1953, os 2 do KÍ em 1964 e o TB x VB de 1973 (abandonado aos 80 minutos e anulado);
   - (e) **não caíram** (D-18): até 1975 não havia acesso nem rebaixamento. Nas fusões, VB 2004 (o VB/Sumba), GÍ 2007 (o Víkingur) e TB 2016 (o TB/FC Suðuroy/Royn); e o TB/FC Suðuroy/Royn 2018, porque a fusão acabou;
   - (f) **ordem oficial pela RSSSF**, que fecha com os jogos: em 1983, TB 5º, LÍF 6º e B36 7º; em 2004, EB/Streymur 5º, NSÍ 6º e VB 7º (saldo, o critério das outras temporadas);
   - (g) **correções de texto da RSSSF:** "B36 2- EB/Streymur" (2026), "TB 3-1" sem visitante (1967) e "[May 289" (2000);
   - (h) **identidade** (um clube por artigo da Wikipédia): GÍ e LÍF separados do Víkingur; VB separado do Suðuroy (o VB/Sumba de 2005 a 2009); SÍF e MB separados do 07 Vestur (o FS Vágar de 1995 a 2003, com o nome da época); EB separado do EB/Streymur; TB separado do TB/FC Suðuroy/Royn. O Sumba de 1991 a 2000 é o SÍ Sumba. Em 2005 e 2006, a tabela da Wikipédia liga o "VB Vágur": é o VB/Sumba (`LINK_TEMPORADA`). Chaves: a sigla com a cidade nos artigos de nome por extenso ("HB Tórshavn", "KÍ Klaksvík"), e o título sem o FC ou o ÍF nos outros ("Suðuroy", "Skála", "Hoyvík");
   - (i) **artilheiros:** pela RSSSF (fartops.html, de 1980 a 2025, sem 1985).
6. **O que não deu para fazer:**
   - as datas de 1991 a 1996 e de parte de 1997 e 1998;
   - os jogos dos grupos de 1943, 1945 e 1946;
   - os autores dos gols de 1942 a 1961, de 1991 a 2003 e de 2011 a 2018;
   - os cartões: a ESPN e o football-data não têm a liga, e o faroesoccer.com bloqueia o acesso.
7. **Onde a revisão deve olhar primeiro:**
   - 1994, sem 3ª fonte;
   - os W.O. do torneio de 1943 (o "o/w" do Sumba x VB);
   - as ordens de 1983 e 2004 pela RSSSF;
   - as datas da RSSSF com um clube em dois jogos no mesmo dia (1960, 1966, 1970, 1971 e 1978);
   - o nome de 2026 (a Wikipédia diz Meistaradeildin; a far2026.html, Betrideildin).
8. **Próxima tarefa:** a próxima liga do plano da Europa, com o escopo para o Guilherme antes.

## Recado de fim de coleta — alb-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `alb-1`, Campeonato Albanês, de 1930 a 2025/26: os 87 títulos oficiais da RSSSF (albachamp.html, "87; does not include tournaments 1939-1942"; escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026). É o Kampionati Kombëtar até 2002/03 e a Kategoria Superiore desde 2003/04. Ficam de fora os torneios da ocupação italiana (1939, 1940 e 1942), a 1948/49 anulada, as barragens com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (kvx-1, fin-1, kaz-1, mda-1, fro-1, alb-1, mkd-1)"), junto com as outras seis ligas da coleta em paralelo (2º lote).
3. **Números:**
   - 87 edições e 13.820 jogos (5.828 com data, 6.263 com rodada), com 33.206 gols (3.909 com autor) e 47 clubes;
   - tabelas: 142 conferidas e 65 divergentes; 56 das 87 temporadas fecham inteiras;
   - as divergentes são quase todas de 1930 a 1991/92, em que a matriz da Wikipédia é a única fonte jogo a jogo; ali a classificação fica com os números publicados (53 linhas em 21 temporadas);
   - os 87 campeões batem com a lista da RSSSF (Tirana 26, Dinamo City 18, Partizani Tirana 17, Vllaznia 9, Skënderbeu 8, Egnatia 3, Elbasani 2, Teuta 2, Flamurtari 1, Kukësi 1);
   - teste de carga "-> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar `alb-1` (pacote em `data/coleta/alb-1/pacote/`); país ALB, 47 clubes novos;
   - fases com grupos:
     - "Primeira fase" com grupos A, B e C, mais a "Final" (1931, 1945, 1946 e 1948);
     - "Grupo do título", "Grupo de rebaixamento" e "Grupo intermediário" (1950 dentro da "Liga", 1952, 1976/77, 1987/88, 1988/89 e 1996/97);
     - o Final Four de 2023/24 e 2024/25 ("Semifinal", "Disputa do 3º lugar", "Final");
     - o grupo dos 4 de 2025/26, com a metade dos pontos em `ajuste_pontos`;
   - a fase "Desempate" traz os desempates pelo título, pela queda e pela Intertoto;
   - a varredura acusa "pódio x final" e "classificação x final" em 1937, 1977/78, 2002/03 e 2005/06. Nessas quatro temporadas a última fase é o desempate pela queda entre dois clubes da 1ª divisão, e não a decisão do título;
   - escudos: os do ogol (calendários em `data/cache/ogol-alb-1/`, desde 1997/98).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol desde 1997/98 (as edições de antes vêm vazias), conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF como voto. Antes de 1997/98, a matriz da Wikipédia, com a rodada e a data das rodadas da RSSSF de 1994/95 a 1996/97;
   - (b) **mando de 1930 a 1949:** em 55 pares (110 jogos), a matriz da Wikipédia, que cita a RSSSF, põe os dois jogos do par trocados de casa. Os resultados são os mesmos e as tabelas não mudam. Nesses pares fica o mando da matriz da RSSSF;
   - (c) **pontos:** 2 por vitória até 1995/96 e 3 desde 1996/97. Em 1989/90, um ponto a mais pela vitória por 3 gols ou mais e um a menos pela derrota assim; em 1995/96, um a mais pela vitória fora. Os dois bônus estão em `ajuste_pontos`;
   - (d) **decisões depois da tabela:**
     - entram as finais e os desempates pelo título aprovados;
     - entra o desempate da queda de 1937;
     - pela mesma regra (dois clubes da 1ª divisão), entram também os desempates pelo título de 1957, 1961 e 1965/66, os pela queda de 1977/78, 2002/03 e 2005/06 e o da Intertoto de 1999/00;
   - (e) **não caíram** (D-18):
     - sem 2ª divisão em campo: SK Vlora e Muzaka em 1931, Elbasani em 1932;
     - a guerra: Bardhyli e Dragoi em 1937;
     - dissolvidos ou desistentes: Liria e Ylli em 1945; Besa, Apolonia, Erzeni e Spartaku Kuçova em 1946; Lezha em 1950; Dinamo Durrës, Dinamo Shkodra, Luftëtari Tiranë e Tekstilisti em 1955;
     - excluídos ou substituídos: a Vlora em 1948 (excluída da liga de 1949); Dinamo Vlora em 1952 (substituída); Bylis em 2013/14 e Kamza em 2018/19 (excluídos);
   - (f) **ogol corrigido**, com a fonte:
     - 2 placares de 2009/10;
     - 3 mandos: 2008/09 e 2016/17;
     - 1 jogo repetido de 1999/00, que vira o Bylis 2-1 Dinamo City da RSSSF;
   - (g) **derrota para os dois:** 1965/66 (Labinoti x Traktori) e 1966/67 (17 Nëntori x Partizani), pela RSSSF e pela nota da matriz;
   - (h) **identidade** (um clube por artigo da Wikipédia):
     - os nomes do regime comunista ficam com o clube de hoje, com o nome da época;
     - a Dinamo Durrës fica separada do Teuta (exceção aprovada);
     - o AF Elbasani fica separado do KF Elbasani;
     - os links vermelhos ficam como clubes à parte;
   - (i) **artilheiros:** os das 13 páginas da RSSSF que os trazem.
6. **O que não deu para fazer:**
   - datas e rodadas de 1930 a 1993/94 (nenhuma fonte as tem); só a rodada em 1995/96;
   - uma 2ª fonte jogo a jogo de 1950 a 1993/94;
   - autores dos gols fora de 1999/00 a 2008/09;
   - cartões.
7. **Onde a revisão deve olhar primeiro:**
   - as 30 temporadas de 1930 a 1991/92 em que a matriz não fecha com as tabelas (1966/67 tem Tirana e Partizani excluídos no meio da temporada);
   - o mando de 1930 a 1949 pela RSSSF;
   - 1950 (a tabela final é acumulada e a RSSSF não é conferida);
   - o 1952 do zero;
   - a lista dos desempates que entraram além dos aprovados;
   - o Final Four, que fica com o mando do ogol em campo neutro.
8. **Próxima tarefa:** a próxima liga da lista da Europa, com o escopo para o Guilherme antes.

## Recado de fim de coleta — mkd-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `mkd-1`, Campeonato Macedônio, de 1992/93 a 2025/26: a Prva Liga da Macedônia (do Norte, desde 2019) independente (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026). São os 33 títulos da lista da RSSSF (fyromchamp.html) mais 2019/20, interrompida pela covid-19 e sem campeão, como na RSSSF. Ficam de fora o campeonato macedônio de antes da independência (a liga da república iugoslava; a liga nacional da época é a `yug-1`), as barragens com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (kvx-1, fin-1, kaz-1, mda-1, fro-1, alb-1, mkd-1)"), junto com as outras seis ligas da coleta em paralelo (2º lote).
3. **Números:** 34 edições e 6.492 jogos (5.202 com data, 5.310 com rodada, 3.072 com hora). 17.308 gols, 6.029 deles com autor (RSSSF, de 2000/01 a 2014/15). 47 clubes. Tabelas: 71 conferidas e 9 divergentes; 28 das 34 temporadas fecham inteiras. Nas outras: em 1993/94, 1995/96 e 1997/98 a matriz não fecha, sem 3ª fonte, e ficam os números publicados; em 1996/97 e 2025/26 uma das duas tabelas erra; em 2009/10 é a regra dos excluídos, com 0 ponto. Os 33 campeões batem com a lista da RSSSF: Vardar 11, Shkëndija 5, Rabotnički 4, Sileks 3, Sloga Jugomagnat 3, Pobeda (1941) 2, Struga 2, Makedonija G.P., Renova e Shkupi 1 cada. Teste de carga "-> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar `mkd-1` (pacote em `data/coleta/mkd-1/pacote/`), país MKD;
   - grupos finais ("Fase regular", "Grupo do título" e "Grupo de rebaixamento") em 2001/02, 2014/15 e 2015/16, com os pontos acumulados; em 2001/02, só os dos jogos entre os do mesmo grupo;
   - 1993/94: a barragem contra a queda entre o 14º e o 15º, fase "Desempate" (Borec 1-1 Karaorman, 3-2 nos pênaltis), fora dos números da liga;
   - 2019/20: sem campeão e sem vice;
   - 2009/10: o Pobeda (1941) aparece no fim da classificação, sem números (todos os resultados anulados);
   - Vardar, Pelister, Rabotnički e Teteks têm a mesma chave do `clubes_yug.py`: quando a `yug-1` estiver no banco, são os mesmos clubes;
   - a varredura dá 4 avisos esperados: em 1993/94, "pódio x final" e "classificação x final" (a última fase é a barragem contra a queda); em 2009/10, "na classificação sem jogar" (o Pobeda); em 2014/15, "classificação x fase final" (a última fase é o grupo de rebaixamento de 4 clubes);
   - escudos: os do ogol (calendários em `data/cache/ogol-mkd-1/`, desde 2005/06).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol desde 2005/06 (as edições de antes vêm vazias), conferido com a matriz (trava do isr-1) e com as rodadas da RSSSF. Antes disso, a matriz da Wikipédia, e também em 2014/15 (o ogol só tem as rodadas 1 a 18) e em 2015/16 (três turnos mais os grupos), sempre com as datas do ogol onde o jogo casa;
   - (b) **RSSSF rodada a rodada:** desde 1997/98 ela dá a rodada, a data, o 3º placar e os autores (o placar dela só fica quando fecha melhor: 11 jogos trocados). Na era do ogol, ela vota, dá a data que falta (2010/11 inteira) e corrige o jogo do ogol quando concorda com a matriz (os 10 mandos trocados das rodadas 19 e 20 de 2018/19, que a trava não via);
   - (c) **pontos:** 2-1-0 em 1992/93 e 1993/94, 3-1-0 desde 1994/95;
   - (d) **jogos anulados fora**, como na tabela oficial: 1997/98, os do Bregalnica Štip desde a 14ª rodada; 2009/10, todos os do Pobeda e os das rodadas 12 e 13 do Makedonija G.P. e do Sloga. Esses dois perderam os pontos das rodadas 1 a 11 (0 ponto, como na RSSSF; a Wikipédia dá 19 e 11), e o Milano fica em 9º. Em 2024/25 nada foi anulado: os jogos que faltavam ao Gostivari e ao Voska Sport valeram 3-0 para os adversários (a matriz, a RSSSF e a tabela com 33 jogos);
   - (e) **2019/20:** interrompida depois da 23ª rodada, sem campeão e sem rebaixamento, como na RSSSF. Fica a nota de que a federação, segundo a Wikipédia, deu o título ao Vardar, e de que o Sileks foi à Liga dos Campeões porque o Vardar não tinha a licença;
   - (f) **não caíram** (D-18): o Bregalnica Štip em 1997/98, o Makedonija G.P., o Sloga e o Pobeda em 2009/10 (os excluídos) e o Gostivari e o Voska Sport em 2024/25 (desistiram e foram banidos). O Vardar em 2010/11 caiu em campo e ficou com a vaga do Miravci, por isso está sem a marca;
   - (g) **ogol corrigido:** o Milano na página do FK Kumanovo (2007/08 a 2009/10); 5 cópias sem fase da 19ª rodada de 2016/17; a data do Vardar x Shkëndija da 27ª rodada de 2015/16 (o ogol deu o dia do jogo do grupo do título); os 22 "ANU" do Renova em 2022/23, que desistiu antes do início;
   - (h) **identidade** (um clube por artigo da Wikipédia, 47 artigos): o Pobeda (1941) separado do Pobeda (2010), o Bashkimi (1947) do Bashkimi 1947, o Bregalnica Štip do Bregalnica Delčevo, o Sloga Jugomagnat do Shkupi e o Milano do Kumanovo; os refundados do mesmo nome são separados pela temporada (o ogol usa um código só);
   - (i) **artilheiros:** os da Wikipédia (a ficha e a tabela "Top goalscorers"), conferidos com a RSSSF (fyromtops.html). A RSSSF completou o clube de 1997/98, os 20 gols de 2010/11 e o empatado de 1996/97.
6. **O que não deu para fazer:** datas e rodadas de 1992/93 a 1996/97 (nenhuma fonte as tem); a data de 14 das 26 rodadas de 1997/98 e das rodadas 23 a 25 de 2002/03; a hora fora do ogol (e no ogol de 2009/10 e 2010/11); os autores dos gols antes de 2000/01 e desde 2015/16, e os cartões (a ESPN e o football-data não têm a liga).
7. **Onde a revisão deve olhar primeiro:** as tabelas de 1993/94, 1995/96 e 1997/98 (a matriz não fecha e não há 3ª fonte); os excluídos de 2009/10 (os pontos e a ordem); o Vardar em 2010/11; o mando corrigido nas rodadas 19 e 20 de 2018/19; os W.O. de 2024/25. Dos alertas da pesquisa, ficam para o cadastro búlgaro: a bul-1 usa "Vardar Skopje" e "Makedonia Skopje" onde o yug usa "Vardar" e "Gragjanski Skopje", e o "Gotse Delchev Prilep" da bul-1 pode ser o Pobeda (1941).
8. **Próxima tarefa:** nenhuma nesta liga; o agente principal junta os arquivos comuns (MANUAL do notas_wiki.py, documentar.py, COMECE-AQUI e este recado) e refaz a carga antes do commit.

## Recado de fim de coleta — blr-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `blr-1`, Campeonato Bielorrusso (Vysheyshaya Liga), de 1992 a 2026. São as 36 temporadas "as independent championship" da lista de campeões da RSSSF (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026):
   - a primavera de 1992, em turno único;
   - 1992/93, 1993/94 e 1994/95, em outono-primavera;
   - o outono de transição de 1995, em turno único;
   - o ano civil, desde 1996.
   A temporada de 2022 entra sem campeão: o título do Shakhtyor foi cassado em 11/05/2023. Ficam de fora a liga da RSS da Bielorrússia (1922 a 1991), as barragens com a 1ª Liga e 2027.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (blr-1, ltu-1, gib-1, and-1, mlt-1, est-1, geo-1)"), junto com as outras seis ligas da coleta em paralelo (3º lote).
3. **Números:**
   - 36 edições e 7.713 jogos (6.106 com data, 6.719 com rodada, 5.839 com hora).
   - 19.619 gols, 10.753 com o autor.
   - 45 clubes.
   - Tabelas: 80 conferidas, 72 fecham e 8 divergem. Fecham inteiras 29 das 36 temporadas. Nas outras, a divergência está explicada:
     - digitação da RSSSF em 1992/93, 2001 e 2018;
     - digitação da Wikipédia em 2009;
     - em 2013, a punição do Belshina;
     - em 2020, a Wikipédia não conta o W.O. Slutsk x Smolevichi;
     - em 2022, a derrota para os dois.
   - Os 35 campeões batem com a lista da RSSSF: BATE 15, Dinamo Minsk 9, Shakhtyor 3, Slavia Mozyr 2, Maxline (ML) Vitebsk 2, Dnepr-Transmash 1, Belshina 1, Gomel 1 e Dynamo Brest 1.
   - Teste de carga "-> OK".
   - As varreduras dão 3 avisos, explicados no item 4.
4. **Pedidos ao banco e ao painel:**
   - Carregar `blr-1`; o pacote está em `data/coleta/blr-1/pacote/`. País BLR.
   - 2022: o campeão e o vice ficam vazios. O Shakhtyor (1º em campo) e o Energetik-BGU, que é o SKA-1938 (2º), têm a observação na classificação. O Shakhtyor x Belshina da 30ª rodada é derrota para os dois: sem gols, com o 4-1 de campo na observação.
   - Fases: 2013 e 2014 têm a "Fase regular", o "Grupo do título" e o "Grupo de rebaixamento", com os pontos levados. Os desempates estão na fase "Desempate": o do título de 2002 e o do rebaixamento de 2004.
   - A varredura acusa "pódio x final" e "classificação x final" em 2004. É o desempate do rebaixamento, que é o último jogo da temporada; não é uma final.
   - A varredura acusa "fase fora de ordem" em 2013: o grupo de rebaixamento começou um dia antes do grupo do título.
   - Escudos: os do ogol, desde 1999 (em `data/cache/ogol-blr-1/`).
5. **Decisões tomadas, com o motivo:**
   - (a) **Base:** o ogol desde 1999, pelos ids das edições (`OGOL_ID`). Ele é conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF, que votam. De 1992 a 1998, a matriz da Wikipédia, com a rodada, a data, os autores e o 3º placar da RSSSF (`casar_rsssf`).
   - (b) **2022, como aprovado:** a edição fica sem campeão (`SEM_CAMPEAO`) e o Shakhtyor x Belshina conta como derrota para os dois (`DERROTA_DOIS_OGOL`, como no cyp-1). A RSSSF conta 3 gols contra cada um nesse jogo; o pacote grava sem gols.
   - (c) **Anulados fora, como aprovado:** os 15 jogos do Dinamo-93 em 1998 (`FORA_ANULADOS`).
   - (d) **W.O. e tribunal (`awd`):**
     - 1992/93: Neman x Torpedo Minsk e Torpedo Mogilev x Stroitel. A matriz da Wikipédia mostra esses jogos com placar e a nota de vitória técnica (`WO_MATRIZ`).
     - 2004, 2007 (BATE 3-0 Dinamo Minsk), 2008 (Darida 0-3 Granit) e 2009 (Granit 3-0 Neman): pelas notas da matriz.
     - Os jogos restantes do Torpedo Minsk em 2019 e do Sputnik em 2021 (`WO_DA`). Esses jogos não houve: ficam sem data.
     - 2016 (Isloch 0-3 Dynamo Brest), 2020 (Slutsk 0-3 Smolevichi) e 2023 (Naftan 3-0 Smorgon), em `DECIDIDOS`.
   - (e) **Desempates em jogo extra entre clubes da 1ª divisão (fase "Desempate"), pela regra do kaz-1 e do mda-1:**
     - 2002: BATE 1-0 Neman, na prorrogação, pelo título;
     - 2004: Lokomotiv Vitebsk 1-4 MTZ-RIPO, pelo rebaixamento.
     O ogol não tem os dois jogos; vêm das fichas da Wikipédia, com os autores.
   - (f) **Pontos:** 2 por vitória até 1994/95 e 3 desde o outono de 1995. O critério até 2013 é pontos, vitórias e confronto direto (novo, `vitorias_confronto`). Em 2013, o Belshina tem 6 pontos a menos (`PONTOS_OFICIAIS`), pela RSSSF e pela Wikipédia em russo; a Wikipédia em inglês não traz a punição.
   - (g) **Não caíram (D-18):**
     - Ataka e Transmash (1997);
     - Torpedo Minsk (2004, acabou; 2019, desistiu);
     - Krumkachy (2017, excluído);
     - Luch e Dnepr (2018, a fusão no Dnyapro Mogilev);
     - Gorodeya (2020, dissolvido);
     - Rukh e Sputnik (2021).
   - (h) **ogol corrigido com a RSSSF e a matriz de acordo:**
     - o mando trocado em 2006, 2007, 2009, 2015, 2016, 2021, 2023, 2025 e 2026;
     - jogos repetidos pelo ogol, com o placar do turno, em 2006, 2023, 2025 e 2026;
     - datas que davam dois jogos no mesmo dia a um clube: 2006, 2016, 2024 e 2025;
     - rodadas trocadas: 2021, 2023 e 2026;
     - placares de 2005, 2008 e 2012 (regra "2 fontes contra 1").
   - (i) **Identidade (links e redirecionamentos de 23/12/2026):**
     - o FC Dinamo Brest fica no FC Dynamo Brest;
     - o SKB-Lokomotiv fica no Lokomotiv Vitebsk (1986);
     - o Energetik-BGU fica no SKA-1938 Minsk;
     - o Rukh fica no Football Center Brest;
     - o Granit fica no Mikashevichi;
     - o Vedrich fica no "Rechitsa" (FC Rechitsa-2014);
     - ficam separados, por serem artigos diferentes: o Dnepr e o Dnyapro Mogilev, o FC Vitebsk, o Lokomotiv Vitebsk e o Maxline Vitebsk, o FC Bobruisk e o Belshina.
   - (j) **Artilheiros:** pela RSSSF (witrtops.html, até 2025).
6. **O que não deu para fazer:**
   - as datas de 1992 a 1998 (o ogol não tem esses jogos, e a RSSSF só tem parte das datas em 1997 e 1998);
   - os autores de 1992 a 1996, de 1998, de 2007 depois da 7ª rodada e de 2008 a 2017 (a RSSSF não os tem);
   - os cartões.
7. **Onde a revisão deve olhar primeiro:**
   - os desempates de 2002 e 2004, que entraram pela regra dos jogos de ouro;
   - o Dnepr de 2018, que ficou como não rebaixado por causa da fusão;
   - os 6 pontos do Belshina em 2013;
   - as chaves "Rechitsa" e "SKA-1938 Minsk";
   - os jogos de 1997 a 1998, que vêm da matriz e das rodadas da RSSSF.
8. **Próxima tarefa:** a que o Guilherme indicar para a fila europeia.

## Recado de fim de coleta — ltu-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `ltu-1`, Campeonato Lituano, de 1922 a 2026: os 56 títulos da Lituânia independente na lista da RSSSF (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026).
   - 18 do entreguerras: 1922 a 1936, "1937" (a 1ª temporada de outono a primavera, com a chave da RSSSF e ano_inicio 1936), 1937/38 e 1938/39.
   - 38 desde 1990: 1990; 1991; 1991/92 a 1998/99; o outono de transição de 1999; 2000 a 2026 (A Lyga; Toplyga em 2026).
   - Ficam de fora: 1939/40, 1941, 1942, 1942/43, 1943/44, a liga da RSS (1945-1989), o grupo B de 1996/97 (2º nível pela RSSSF), as barragens com a I Lyga e 2027.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (blr-1, ltu-1, gib-1, and-1, mlt-1, est-1, geo-1)"), junto com as outras seis ligas da coleta em paralelo (3º lote).
3. **Números:**
   - 56 edições e 5.719 jogos (4.824 com data, 5.123 com rodada);
   - 15.700 gols, 35 com autor (o mata-mata de 1990 e o jogo extra de 1994/95);
   - 119 clubes;
   - 113 tabelas conferidas e 10 divergentes; 48 das 56 temporadas fecham inteiras;
   - os 56 campeões batem com a lista da RSSSF: Žalgiris 11, FBK Kaunas 8, Ekranas 7, Kovas Kaunas e KSS Klaipėda 6 cada, LFLS Kaunas 4, Sūduva 3, Inkaras, Kareda e Kauno Žalgiris 2 cada, e LGSF, MSK, FK Panevėžys, ROMAR e Sirijus 1 cada;
   - teste de carga "-> OK";
   - varreduras: só "na classificação sem jogar" (o entreguerras e 1990, que só têm tabelas) e "Final com jogos demais" em 1926 (as duas finais).
4. **Pedidos ao banco e ao painel:**
   - carregar `ltu-1` (pacote em `data/coleta/ltu-1/pacote/`; país LTU);
   - fases novas no entreguerras: "Fase regional" (grupos regionais), "Final regional", "Oitavas de final", "Quartas de final", "Semifinal", "Final" e "Desempate"; em 1926 a "Final" tem dois jogos e três clubes;
   - 1990 e 1991 com "Quartas de final", "Semifinal", "Disputa do 3º lugar" e "Final" depois da liga;
   - classificações com números vazios: os 4 clubes da Liga Báltica em 1990 e o grupo de Šiauliai de 1927;
   - 1995/96 com os pontos oficiais (o bônus do outono) e a diferença em `ajuste_pontos`;
   - 43 jogos anulados (n/p);
   - nomes de época em `nomes_fonte` ("epoca:", por exemplo Banga Kaunas para o FBK e Sakalas Šiauliai para o Kareda);
   - escudos: os do ogol (calendários em `data/cache/ogol-ltu-1/`, desde 2005).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol desde 2005, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF como voto. De 1991 a 2004, a matriz, com a rodada, a data e o 3º placar da RSSSF (`casar_rsssf`, com um leitor novo para os formatos lituanos). De 2016 a 2019, a fase regular em quatro turnos e o grupo do título pelo "POff" do ogol;
   - (b) **entreguerras:** as tabelas da litohist.html, conferidas com as da Wikipédia. Nos anos de grupos regionais, a ordem é a do título (o campeão, o vice e os eliminados em cada fase), e os números são os dos grupos; o mata-mata fica fora dos números, como as finais da lva-1;
   - (c) **1990:** a tabela da Aukščiausioji lyga como 1ª fase e o mata-mata de 8 pela Wikipédia em lituano (datas de 15/10 a 04/11/1990, autores, estádio, árbitro). A RSSSF diz "took place in 1991", e ficam as datas da Wikipédia lt;
   - (d) **1996/97:** só o grupo A; o grupo B, 2º nível, fica fora (FORA_TABELA). Os clubes do grupo de rebaixamento de 1995/96 ficam como rebaixados;
   - (e) **anulados** (n/p, o clube no fim e sem números): ROMAR 1995/96, Panerys 1998/99, Vėtra 2010 e Riteriai 2026. Em 2026 o ogol dá "ANU" sem placar, e os placares de campo dos 17 jogos vêm da RSSSF;
   - (f) **não caíram** (D-18): as fusões, renomeações, desistências, exclusões e licenças negadas listadas no relatório (por exemplo, o FBK, o Atlantas e o Žalgiris em 2008, o Ekranas em 2014, o Atlantas e o Palanga por manipulação em 2019);
   - (g) **ogol corrigido**, sempre com a RSSSF e a matriz: o jogo em dobro de 2008, 2 placares, 4 mandos e 5 datas;
   - (h) **identidade:** o "Sakalas Šiauliai" fica com o FK Kareda, pela nota do artigo FC Šiauliai; o Tauras Šiauliai fica à parte; o ROMAR, o Žalgiris-Volmeta e o Ardena ficam separados do clube que a RSSSF diz ser o mesmo;
   - (i) **artilheiros:** pela RSSSF (litotops.html, de 1991 a 2025);
   - **esperam o Guilherme:** se o Sakalas de 2001 a 2003 deve mesmo ficar com o Kareda (a RSSSF diz que é o Klevas Šiauliai renomeado) e se as renomeações separadas pela identidade 1 ficam como estão.
6. **O que não deu para coletar:**
   - os jogos das ligas do entreguerras e da Aukščiausioji lyga de 1990;
   - as datas de 1992/93 a 1994/95 e de parte de 1991 a 1996/97 (a RSSSF dá intervalos de dias);
   - os autores dos gols e os cartões. A RSSSF traz os autores em algumas temporadas desde 2004: é fonte possível para depois.
7. **Onde a revisão deve olhar primeiro:**
   - o grupo de rebaixamento de 1992/93 (Neris x Kareda sem 3ª fonte);
   - a identidade dos clubes de Šiauliai (Sakalas, Kareda, Tauras, FC Šiauliai e FA Šiauliai);
   - a classificação de 1990 e a das temporadas regionais do entreguerras;
   - os anulados de 2010 e 2026;
   - as correções do ogol de 2008, 2013 e 2016.
8. **Próxima liga:** as outras do lote seguem com os seus agentes (Gibraltar, Andorra, Malta, Estônia e Geórgia); a seguinte depende do Guilherme.

## Recado de fim de coleta — gib-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `gib-1`, Campeonato Gibraltino, de 1907/08 a 2025/26 (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026).
   - São os 112 títulos da lista de campeões da RSSSF (gibchamp.html): 119 temporadas menos as 7 sem campeão (1915/16, 1941/42 a 1944/45, 1977/78 e 2019/20).
   - Somam 113 títulos: o de 1984/85 foi dividido entre o Glacis United e o Lincoln.
   - O nome da liga mudou: Gibraltar Football League, GFA Senior League, First Division, Premier Division, National League e, desde 2022/23, Gibraltar Football League de novo.
   - Ficam de fora: os 11 "campeões" de 1895/96 a 1905/06 da Wikipédia, 2019/20 (null and void), as barragens com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (blr-1, ltu-1, gib-1, and-1, mlt-1, est-1, geo-1)"), junto com as outras seis ligas da coleta em paralelo (3º lote).
3. **Números:**
   - 112 edições: 81 só com o campeão, 5 só com a tabela e 26 com os jogos.
   - 2.153 jogos (2.044 com data, 1.972 com rodada, 1.158 com hora) e 7.842 gols.
   - 3.061 gols com autor, das fichas do ogol de 2017/18 a 2025/26.
   - 32 clubes.
   - Tabelas: 49 conferidas e 9 divergentes; 21 das 26 temporadas com jogos fecham inteiras. Nas outras: 1999/00 (1 gol, só a RSSSF), 2012/13 e 2013/14 (erro da tabela da Wikipédia), 2022/23 e 2025/26 (explicados).
   - Os 113 títulos batem com a lista da RSSSF: Lincoln 30, Glacis 17, Prince of Wales 16, Britannia 13, Gibraltar United 11, Europa 7, Manchester 7...
   - Teste de carga "-> OK".
4. **Pedidos ao banco e ao painel:**
   - Carregar `gib-1` (pacote em `data/coleta/gib-1/pacote/`), país GIB.
   - 1984/85: título dividido (`co_campeao` Lincoln Red Imps).
   - 81 edições só com o campeão, sem o vice (o carregador põe o campeão em 1º). 1952/53 tem 2 jogos, sem a classificação.
   - 1950/51: a fase "Desempate do título" (Gibraltar United 3-2 Europa, 09/12/1950).
   - Desde 2020/21: as fases "Fase regular", "Grupo do título" e "Grupo inferior" (o Challenge Group, sem rebaixamento), com os pontos acumulados.
   - 2020/21: o Boca Gibraltar fica no fim da classificação, sem números (resultados anulados).
   - A varredura dá avisos esperados:
     - 86 "na classificação sem jogar": as edições só com o campeão ou só com a tabela;
     - 1 "jogou e não está na classificação": 1952/53.
   - Escudos: os do ogol (calendários em `data/cache/ogol-gib-1/`, desde 2013/14).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:**
     - o ogol desde 2013/14, pelo id de cada edição, conferido com a matriz (trava do isr-1) e com as rodadas da RSSSF;
     - 2011/12 e 2012/13: a matriz com `casar_rsssf`;
     - 1999/00 a 2010/11: as rodadas da RSSSF (leitor próprio `rsssf_gib.py`);
     - antes, `montar_antigas`;
   - (b) **pontos:** 2 por vitória nas tabelas até 1994/95 e 3 desde 1998/99 (o ano da troca não se sabe);
   - (c) **1907/08:** Prince of Wales (RSSSF), com o Britannia citado na observação;
   - (d) **1945/46:** Fortress Royal Engineers, time militar, com aviso;
   - (e) **correções com fonte:**
     - o Lynx 2-5 St Joseph's de 2012/13, pela RSSSF;
     - 4 placares e 1 W.O. de 2015/16;
     - 2 jogos do Magpies em 2025/26, pela matriz;
     - os "DA" do ogol, pela RSSSF ou pela matriz;
     - o St Joseph's 3-0 Mons Calpe de 2022/23, pela nota da Wikipédia;
     - em 2025/26, o Magpies e o Manchester 62 ficam com os números publicados;
     - em 2020/21, os 5 jogos anulados do Boca ficam sem placar (n/p), e os 4 não jogados ficam fora;
   - (f) **não caíram** (D-18):
     - Shamrock 101 em 2008/09;
     - Gibraltar United em 2010/11 (fusão com o Lions);
     - Gibraltar Phoenix e Gibraltar United em 2018/19;
     - Boca Gibraltar em 2020/21;
     - Manchester 62 em 2025/26 (dissolvido);
   - (g) **identidade** (um clube por artigo da Wikipédia):
     - Lincoln, Newcastle FC e Lincoln Red Imps são um clube só;
     - o Manchester United FC é o Manchester 62;
     - o Europa é um clube só desde 1925, com o College Cosmos e o College Europa;
     - o Lions FC é o Lions Gibraltar, e o Gibraltar United fica separado;
     - o Britannia FC é o Britannia XI;
     - o Pegasus é o Europa Pegasus;
     - o Chief Construction e o Chief Constructor são um clube só;
     - nomes com "(Gibraltar)": "Europa (Gibraltar)" e "Sheffield (Gibraltar)"; o Gibraltar F.C. fica "Gibraltar FC";
   - (h) **artilheiros:** os da Wikipédia, desde 2013/14.
6. **O que não deu para fazer:**
   - a tabela e o vice de 81 edições antigas;
   - uma 2ª fonte para as 5 tabelas antigas;
   - as datas de 1999/00;
   - os autores dos gols antes de 2017/18;
   - os cartões.
7. **Onde a revisão deve olhar primeiro:**
   - o Europa com o College Cosmos e o College Europa (o artigo do College 1975 conta outra história);
   - os rebaixados pela regra sem motivo nas fontes: Rock Wolves (6º) e Pegasus em 2001/02, PwC Laguna em 2009/10, Lynx em 2010/11, Combined Services e St Theresa's em 1998/99;
   - 2022/23 e 2025/26 (as tabelas e os W.O.);
   - a tabela parcial de 1998/99.
8. **Próxima tarefa:** nenhuma nesta liga. O agente principal junta os arquivos comuns (o MANUAL do notas_wiki.py, o documentar.py, o COMECE-AQUI e este recado) e refaz a carga antes do commit.

## Recado de fim de coleta — and-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `and-1`, Campeonato Andorrano, de 1994/95 a 2025/26: a lista inteira de campeões da RSSSF (andochamp.html), os 32 títulos da Primera Divisió (opção B e identidade 1, aprovadas pelo Guilherme em 23/12/2026). 1994/95 é o título amador de antes da liga da FAF, que a federação reconhece, e entra só com o campeão. 1995/96, a 1ª temporada da FAF, entra só com a tabela final. Desde 1996/97, entram os jogos. Ficam de fora a barragem com a Segona Divisió (Partit de Promoció) e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (blr-1, ltu-1, gib-1, and-1, mlt-1, est-1, geo-1)"), junto com as outras seis ligas da coleta em paralelo (3º lote).
3. **Números:**
   - 32 edições e 2.810 jogos (2.705 com data, 1.472 com hora, 2.730 com rodada).
   - 10.044 gols, nenhum com o autor.
   - 31 clubes.
   - Tabelas: 148 comparadas com os jogos, 144 batem e 4 divergem. As 4 são tabelas da RSSSF (2014/15, 2015/16, 2019/20 e 2025/26); a da Wikipédia bate com os jogos nas 30 temporadas. Fecham inteiras 26 das 30 temporadas com jogos.
   - Os 32 campeões batem com a lista da RSSSF: FC Santa Coloma 13, Inter Club d'Escaldes 5, Principat 3, Encamp, Sant Julià, Rànger's e Lusitanos 2 cada, Constel·lació, Atlètic Club d'Escaldes e UE Santa Coloma 1 cada.
   - Teste de carga "-> OK". As varreduras dão 8 avisos, todos explicados no item 4. O datas_repetidas não dá nenhum.
4. **Pedidos ao banco e ao painel:**
   - Carregar `and-1`; o pacote está em `data/coleta/and-1/pacote/`. País AND.
   - 1994/95 não tem classificação (só o campeão) e 1995/96 só tem a tabela final: as duas não têm jogos. A varredura acusa "na classificação sem jogar" nas duas, como esperado.
   - Fases: de 2000/01 a 2021/22, "Fase regular", "Grupo do título" e "Grupo de rebaixamento". As tabelas dos grupos levam os pontos da fase regular. Em 2000/01, os grupos começam com um bônus de um terço dos pontos: a classificação traz os pontos dos grupos, e a diferença vai para `ajuste_pontos`. Os dois grupos são paralelos, e por isso a varredura acusa "fase fora de ordem" (2000/01, 2001/02, 2019/20) e "classificação x fase final" (2008/09, 2015/16, 2016/17).
   - 2024/25: Penya Encarnada x Atlètic Club é derrota para os dois (gols vazios). As tabelas contam o 0-3 para cada um.
   - Escudos: os do ogol, desde 2008/09 (em `data/cache/ogol-and-1/`).
5. **Decisões tomadas, com o motivo:**
   - (a) **Base:** a matriz da Wikipédia em todas as temporadas com jogos. O ogol não separa as fases: dá a fase regular de três turnos (2016/17 a 2021/22) como uma só, e os grupos como "POff" e "POut", sem rodada. A rodada e a data vêm das rodadas da RSSSF (`casar_rsssf`). Desde 2008/09, a data, a hora e a rodada vêm do ogol, pelo par e pelo placar (`casar_ogol`).
   - (b) **3ª fonte do placar:** fica o placar da RSSSF ou o do ogol só quando fecha melhor com as tabelas. Foram 9 trocas pela RSSSF e 1 pelo ogol.
   - (c) **Mando:** 12 jogos de 2022/23 e 1 de 2023/24 ficam com o mando do ogol e da RSSSF, que a matriz inverte. Em 2011/12, um jogo fica com o mando da matriz, que a tabela cruzada da RSSSF confirma. Nos 7 jogos sem ogol em que a RSSSF dá o mando ao contrário (1996/97, 2001/02, 2003/04), fica o da matriz, com nota.
   - (d) **2017/18:** são 108 jogos, não os 104 da ficha da Wikipédia. Os grupos finais vêm do ogol, porque o artigo não tem as matrizes deles; a RSSSF também os tem, e as tabelas fecham. **2025/26:** saem dois jogos repetidos da matriz (o ogol tem a fase inteira sem eles).
   - (e) **Anulados fora, como na tabela oficial:** o CE Benito em 1999/2000 e o Pas de la Casa em 2025/26 (os 27 "ANU" do ogol). 2019/20 entra normal: o jogo abandonado foi completado e vale 1-1. Os W.O. ficam com a marca "awd" (23 jogos).
   - (f) **Não caíram (D-18):**
     - Construccions Emprim (1995/96, desistiu);
     - Aldosa, Les Bons e Spordany Juvenil (1996/97) e Veterans d'Andorra (1997/98): não havia rebaixamento antes da Segona Divisió, criada em 1999;
     - Constel·lació (1999/2000, suspenso pela FAF);
     - UE Santa Coloma (2025/26, 2º colocado, com o rebaixamento administrativo na Wikipédia).
   - (g) **Identidade (links e redirecionamentos de 23/12/2026):**
     - os nomes de patrocínio são os clubes ligados nas tabelas da Wikipédia, casados com a RSSSF pelos números;
     - em 1997/98, Joieries Aurum = Engolasters, Cava Benito = Benito, Magatzems Lima = Deportivo La Massana, Assegurances Doval = Gimnàstic Valira;
     - o Sporting Engordany é o Sporting Club d'Escaldes, pelo artigo do clube;
     - o Francfurt Cerni e o FC Cerni são a UE Extremenya;
     - o FC Santa Coloma e o UE Santa Coloma são separados e ficam com a sigla na chave.
   - (h) **Artilheiros:** a ficha e a tabela "Top scorers" dos artigos, só desde 2011/12. Em 2024/25 fica a tabela (24 gols), porque a ficha estava desatualizada.
6. **O que não deu para fazer:**
   - 1994/95 sem a tabela e 1995/96 sem os jogos, em nenhuma fonte.
   - 105 jogos sem data (1996/97 e 1997/98).
   - A hora só nos jogos do ogol.
   - Autores dos gols e cartões: nenhuma fonte os tem.
7. **Onde a revisão deve olhar primeiro:**
   - o Veterans d'Andorra, que a Wikipédia liga ao FC Andorra;
   - o Spordany Juvenil, que a RSSSF dá como o antigo nome do Sporting d'Escaldes;
   - o UE Santa Coloma fora de 2026/27;
   - os pontos do Aldosa em 1995/96 (25 na RSSSF, 28 pelo V-E-D);
   - as tabelas da RSSSF de 2014/15, 2015/16 e 2025/26;
   - os 7 mandos sem 3ª fonte.
8. **Próxima tarefa:** as outras ligas do 3º lote (Lituânia, Gibraltar, Malta, Estônia e Geórgia), com o escopo já aprovado.

## Recado de fim de coleta — mlt-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `mlt-1`, Campeonato Maltês, de 1909/10 a 2025/26: a First Division (até 1979/80) e a Premier League (desde 1980/81). Escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026.
   - Entram os 111 títulos da RSSSF (maltchamp.html), cada um com todas as fases: grupos e pools de 1978/79 e 1983/84, fases finais de 1999/2000 a 2013/14 e 2021/22, três turnos em 2014/15 e 2015/16, e em 2024/25 e 2025/26 os dois turnos, a Final Four e as barragens entre clubes da 1ª divisão.
   - Ficam de fora 1910/11, 1915/16 e 1940/41 a 1943/44 (não disputados), as barragens com a 2ª divisão, os play-offs de vaga europeia e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (blr-1, ltu-1, gib-1, and-1, mlt-1, est-1, geo-1)"), junto com as outras seis ligas da coleta em paralelo (3º lote).
3. **Números:**
   - 111 edições e 8.514 jogos: 4.642 com data e 4.685 com rodada.
   - 25.258 gols, 411 com autor (só 2004/05). 54 clubes.
   - 247 tabelas conferidas e 75 divergentes; 68 das 111 temporadas fecham inteiras.
   - Os 111 campeões batem com a RSSSF: Floriana 27, Sliema 26, Valletta 25, Hibernians 13, Ħamrun 11, Birkirkara 4, Rabat Ajax 2, St. George's, KOMR e Marsaxlokk 1.
   - Teste de carga "-> OK". As varreduras só acusam 2009/10, cuja última fase é o desempate pelo 3º lugar.
4. **Pedidos ao banco e ao painel:**
   - carregar `mlt-1` (pacote em `data/coleta/mlt-1/pacote/`); país MLT;
   - as fases finais ("Grupo do título" e "Grupo de rebaixamento") de 1999/2000 a 2015/16 começam com a metade dos pontos: a classificação traz os pontos oficiais, e a diferença fica em `ajuste_pontos`;
   - 2024/25 e 2025/26 têm fases com o prefixo "1º Turno - " e "2º Turno - ", mais "Semifinal", "Disputa do 3º lugar", "Final" e "Desempate". A agregada dos dois turnos vai em `tabelas_publicadas` como "Classificação agregada";
   - a varredura acusa "pódio x final" em 2009/10: a última fase é o desempate pelo 3º lugar, não a final;
   - a hora é a do ogol, sem converter o fuso, como nas outras ligas;
   - escudos: os do ogol (calendários em `data/cache/ogol-mlt-1/`, desde 2008/09).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** a matriz da Wikipédia, que todas as temporadas têm. Em cada fase, o ogol (desde 2008/09) e as rodadas da RSSSF (1995/96 a 2007/08) dão a data, a hora e a rodada, casados par a par. O placar diferente fica o que fecha melhor com as tabelas, uma troca a uma e duas a duas (39 trocas). As matrizes incompletas de 2014/15 e 2025/26 ganham os jogos do ogol;
   - (b) **mando:** valem as rodadas da RSSSF, a lista de jogos que as tabelas da Wikipédia citam (91 jogos, quase todos em 1997/98); o ogol não muda o mando da matriz;
   - (c) **pontos:** 2 por vitória até 1993/94 e 3 desde 1994/95. A metade dos pontos para cima é regulamento. Onde a Wikipédia arredonda para baixo ou troca os ajustes, ficam os pontos da RSSSF (15 clubes);
   - (d) **punições:** 1951/52, 1966/67, 1977/78, 1983/84 (o -1 do Valletta, aplicado como na RSSSF, com a observação de que é incerto), 1989/90, 2004/05 (Msida -2), 2009/10 (Msida -10, pela nota da Wikipédia), 2011/12 (Marsaxlokk -4), 2013/14 (Floriana -6) e 2016/17 (Mosta -5). O -2 de 1999/2000 (Ħamrun) e o -5 do Qormi em 2020/21 foram na 2ª divisão e não entram;
   - (e) **desempates:** 25 jogos entre clubes da 1ª divisão na fase "Desempate": título, colocação, o 6º lugar de 2001/02, o 3º de 2009/10 e as barragens de 2008/09, 2024/25 e 2025/26. Os W.O. de 1929/30 e 1932/33 ficam só como observação;
   - (f) **anulados e interrompidas:** o Valletta United (1912/13), o Vittoriosa Stars e o Marsaxlokk (2009/10) ficam fora das tabelas e do pacote. 2019/20 e 2020/21 estão como INTERROMPIDA com campeão declarado; em 2020/21 caem 4;
   - (g) **rebaixamento:** até 1944/45 as fontes não dão rebaixamento. O Marsaxlokk de 2008/09 não caiu em campo (D-18). O Msida e o Ħamrun caíram em 2008/09, mas foram readmitidos, e pela regra não são rebaixados;
   - (h) **identidade:** as junções da Wikipédia. Os links que não são clube têm chave própria (KOMR, Malta University, Cottonera, Malta Police). O Sliema Rangers de 1920/21 fica separado do Sliema Wanderers. Na matriz de 1992/93, os rótulos do Ħamrun e do Valletta estavam trocados e foram corrigidos. A chave é "Hamrun Spartans", o título do artigo;
   - (i) **artilheiros:** pela RSSSF (malttops.html).
6. **O que não deu para fazer:**
   - datas antes de 1992/93 e de 1993/94 a 1995/96, e a maior parte das de 1996/97 e 1997/98;
   - autores dos gols fora de 2004/05 (as fichas do ogol não foram baixadas) e cartões;
   - o mini-torneio de rebaixamento de 1988/89;
   - o Marsaxlokk 2-2 Tarxien de 2011/12, que as tabelas contam como vitória do Tarxien.
7. **Onde a revisão deve olhar primeiro:**
   - 2011/12 e 2009/10 (o -10 do Msida, que a RSSSF não dá);
   - as fases finais de 2003/04 e 2007/08 (pontos da RSSSF);
   - 1997/98 (65 jogos com o mando da RSSSF);
   - 1978/79 (grupo B);
   - o "Tigers" de 1939/40, que a Wikipédia liga ao Xewkija Tigers, clube de Gozo.
8. **Próxima tarefa:** as outras ligas do lote 3, com o agente principal juntando os arquivos comuns.

## Recado de fim de coleta — est-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `est-1`, Campeonato Estoniano, de 1921 a 2026. São os 55 títulos "Republic of Estonia" da RSSSF (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026): 19 do entreguerras (o mata-mata de 1921 a 1928, a liga de 1929 a 1936 e de 1937/38 a 1939/40) e 36 desde 1992 (a primavera de 1992, 1992/93 a 1997/98, o outono de transição de 1998 e a Meistriliiga de 1999 a 2026). Ficam de fora 1941 a 1944, a liga da RSS da Estônia (1945 a 1991), os torneios de acesso e as barragens com a Esiliiga, e 2027.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (blr-1, ltu-1, gib-1, and-1, mlt-1, est-1, geo-1)"), junto com as outras seis ligas da coleta em paralelo (3º lote).
3. **Números:**
   - 55 edições e 5.733 jogos (4.723 com data, 4.682 com rodada).
   - 19.489 gols, 4.495 com o autor.
   - 61 clubes.
   - Tabelas: 108 conferidas fecham e 10 divergem. Fecham inteiras 38 das 47 temporadas com tabela. Nas outras, a divergência está explicada: digitação de uma das tabelas em 1933, 1935, 1938/39, 1939/40, 1994/95, 1997/98, 2001 e 2007, e a matriz de 1932.
   - Os 55 campeões batem com a lista da RSSSF: Flora 16, Levadia 12, Sport 9, Estonia 5, ESS Kalev, Norma, Lantana, Nõmme Kalju e TJK 2 cada, e Olümpia, TVMK e FCI Tallinn 1 cada.
   - Teste de carga "-> OK". As varreduras dão um só aviso, explicado: dois jogos Flora x Paide no mesmo dia em 2025, pelo ogol.
4. **Pedidos ao banco e ao painel:**
   - Carregar `est-1`; o pacote está em `data/coleta/est-1/pacote/`. País EST.
   - 1921 a 1928, mata-mata: fases "Rodada preliminar", "Eliminatória" (a eliminação dupla de 1924 e 1925), "Quartas de final", "Semifinal" e "Final". A classificação é de copa (D-02). Os jogos trazem estádio, público e árbitro.
   - 1992: "Primeira fase" com os grupos "Oeste" e "Leste", "Grupo do título" e "Grupo de rebaixamento". A classificação vem das tabelas dos torneios finais (D-74).
   - 1994/95 a 1997/98: "Fase regular" e "Grupo do título", com a metade dos pontos em `ajuste_pontos`.
   - 2020 e 2021: "Fase regular", "Grupo do título", "Grupo intermediário" (o 5º lugar, só em 2020) e "Grupo de rebaixamento", com as tabelas da RSSSF.
   - 1993/94: o desempate na fase "Desempate"; o Tevalte (Lantana Tallinn) no fim da classificação, sem números.
   - Escudos: os do ogol, desde 1999 (em `data/cache/ogol-est-1/`).
5. **Decisões tomadas, com o motivo:**
   - (a) **Base:**
     - o mata-mata vem da Wikipédia em estoniano (`wiki_et.py`), conferido com a RSSSF;
     - de 1929 a 1998, a matriz da Wikipédia, com a RSSSF como 3ª fonte;
     - desde 1999, o ogol, conferido com a matriz (trava do isr-1) e com as rodadas da RSSSF;
     - 1992 sai das tabelas de resultados da RSSSF (a matriz da Wikipédia tem os códigos trocados).
   - (b) **Autores dos gols:** das rodadas da RSSSF, nos vários formatos (colchetes, "G:", ";" ou " - ", com minuto ou com a quantidade de gols), só quando a conta fecha com o placar.
   - (c) **1993/94:** o Tevalte fica desclassificado, como na tabela oficial, e os jogos dele valem para os adversários. O Kalev Sillamäe tem os W.O.
   - (d) **Play-off do 5º lugar de 2020:** entrou, por ser uma fase entre clubes da liga.
   - (e) **Correções no ogol, com fonte:**
     - jogos copiados de outra rodada (2023, 2026);
     - datas trocadas (2018, 2021);
     - um placar (2000) e um mando (2014);
     - o mesmo Levadia dos dois lados nos clássicos (2001, 2002);
     - W.O. (1999, 2010, 2011, 2014, 2021) e a derrota para os dois (2009);
     - o jogo cancelado pela covid em 2020, fora do pacote.
   - (f) **Não caíram (D-18):**
     - Pärnu JK (1992);
     - Keemik e Vigri (1992/93);
     - TVMK (1993/94);
     - Vall e Tervis (1996/97);
     - Sadam (1998);
     - Lantana e Lelle (1999);
     - Levadia II (2003);
     - Valga (2005);
     - Merkuur (2006);
     - TVMK (2008, sem licença);
     - Tulevik (2010);
     - Viljandi (2012);
     - Pärnu LM (2016);
     - FCI Tallinn e Sillamäe (2017);
     - Tulevik (2021).
   - (g) **Identidade:**
     - de 2001 a 2003, o "FC Levadia Tallinn" é o "Levadia II";
     - o Lelle SK de 1996/97 é o Pärnu Tervis, e o de 1997/98 a 1999 é o FC Lelle;
     - o "Tartu FC Merkuur" fica no Tartu JK Merkuur;
     - o Tartu Kalev, o EsDAG e o DAG ficam juntos ("Tartu DAG"), pelo artigo da Wikipédia em estoniano;
     - os clubes do entreguerras ficam separados dos de hoje;
     - o Flora vira "Flora (Tallinn)".
   - (h) **Artilheiros:** pela RSSSF (esttops.html), de 1992 a 2025.
6. **O que não deu para fazer:**
   - datas de 1929 a 1997/98, fora o mata-mata, o desempate de 1993/94 e parte de 1997/98;
   - o mando de 1992;
   - autores de 1992 a 1996/97, de 2008 a 2021 e de 2023 a 2025;
   - cartões;
   - a data certa de um dos Flora x Paide de 2025.
7. **Onde a revisão deve olhar primeiro:**
   - a junção Tartu Kalev/EsDAG/DAG;
   - os dois Lelle SK;
   - a eliminação dupla de 1924 (a Wikipédia em estoniano conta rodadas onde a RSSSF conta uma final em melhor de três);
   - os W.O. do ogol desde 1999.
8. **Próxima tarefa:** a que o Guilherme indicar para a fila europeia.

## Recado de fim de coleta — geo-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `geo-1`, Campeonato Georgiano, de 1990 a 2026: os 38 títulos "as independent championship" da RSSSF (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026). São eles: 1990; a primavera de transição de 1991; 1991/92 a 2015/16; a temporada curta de transição de 2016; e 2017 a 2026. É a Umaglesi Liga até 2016 e a Erovnuli Liga desde 2017. Entram todas as fases internas: os grupos de 1993/94 e 1999/2000; a 1ª fase e os grupos finais de 2000/01 a 2003/04 e de 2011/12 a 2013/14; o desempate de 2003/04; e, em 2016, a final do título, o playoff de 3º lugar e as barragens entre clubes da 1ª divisão. Ficam de fora a liga da RSS (1927-1989), as barragens com a 2ª divisão, o grupo misto de 2011/12 e 2027.
2. **Commit:** o deste recado ("Coleta Europa: 7 ligas (blr-1, ltu-1, gib-1, and-1, mlt-1, est-1, geo-1)"), junto com as outras seis ligas da coleta em paralelo (3º lote).
3. **Números:** 38 edições, 7.835 jogos (5.410 com data, 5.920 com rodada), 21.836 gols (4.590 com autor), 55 clubes. Foram 108 tabelas conferidas e 8 divergentes; 32 das 38 temporadas fecham inteiras. Nas outras, ou uma das tabelas tem erro de digitação e a outra fecha com os jogos, ou, em 1990 e 1992/93, a matriz não fecha com as duas. Os 38 campeões batem com a lista da RSSSF (Dinamo Tbilisi 19, Torpedo Kutaisi 4, Dinamo Batumi 3, Iberia 1999 3, Metalurgi Rustavi 2, WIT Georgia 2, Zestaponi 2, Dila, Samtredia e Sioni 1). Teste de carga "-> OK".
4. **Pedidos ao banco e ao painel:**
   - carregar `geo-1` (pacote em `data/coleta/geo-1/pacote/`); país: GEO;
   - as chaves de temporada não são únicas pelo ano: "1991" e "1991/92" começam em 1991, e "2015/16" e "2016" acabam em 2016;
   - fases: "Primeira fase" (grupos Leste/Oeste em 1993/94, A/B em 1999/2000, Vermelho/Branco em 2016), "Fase regular", "Grupo do título" e "Grupo de rebaixamento"; de 1999/2000 a 2003/04, a metade dos pontos da 1ª fase vai para `ajuste_pontos`; em 1993/94, a classificação traz os números dos grupos finais (D-74);
   - 2016: "Final" (dois jogos), "Semifinal do 3º lugar", "Disputa do 3º lugar" e "Desempate do rebaixamento", com autores, estádio, público e árbitro; 2003/04: o "Desempate" Sioni 0-2 WIT Georgia;
   - 7 derrotas para os dois (gols vazios, 0-3 para cada um na observação);
   - a varredura acusa "fase fora de ordem" em 2000/01, porque o grupo de rebaixamento começou um dia antes do grupo do título (datas da RSSSF);
   - escudos: os do ogol (calendários em `data/cache/ogol-geo-1/`, desde 2005/06).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** desde 2005/06, o ogol, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF; antes disso, e em 2016, a matriz da Wikipédia;
   - (b) **RSSSF como 3ª fonte:** as rodadas (1995/96 a 2004/05 e 2016) dão a rodada, a data e os autores, e trocam o placar só quando fecham melhor com as tabelas, um jogo por vez e, quando não basta, a fase inteira (os 8 jogos do grupo do título de 2003/04). As matrizes (1990 a 1995/96) são lidas pela coluna, com "3-0*" como jogo não disputado;
   - (c) **mando de 1990 a 1993/94:** 433 jogos aparecem no campo do outro clube na matriz da RSSSF; fica o da Wikipédia (globalsportsarchive), porque as tabelas não decidem;
   - (d) **W.O. duplo:** 0-3 para os dois, com os 3 gols nas tabelas (2000/01, 2002/03, 2004/05, 2009/10); em 1994/95 as tabelas contam a derrota sem os gols;
   - (e) **2016:** o campeão e o vice pela final, o 3º e o 4º pela final do playoff de 3º lugar, os eliminados nas semifinais em 5º e 6º; os outros pela posição no grupo, depois pontos e saldo;
   - (f) **não caíram** (D-18): Liakhvi 1990; Mziuri, Amirani e Kolkheti Khobi 1991/92; Tskhumi 1992/93 (desistências pelas guerras); Shevardeni 1995/96 (fusão no TSU); Merani 2002/03 (virou o FC Tbilisi); FC Tbilisi, Kolkheti Poti e Tskhinvali 2005/06; Torpedo e Chikhura 2006/07 (rebaixados por não juntar o capital); Meskheti 2008/09; Zestaponi 2014/15;
   - (g) **ogol corrigido:** o FC Rustavi de 2018, 2019 e 2026, que vem com o código do Metalurgi; o Merani Martvili de 2011/12 a 2013/14, que vem com o do Merani Tbilisi; 4 mandos; 3 placares e 2 datas; o W.O. duplo de 2009/10; os 7 W.O. do Zestaponi em 2014/15. Tudo com a RSSSF e a matriz como fonte;
   - (h) **identidade** (um clube por artigo da Wikipédia): Iberia Tbilisi com o Dinamo Tbilisi; Gorda/Metalurgi/Olimpi juntos e o FC Rustavi à parte; Saburtalo com o Iberia 1999; os Merani separados ("Merani Tbilisi (2015)" com o ano, porque o nome colide); o TSU Tbilisi com a chave do nome (link vermelho).
6. **O que não deu para fazer:** as datas de 1990 a 1994/95 e de 1997/98, e parte das de 1996/97 e de 1998/99 a 2000/01; os autores dos gols de 2006/07 a 2021 e os cartões, porque a ESPN e o football-data não têm a liga; e o mando de 1990 a 1993/94, sem uma 3ª fonte.
7. **Onde a revisão deve olhar primeiro:** o mando de 1990 a 1993/94; as matrizes de 1990 e 1992/93, que não fecham com as tabelas; a classificação de 2016 abaixo do 6º; a troca do Kakheti x Sioni de 2005/06, só pela RSSSF, contra o ogol e a matriz; e o grupo do título de 2011/12, com as tabelas da Wikipédia erradas.
8. **Próxima tarefa:** as outras ligas do lote 3 (Lituânia, Gibraltar, Andorra, Malta e Estônia), cada uma com o seu agente; depois, a integração dos arquivos comuns pelo agente principal.

## Correção — kvx-1 — 23/12/2026

Para o agente 1 (banco e painel). O `data/coleta/kvx-1/pacote/paises.csv` do commit 611a50a9 trazia a Bósnia (BIH), uma herança do importador da bih-1; o país da liga é o Kosovo (KVX), que ainda não está no banco. O importador foi corrigido (`tab["paises"]` em `coleta/kvx-1/importar.py`) e o pacote foi refeito: só o paises.csv mudou, agora com `KVX,Kosovo,UEFA`. Achado pelo agente da gib-1 na coleta do 3º lote. Commit: o do 3º lote ("Coleta Europa: 7 ligas (blr-1, ltu-1, gib-1, and-1, mlt-1, est-1, geo-1)").

## Recado de fim de coleta — nir-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `nir-1`, Campeonato Norte-Irlandês, de 1890/91 a 2025/26 (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026).
   - Entram as 125 temporadas oficiais da lista da RSSSF (nilchamp.html): 1890/91 a 1914/15, 1919/20 a 1939/40 e 1947/48 a 2025/26.
   - Até 1920/21, a Irish League da ilha inteira, com os clubes de Dublin; depois, a liga da Irlanda do Norte (Irish League, Irish Premier League, IFA Premiership e NIFL Premiership).
   - Ficam de fora as 11 temporadas não oficiais das guerras, as barragens com a 2ª divisão, os play-offs da vaga europeia e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 6 ligas (nir-1, lux-1, mne-1, wal-1, smr-1, urs-1)"), junto com as outras cinco ligas da coleta em paralelo (4º lote).
3. **Números:**
   - 125 edições e 18.005 jogos (6.414 com data, 6.544 com rodada e 3.875 com hora).
   - 61.650 gols, dos quais 6.105 com autor; 47 clubes; 37 cartões.
   - 218 tabelas conferidas e 31 divergentes: 106 das 125 temporadas fecham inteiras.
   - Os 125 campeões batem com a lista da RSSSF (126 títulos com o dividido de 1905/06): Linfield 57, Glentoran 23, Belfast Celtic 14, Crusaders 7...
   - Teste de carga "-> OK" e varreduras sem avisos.
4. **Pedidos ao banco e ao painel:**
   - Carregar `nir-1` (pacote em `data/coleta/nir-1/pacote/`).
   - Países: NIR; IRL para Bohemian, Shelbourne e Tritonville.
   - Bohemian, Shelbourne e Derry City usam as mesmas chaves e os mesmos nomes do irl-1. O teste os contou entre os 47 "clubes novos": conferir que se juntam aos do irl-1 quando os dois estiverem no banco.
   - 1905/06: título dividido (`co_campeao` = Lisburn Distillery).
   - O split (desde 2008/09 e em 2002/03) tem as fases "Fase regular", "Grupo do título" e "Grupo de rebaixamento", com os pontos acumulados; a classificação final é a de 38 jogos.
   - Fase "Desempate": 11 jogos pelo título em 9 temporadas.
   - Escudos: os do ogol (`data/cache/ogol-nir-1/`, desde 2003/04).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol desde 2003/04, conferido com a matriz da Wikipédia (trava do isr-1), com a RSSSF (voto) e com a ESPN. Antes, a matriz, com a rodada e a data da RSSSF desde 1995/96 (`casar_rsssf`).
   - (b) **pontos:** 2 por vitória até 1985/86 e 3 desde 1986/87.
   - (c) **desempates:** pelas fichas da Wikipédia (data, estádio e autores), conferidas com a nilhist. Em 1905/06, o 2º jogo fica 2-2, como na ficha, que cita o Belfast News Letter de 31/05/1906 e os quatro autores; a nilhist dá 3-3.
   - (d) **split:** 2002/03 também, porque teve o mesmo formato (33 + 5 rodadas). Os jogos entre seções diferentes, ou além dos 5 de cada clube, são os play-offs da vaga europeia e saem.
   - (e) **2019/20:** interrompida na 31ª rodada; o Linfield foi campeão pela média, e o rebaixamento do Institute valeu.
   - (f) **não caíram (D-18):** quem saiu até 1993/94 (os clubes eram eleitos). Em 2007/08: Larne (não se candidatou), Portadown (perdeu o prazo) e Donegal Celtic (13º na lista de entrada). Armagh City e Limavady United, os dois últimos e sem a licença, ficam como rebaixados.
   - (g) **correções** (cada uma com a fonte no importador):
     - na matriz: os rótulos trocados de 1914/15 e 1967/68, o Portadown de 1950/51 e o Ballymena de 1928/29 a 1933/34;
     - no ogol: 9 jogos com data, placar ou mando copiados de outro jogo e um repetido de 2010/11 fora;
     - os W.O. de 2016/17 e a derrota para os dois de 2014/15, que entra com os 3 gols contra.
   - (h) **identidade:**
     - Belfast Celtic (o "Celtic FC" da RSSSF) e Lisburn Distillery.
     - Newry City (1923) e Newry City separados; Ballymena e Ballymena United também.
     - "YMCA (Belfast)", "Royal Scots (Belfast)" e "King's Own Scottish Borderers (Belfast)", porque os nomes já existem no irl-1 e no hkg-1.
     - Os regimentos britânicos com o país NIR, a cidade Belfast e uma nota.
   - (i) **hora:** só a do ogol; a da ESPN não entra, para não misturar fusos.
6. **O que não deu para fazer:**
   - Datas de 1890/91 a 1995/96.
   - Autores dos gols fora de 2004/05, de 2008/09 a 2015/16 e de 2020/21.
   - Um jogo do split de 2010/11 sem data.
7. **Onde a revisão deve olhar primeiro:**
   - As 13 temporadas antigas em que a matriz não fecha.
   - Os descontos de pontos de 1983/84 (Larne) e 1993/94 (Omagh Town): a Wikipédia desconta e a RSSSF não.
   - O 2-2 x 3-3 de 1905/06.
   - Os não rebaixados de 2007/08.
   - As correções do ogol de 2016/17 e de 2025/26.
8. **Próxima tarefa:** as outras ligas do lote 4, sem campeonato novo antes da ordem do Guilherme.

## Recado de fim de coleta — lux-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `lux-1`, Campeonato Luxemburguês, de 1909/10 a 2025/26 (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026).
   - É a 1ª divisão do país: Championnat, Première Division, Division d'Honneur e Division Nationale (BGL Ligue desde 2007/08).
   - Entram os 111 títulos da RSSSF (luxchamp.html), cada um com todas as fases:
     - as 5 séries e o mata-mata do título de 1914/15;
     - a Coupe de la Libération de 1944/45;
     - a fase final e o rebaixamento de 1987/88 a 1993/94 e de 1999/2000 a 2005/06;
     - os desempates entre clubes da 1ª divisão.
   - Ficam de fora:
     - 1912/13 e 1940/41 a 1943/44, não disputados (a Gauliga Moselland também);
     - 2019/20, abandonada;
     - as barragens com a 2ª divisão;
     - 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 6 ligas (nir-1, lux-1, mne-1, wal-1, smr-1, urs-1)"), junto com as outras cinco ligas da coleta em paralelo (4º lote).
3. **Números:**
   - 111 edições e 13.757 jogos: 5.100 com data e 5.546 com rodada.
   - 48.323 gols, 2.720 com autor (de 2004/05 a 2009/10). 64 clubes.
   - 278 tabelas conferidas e 18 divergentes; 95 das 109 temporadas com tabela conferida fecham inteiras.
   - Os 30 jogos das chaves da Wikipédia são iguais aos do pacote.
   - Os 111 campeões batem com a RSSSF: Jeunesse Esch 28, F91 Dudelange 16, Spora 11, Stade Dudelange 10, Fola 8, Red Boys, Union e Avenir 6, US Hollerich 5, Progrès e Aris 3, Sporting Club e Differdange 03 2, e Racing Club, Schifflange 95, Grevenmacher, Swift e Atert Bissen 1.
   - Teste de carga "-> OK".
   - As varreduras dão 6 avisos, todos explicados: a 1909/10, que só tem a tabela, e de 1987/88 a 1991/92 os clubes da 2ª divisão nos grupos de rebaixamento.
4. **Pedidos ao banco e ao painel:**
   - carregar `lux-1` (pacote em `data/coleta/lux-1/pacote/`); país LUX;
   - de 1987/88 a 1993/94 e de 1999/2000 a 2005/06, as fases são "Primeira fase", "Grupo do título" e "Grupo de rebaixamento" (grupos A e B);
   - de 1987/88 a 1993/94, a classificação traz os pontos oficiais do grupo do título (a metade da 1ª fase mais os da fase final). Com meio ponto, `pontos` e `ajuste_pontos` ficam vazios, com o valor na observação (20 linhas);
   - nesses anos, os clubes da 2ª divisão jogam nos grupos de rebaixamento, mas não estão na classificação;
   - 1914/15 tem as fases "Primeira fase" (grupos A a E), "Jogos do título" e "Final"; 1944/45 tem "Qualificação", "Quartas de final", "Semifinal" e "Final". As duas têm a classificação de copa (D-02);
   - a 1916/17 tem uma derrota para os dois, com os gols vazios;
   - a hora é a do ogol, sem converter o fuso;
   - escudos: os do ogol (calendários em `data/cache/ogol-lux-1/`, desde 2006/07).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** de 1910/11 a 1998/99, a matriz da RSSSF, conferida com a da Wikipédia. Nas 153 diferenças fica a base, que fecha com as tabelas. Depois, a matriz da Wikipédia com as rodadas da RSSSF e o ogol (26 trocas de placar pelas tabelas);
   - (b) **W.O.:** pelas notas da RSSSF (`AWD`), com os gols de campo que as tabelas contam. O "0a3" é o placar dado. Em 2010/11, F91 x Käerjéng, fica o placar dado pela federação;
   - (c) **anulados:** o Jeunesse Echternach (1910/11), o SC Differdange (1911/12), o Stade Dudelange e o S.Vg. Esch (1913/14) e os jogos do Sporting no mata-mata de 1914/15. Neste último caso, o título fica com o US Hollerich, como na RSSSF; a Wikipédia dá o Sporting;
   - (d) **rótulos da matriz da RSSSF corrigidos:** 1946/47 (US Dudelange e Progrès), 1996/97 (Aris e Avenir) e a fase final de 1993/94;
   - (e) **1924/25:** o Spora é campeão pela federação (o livro dá 20 pontos ao Stade), como na RSSSF e na Wikipédia;
   - (f) **rebaixamento:**
     - até 1914/15, sem queda em campo;
     - o Alliance Dudelange de 1959/60 não caiu (punição disciplinar, D-18);
     - o Aris de 1987/88 caiu na redução para 10 clubes;
   - (g) **ogol corrigido:** 2 duplicatas fora (a 22ª rodada de 2024/25 e a 20ª de 2025/26). A data de 29/04/2001 da RSSSF (Rodange x Rumelange) foi tirada;
   - (h) **identidade:**
     - as junções da Wikipédia: AS Differdange no Differdange 03, The National no Schifflange 95, Olympique Eischen no Alliance Äischdall, RM Hamm Benfica no Luxembourg City;
     - a exceção aprovada: o Alliance e o US Dudelange, e o Chiers e o Racing Rodange, separados pelo nome;
     - o Sporting Mertzig tem chave própria;
     - os antecessores ficam separados;
   - (i) **artilheiros:** pela RSSSF (luxtops.html, desde 1987/88).
6. **O que não deu para fazer:**
   - as datas de 1916/17 a 1995/96 e parte das de 1996/97 a 2005/06;
   - os autores dos gols fora de 2004/05 a 2009/10, e os cartões;
   - os jogos dos grupos de rebaixamento de 1992/93 e 1993/94 e das séries de 1944/45;
   - o meio ponto, que o banco não guarda.
7. **Onde a revisão deve olhar primeiro:**
   - 1921/22 (a matriz a 2 gols das tabelas);
   - 1924/25 (o campeão pela federação);
   - 1914/15 (o protesto);
   - os grupos com a 2ª divisão de 1987/88 a 1993/94;
   - 1910/11 a 1915/16, onde a Wikipédia copia o fussball-lux e diverge da RSSSF.
8. **Próxima tarefa:** as outras ligas do lote 4, com o agente principal juntando os arquivos comuns.

## Recado de fim de coleta — mne-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `mne-1`, Campeonato Montenegrino, de 2006/07 a 2025/26: a Prva CFL de Montenegro independente (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026).
   - Entram os 20 títulos "since independence" da lista de campeões da RSSSF (montegchamp.html), todos com jogos.
   - Ficam de fora: as ligas regionais e da república na Iugoslávia (1922-1940 e 1946-2005/06), a fase na Sérvia e Montenegro (1992/93 a 2005/06, já no `srb-1`), as barragens com a 2ª divisão e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 6 ligas (nir-1, lux-1, mne-1, wal-1, smr-1, urs-1)"), junto com as outras cinco ligas da coleta em paralelo (4º lote).
3. **Números:**
   - 20 edições e 3.773 jogos, todos com data e rodada (3.196 com hora).
   - 8.821 gols, dos quais 416 com autor; 23 clubes.
   - 35 tabelas conferidas e 5 divergentes: 16 das 20 temporadas fecham inteiras.
   - Os 20 campeões batem com a lista da RSSSF: Budućnost 7, Sutjeska 6, Mogren 2, Rudar 2, Dečić, OFK Titograd (Mladost Podgorica) e Zeta 1.
   - Teste de carga "-> OK", com 23 clubes novos (o `srb-1` e o `yug-1` ainda não estão no banco).
   - As varreduras saíram limpas.
4. **Pedidos ao banco e ao painel:**
   - Carregar `mne-1` (pacote em `data/coleta/mne-1/pacote/`); o único país é MNE.
   - Budućnost Podgorica, Sutjeska Nikšić, Zeta, Mogren, Kom, Rudar Pljevlja e Jedinstvo Bijelo Polje têm as mesmas chaves do `srb-1` (Budućnost e Sutjeska também as do `yug-1`). Ao carregar as três ligas, o histórico do clube se junta.
   - 2019/20 tem 155 jogos (31 rodadas de 36): foi abandonada pela covid, com campeão e rebaixados.
   - O OFK Titograd tem o nome da época "Mladost Podgorica" de 2006/07 a 2017/18 (`epoca:` no `nomes_fonte`); foi campeão em 2015/16 com esse nome.
   - Escudos: os do ogol (calendários em `data/cache/ogol-mne-1/`).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** o ogol em todas as temporadas, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF.
   - (b) **voto da RSSSF:** conta só o jogo da mesma rodada. Na liga de três turnos, o par tem dois jogos com o mesmo mando, e o placar do outro jogo não é voto.
   - (c) **W.O.:** 11 jogos marcados "awd". Dez vêm das rodadas da RSSSF, com o motivo e o placar de campo: Zeta x Budućnost (2006/07), Mornar x Kom (2009/10), Mogren x Mladost (2012/13), Budućnost x Dečić (2024/25, 0-0 no ogol, fica 0-3) e outros. Um vem da nota da matriz (Budućnost x Lovćen, 2011/12).
   - (d) **pontos:** o Zeta fica com 78 em 2006/07, com 1 a menos pelo W.O. (RSSSF; a Wikipédia dá 79). Berane -1 (2011/12), Mogren -1 (2012/13) e as outras punições vêm das tabelas da Wikipédia.
   - (e) **2019/20:** o Budućnost é campeão pela tabela do abandono. Caíram o Grbalj (último) e o Kom (barragem), pela RSSSF e pela Wikipédia. Os 25 jogos "ANU" do ogol ficam fora.
   - (f) **não caiu** (D-18): o Čelik em 2013/14, que desistiu antes de 2014/15 (o Mornar ficou com a vaga).
   - (g) **ogol corrigido:**
     - o Kom x Petrovac de 2007/08: o 3-0 foi revogado, e o jogo foi disputado em 28/11/2007 (1-0);
     - os 2 "SUSP" de 2017/18, com o placar da RSSSF e da matriz;
     - a data do Sutjeska x OFK Titograd de 2018/19;
     - 2 jogos repetidos de 2025/26, que saíram;
     - as barragens ("POff"/"POut"), fora.
   - (h) **identidade:**
     - os três Mladost de Podgorica separados pelo código do ogol (OFK Titograd 8804, FK Podgorica 105528, Mladost Donja Gorica 246190);
     - "OFK Titograd" fica com a sigla, como o OFK Beograd;
     - "Arsenal Tivat" (o Arsenal é o inglês).
   - (i) **artilheiros:** pela Wikipédia, conferidos com a RSSSF (montegtops.html). Em 2012/13 sai o Korać, que só a ficha do artigo dá empatado.
6. **O que não deu para fazer:**
   - Autores dos gols e cartões fora de 2006/07 e da 1ª rodada de 2007/08 (só a RSSSF os tem).
   - Hora em 2006/07 e em parte de 2007/08 a 2012/13.
   - Rodadas da RSSSF de 2011/12 e 2025/26: ela só tem a tabela.
7. **Onde a revisão deve olhar primeiro:**
   - 2008/09: as duas tabelas discordam entre si, e ficaram os placares do ogol.
   - As 3 temporadas com uma tabela divergente: 2006/07, 2012/13 e 2024/25.
   - A chave "OFK Titograd".
   - O Korać de 2023/24: 16 gols na Wikipédia e 18 na RSSSF (ficou a Wikipédia).
8. **Próxima tarefa:** a próxima liga do lote 4, quando o Guilherme mandar.

## Recado de fim de coleta — wal-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `wal-1`, Campeonato Galês, de 1992/93 a 2025/26: League of Wales (até 2001/02), Welsh Premier League (2002/03 a 2018/19) e Cymru Premier (desde 2019/20). Escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026.
   - Entram os 34 títulos da RSSSF (walchamp.html). Até 2009/10, turno e returno; desde 2010/11, a fase regular e o split (grupo do título e grupo de rebaixamento, com os pontos acumulados).
   - Ficam de fora os play-offs de vaga europeia, as barragens e promoções com a 2ª divisão, as ligas regionais de antes de 1992 e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 6 ligas (nir-1, lux-1, mne-1, wal-1, smr-1, urs-1)"), junto com as outras cinco ligas da coleta em paralelo (4º lote).
3. **Números:**
   - 34 edições e 8.963 jogos: 7.327 com data, 6.923 com rodada e 386 com público (1995/96).
   - 28.192 gols, 11.603 com autor (3.248 da RSSSF e 8.355 da ESPN). 44 clubes.
   - 105 tabelas conferidas e 13 divergentes; 24 das 34 temporadas fecham inteiras. Nas outras, a outra tabela fecha com os jogos, menos em 1999/00, que está explicada.
   - Os 34 campeões batem com a RSSSF: The New Saints 18, Barry Town 7, Bangor City 3, Connah's Quay 2, Rhyl 2, Cwmbran 1 e Llanelli 1.
   - Teste de carga "-> OK"; as varreduras não acusam nada.
4. **Pedidos ao banco e ao painel:**
   - carregar `wal-1` (pacote em `data/coleta/wal-1/pacote/`); país WAL;
   - desde 2010/11, as fases "Primeira fase", "Grupo do título" e "Grupo de rebaixamento"; os grupos levam os jogos e os pontos da fase regular;
   - 2019/20 é INTERROMPIDA: a ordem é pela média de pontos por jogo (vai na observação da linha), há jogos a menos, e o campeão foi declarado;
   - a hora é a do ogol, sem converter o fuso, como nas outras ligas;
   - escudos: os do ogol (calendários em `data/cache/ogol-wal-1/`).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:** a matriz da Wikipédia. O ogol (1993/94 e desde 1999/00) e a RSSSF (as rodadas desde 1998/99, os jogos por data de 1995/96 e a matriz de 1997/98) entram casados par a par. O placar que fecha melhor com as tabelas fica (19 trocas);
   - (b) **mando:** o da matriz só muda quando o ogol e a RSSSF concordam com a outra casa (5 jogos). Com uma fonte só contra, fica o da matriz, com a observação;
   - (c) **split:** a tabela da Wikipédia é a da temporada inteira, e os 6 primeiros formam o grupo do título. Em 2024/25 e 2025/26 ela vem em três tabelas, e o ogol de 2025/26 numera o split de 1 a 10 (o importador separa pela data);
   - (d) **2019/20:** os jogos do split vêm da RSSSF, com a data do ogol; os 3 não disputados saem. A classificação é pela média de pontos, com o Connah's Quay campeão e Carmarthen e Airbus rebaixados;
   - (e) **punições:** as da Wikipédia, conferidas com a RSSSF: 1992/93 Mold -3; 1999/00 Inter Cardiff -1 e Conwy -3; 2004/05 Afan Lido -3; 2005/06 Cwmbran -13, Newtown -5 e Grange Quins -1; 2006/07 Porthmadog -3; 2008/09 Caernarfon -3; 2011/12 Newtown -3 e Aberystwyth -1; 2012/13 Connah's Quay -1; 2013/14 Aberystwyth -3 e Airbus -1; 2018/19 Carmarthen -3; 2021/22 Connah's Quay -18; 2022/23 Airbus -6 e Penybont -6; 2023/24 Pontypridd -9, Penybont -6 e Cardiff Met -3;
   - (f) **não caíram** (D-18): Ton Pentre 1996/97 (desistiu), Ebbw Vale 1997/98 (excluído e fechado), Inter Cardiff 1999/00 e Oswestry Town 2002/03 (fusões), e Rhyl 2009/10, Neath 2011/12, Port Talbot 2015/16 e Bangor City 2017/18 (sem a licença). O Cefn Druids de 2004/05 e os outros que escaparam ficam só com a observação;
   - (g) **correções com fonte:** dois jogos da RSSSF (2003/04 e 2005/06); um jogo repetido do ogol (2016/17); uma data do ogol tirada (2000/01); 7 datas da RSSSF onde o ogol repete a de outra rodada;
   - (h) **identidade:** TNS, Llansantffraid e Total Network Solutions são um clube só (The New Saints). Barry Town fica no Barry Town United, Llanelli no Llanelli Town e Conwy United no Conwy Borough. O Inter Cardiff (1990-2000) fica separado do Cardiff Met (UWIC Inter Cardiff desde 2000/01); a Wikipédia liga o Inter Cardiff de três temporadas ao UWIC, e isso foi corrigido. O Briton Ferry Athletic fica separado do Briton Ferry Llansawel. Não há nome repetido com outros países;
   - (i) **autores:** pela RSSSF e pela ESPN (2010/11 a 2024/25), só nos jogos em que os gols fecham com o placar.
6. **O que não deu para fazer:**
   - datas de 1992/93, 1994/95, 1996/97 e 1997/98;
   - rodadas antes de 1998/99, fora 1993/94;
   - autores dos gols de 2025/26 e de boa parte de antes de 2010/11;
   - cartões, artilheiros, estádio e árbitro.
7. **Onde a revisão deve olhar primeiro:**
   - 1998/99 (12 placares do Caersws trocados pela RSSSF);
   - 1999/00 (as tabelas do Rhayader e do Conwy);
   - o país do The New Saints e do Oswestry Town (WAL, com sede em Oswestry, na Inglaterra);
   - 2025/26 (a data só do ogol, com o split separado pela data);
   - a regra do mando (diferente da do mlt-1).
8. **Próxima tarefa:** as outras ligas do lote 4, com o agente principal juntando os arquivos comuns.

## Recado de fim de coleta — smr-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `smr-1`, Campeonato Samarinês, de 1985/86 a 2025/26: os 41 títulos da lista de campeões da RSSSF (sanmchamp.html; opção A e identidade 1, aprovadas pelo Guilherme em 23/12/2026). Cada temporada entra com as fases que decidem o título:
   - a liga única em 1985/86 e desde 2022/23 (o campeão é o 1º);
   - a Serie A1 e o play-off do título de 1986/87 a 1995/96, com os clubes da Serie A2 que o jogaram;
   - os dois grupos e o play-off em eliminação dupla de 1996/97 a 2017/18;
   - as três fases em 2018/19 e 2019/20 (2019/20 interrompida pela covid-19);
   - a liga e o play-off em 2020/21 e 2021/22.
   Ficam de fora a tabela da Serie A2, o play-off do 2º lugar e da vaga europeia de 2022/23 a 2025/26 (como no mlt-1) e 2026/27.
2. **Commit:** o deste recado ("Coleta Europa: 6 ligas (nir-1, lux-1, mne-1, wal-1, smr-1, urs-1)"), junto com as outras cinco ligas da coleta em paralelo (4º lote).
3. **Números:**
   - 41 edições e 6.074 jogos (5.721 da fase de liga e 353 do play-off); 4.559 com data, 1.720 com hora e 5.030 com rodada.
   - 17.878 gols, 645 com o autor (RSSSF, 499 de 2004/05).
   - 19 clubes.
   - Tabelas: 132 comparadas com os jogos, 123 batem e 9 divergem. Fecham inteiras 33 das 38 temporadas com jogos na fase de liga. As 5 que não fecham são 1985/86, 1986/87 e 1992/93 (só a matriz da Wikipédia, que não fecha com as duas tabelas, iguais entre si) e 1998/99 e 2007/08 (erro de digitação numa das tabelas; a outra fecha).
   - Os 41 campeões batem com a lista da RSSSF: Tre Fiori 9, La Fiorita 6, Tre Penne 5, Folgore Falciano 5, Domagnano 4, Faetano 3, Murata 3, Virtus 2; Libertas, Cosmos, Pennarossa e Montevito/Fiorentino 1 cada. Os vices batem em 38 de 40 (veja o item 5h).
   - Teste de carga "-> OK". As varreduras dão só 3 avisos "na classificação sem jogar" (veja o item 4). O datas_repetidas não dá nenhum.
4. **Pedidos ao banco e ao painel:**
   - Carregar `smr-1`; o pacote está em `data/coleta/smr-1/pacote/`. País SMR, só ele.
   - Nomes de exibição "Aurora (San Marino)" e "Cosmos (San Marino)", porque o bol-1 e o pan-1 já têm "Aurora" e "Cosmos".
   - Fases:
     - "Liga" e "Fase regular";
     - "Fase de grupos", com os grupos A e B; os jogos entre grupos ficam sem grupo e contam na tabela dos dois;
     - "Primeira fase" (grupos A e B) e "Segunda fase" (grupos Q1 e Q2), em 2018/19 e 2019/20;
     - no play-off: "Eliminatória" (a eliminação dupla, com a rodada), "Fase preliminar", "Quartas de final", "Semifinal", os jogos do 5º ao 8º lugar de 2018/19, "Disputa do 3º lugar" e "Final".
   - 1987/88, 1988/89 e 1989/90 só têm a tabela da fase de liga e os jogos do play-off. A varredura acusa "na classificação sem jogar" nessas três, como esperado.
   - De 1987/88 a 1995/96, a classificação traz os clubes da Serie A2 que jogaram o play-off, com uma observação. O vice de 1987/88 (Virtus) é um deles.
   - 2019/20 não tem vice.
   - Escudos: os do ogol, em `data/cache/ogol-smr-1/` (2008/09, 2012/13 e desde 2018/19).
5. **Decisões tomadas, com o motivo:**
   - (a) **Base:** em cada fase de liga, a fonte completa que fecha melhor com as tabelas publicadas; no empate, a RSSSF, depois o ogol, depois a matriz. Fica assim: a RSSSF em quase todas as fases desde 1995/96; a matriz de 1985/86 a 1994/95 e em 2010/11 e 2011/12; o ogol em 2025/26. As outras fontes dão a data, a hora e a rodada. Um placar de outra fonte só fica se fecha melhor com as tabelas, com a trava do isr-1.
   - (b) **Pares repetidos na RSSSF:** quando a RSSSF dá o mesmo par duas vezes com o mesmo mando, fica o mando da matriz (8 jogos de 1996/97 a 2006/07). Em 2008/09 (Cosmos x Cailungo) e 2012/13 (Tre Penne x San Giovanni) ficam os dois jogos, porque o ogol também os repete.
   - (c) **Números publicados:** em 1985/86, 1986/87 e 1992/93, a classificação final fica com os números da tabela publicada (a observação vai na linha), porque a matriz não fecha com as tabelas e não há 3ª fonte.
   - (d) **Ordem dos empatados:** fica a da Wikipédia, ou a da RSSSF quando ela mostra o confronto direto e a Wikipédia não o segue (2014/15 grupo A, 2018/19 grupo Q1, 2020/21).
   - (e) **Play-off:** vem da RSSSF, conferido com a Wikipédia e o ogol. O ogol só casa pelo mesmo placar; em 2021/22, as duas semifinais dele caem no mesmo dia, e fica a data da RSSSF. Em 2020/21 e 2021/22, o empate em jogo único classifica o mais bem colocado na liga (observação no jogo).
   - (f) **Classificação (D-02):** os clubes do play-off pela fase alcançada, depois a última fase de liga. Os números somam todos os jogos.
   - (g) **2019/20:** INTERROMPIDA e CAMPEAO_DECLARADO: o Tre Fiori, 1º do grupo 1 da 2ª fase. Os 38 jogos "ANU" e "ADI" do ogol ficam fora.
   - (h) **Vice de 2022/23 e 2023/24:** o 2º da liga. A RSSSF dá o vencedor do play-off do 2º lugar, que está fora do escopo.
   - (i) **Identidade:**
     - o Montevito é o FC Fiorentino (redirecionamento);
     - Juvenes e Dogana ficam separados até a fusão de 2000 (exceção aprovada), e a fusão não é queda (NAO_REBAIXADOS);
     - o San Marino Academy U-22 tem chave própria.
   - (j) **Pontos e rebaixamento:** 2 pontos por vitória até 1994/95 e 3 desde 1995/96. Rebaixado é quem não está na Serie A1 seguinte (até 1994/95); desde 1996/97 não há rebaixamento.
6. **O que não deu para fazer:**
   - datas de 1985/86 a 1997/98 e de 2010/11 e 2011/12;
   - a hora fora dos anos do ogol;
   - os jogos da fase de liga de 1987/88 a 1989/90;
   - autores dos gols fora de 2004/05 e de alguns jogos; cartões e artilheiros.
7. **Onde a revisão deve olhar primeiro:**
   - a matriz de 1985/86, 1986/87 e 1992/93, e as tabelas de 1986/87 a 1992/93, que não fecham nos gols;
   - os mandos dos pares repetidos da RSSSF;
   - a matriz de 2007/08 (121 placares diferentes da RSSSF);
   - o mando de 5 jogos da 1ª rodada de 1985/86;
   - as semifinais de 2021/22;
   - os pênaltis da final de 1987/88 (3-2 na página da temporada, 6-5 na lista de campeões);
   - os clubes da Serie A2 na classificação de 1987/88 a 1995/96.
8. **Próxima tarefa:** as outras ligas do 4º lote (Irlanda do Norte, Luxemburgo, Montenegro, País de Gales e URSS), com o escopo já aprovado.

## Recado de fim de coleta — urs-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **Competição:** `urs-1`, Campeonato Soviético, de 1936 a 1991 (escopo A e identidade 1, aprovados pelo Guilherme em 23/12/2026).
   - Entram os 54 títulos "National First Division" da lista de campeões da RSSSF.
   - São duas edições em 1936 e duas em 1976: "1936 primavera", "1936 outono", "1976 primavera" e "1976 outono".
   - Cada edição tem todas as fases da 1ª divisão: as duas fases de 1960, 1961, 1962 e 1969, os desempates pelo título de 1964 e 1970 e o desempate de permanência de 1964 (Torpedo Kutaisi x Volga Gorky), estes três na fase "Desempate".
   - Ficam de fora:
     - o 1941 (abandonado) e 1942 a 1944 (não jogados);
     - os torneios de seleções de 1922 a 1935;
     - as barragens com a 1ª Liga, as divisões de baixo e a Copa.
2. **Commit:** o deste recado ("Coleta Europa: 6 ligas (nir-1, lux-1, mne-1, wal-1, smr-1, urs-1)"), junto com as outras cinco ligas da coleta em paralelo (4º lote).
3. **Números:**
   - 54 edições e 12.296 jogos, todos com data: 12.292 com rodada, 5.333 com hora e 9.498 com público.
   - 31.307 gols, dos quais 31.249 com autor.
   - 64 clubes: 24 novos e 40 com a chave de outros cadastros.
   - 132 tabelas conferidas e 4 divergentes. 50 das 54 temporadas fecham inteiras. Nas outras 4 (1938, 1960, 1983 e 1985), uma das tabelas tem erro e a outra fecha com os jogos.
   - Os 54 campeões batem com a RSSSF: Dynamo Kyiv 13, Spartak 12, Dynamo Moscow 11, CSKA 7, Torpedo 3, Dinamo Tbilisi 2, Dnipro 2, e Ararat, Dinamo Minsk, Zorya e Zenit 1 cada.
   - Teste de carga "-> OK". As varreduras dão só "jogou e não está na classificação" para os dois desistentes com jogos anulados (Lokomotiv Tbilisi 1940 e Žalgiris 1990).
4. **Pedidos ao banco e ao painel:**
   - carregar `urs-1` (pacote em `data/coleta/urs-1/pacote/`):
     - a competição tem o país URS;
     - os clubes ficam com o país de hoje: RUS, UKR, GEO, BLR, ARM, AZE, KAZ, UZB, TJK, MDA, LTU, LVA e EST;
   - chaves iguais às da rus-1, ukr-1, geo-1, blr-1, arm-1, aze-1, kaz-1, mda-1, ltu-1, lva-1, est-1, uzb-1 e tjk-1. O histórico do clube junta a liga soviética com a do país;
   - 1960, 1961, 1962 e 1969:
     - fases "Primeira fase" (grupos "1" e "2") e "Segunda fase" (grupos "1º ao 6º"...);
     - a classificação final segue os grupos de colocação, com os números da 2ª fase como as tabelas os contam;
   - "Desempate" em 1964 (dois jogos) e 1970 (o 0-0 e o jogo extra): o painel os tira da tabela;
   - 1973: pontos_empate 0 e o ponto dos pênaltis em `ajuste_pontos`;
   - 1978 a 1988: o limite de empates em `ajuste_pontos` negativo;
   - escudos: os do ogol (calendários em `data/cache/ogol-urs-1/`, de 1970 a 1991).
5. **Decisões tomadas, com o motivo:**
   - (a) **base:**
     - a RSSSF jogo a jogo, conferida com a matriz e a tabela da Wikipédia (trava do isr-1);
     - o ogol como 3ª fonte de 1970 a 1991: dele vêm a hora, como ele dá, e o código do jogo. Ele confirma a RSSSF em quase todas as diferenças com a matriz.
   - (b) **fora de campo:**
     - os "Awarded" da RSSSF (1938, 1947, 1961), o "–:+" da matriz em 1960 e os "+:-" de 1940 e 1976 ficam como W.O. sem gols, como as tabelas soviéticas os contam;
     - n/p: os 20 jogos do Lokomotiv Tbilisi em 1940 e o do Žalgiris em 1990 (este pelo ogol e pela nota da Wikipédia);
     - os jogos do CDSA (1952) e do MVO (1953) não estão nas fontes.
   - (c) **mando e placar:**
     - 5 jogos com o mando da matriz, porque a RSSSF repete o mando do par (1939, 1940, 1953, 1965 e 1972);
     - 2 placares da matriz (1984 e 1985), confirmados pelo ogol.
   - (d) **duas fases:** os jogos levados da 1ª fase pela regra que reproduz o número de jogos das tabelas:
     - nenhum em 1960;
     - todos em 1961 e no grupo do 15º ao 20º de 1969;
     - os jogos entre os clubes do grupo em 1962 e no grupo do 1º ao 14º de 1969.
   - (e) **não caíram (D-18):**
     - Dinamo Tbilisi 1989 e Žalgiris 1990: saíram para as ligas nacionais;
     - Admiralteyets 1961: dissolvido;
     - CDKA 1936 outono: voltou ao Grupo A em 1937.
     - Em 1940, os rebaixados saem pela marca da RSSSF, porque 1941 a 1944 ficam fora. Em 1991 ninguém caiu, porque as tabelas não marcam rebaixados.
   - (f) **identidade** (um clube por artigo da Wikipédia):
     - CDKA, CDSA, CSK MO e CSKA são um clube;
     - Stalinets e Zenit Leningrad são o Zenit; em 1938, quando os dois jogaram, o "Zenit Leningrad" fica à parte;
     - Krasnaya Zarya e Elektrik formam o Elektrosila, à parte do Zenit;
     - os links vermelhos ficam pelo nome do link (Admiralteyets, Trudovyye Rezervy, Krylia Sovetov Moscow...);
     - o MVO fica como "MVO Moscow";
     - o Pamir fica com a chave "Pamir Dushanbe" do tjk-1;
     - o Tavriya fica com UKR.
   - (g) **critério de desempate:** o que reproduz a ordem publicada (média de gols, saldo, vitórias ou confronto direto). A ordem final é sempre a publicada.
6. **O que não deu para fazer:**
   - hora antes de 1970, no outono de 1976 e em 1991;
   - público de 1949 a 1962 (a RSSSF não dá);
   - cartões e árbitros;
   - os jogos anulados do CDSA (1952) e do MVO (1953).
7. **Onde a revisão deve olhar primeiro:**
   - a matriz da Wikipédia de 1980 (91 placares diferentes da RSSSF e do ogol);
   - a tabela da RSSSF de 1960 (conta como empate o CSKA x Dinamo Kiev que a Wikipédia dá ao Dinamo);
   - os dois Zenit de 1938;
   - a chave do Pamir (o link vai ao CSKA Pamir);
   - as datas do ogol de 1991 (15 diferentes da RSSSF, jogos adiados).
8. **Próxima tarefa:** as outras ligas do lote, com o escopo para o Guilherme antes.

## Correção — mkd-1 — 23/12/2026

Para o agente 1 (banco e painel). A observação de 2009/10 em `data/coleta/mkd-1/pacote/edicoes.csv` (commit 611a50a9) dizia "pontos oficiais da RSSSF e do magyarfutball", um texto herdado do importador do hun-1; o magyarfutball não é fonte da Macedônia do Norte. O texto passou a "pontos oficiais" (`coleta/mkd-1/importar.py`) e o pacote foi refeito: só o edicoes.csv mudou. Achado pelo agente do mne-1 na coleta do 4º lote. Commit: o do 4º lote ("Coleta Europa: 6 ligas (nir-1, lux-1, mne-1, wal-1, smr-1, urs-1)").

## Correções — lux-1 e gib-1 — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Decisões do Guilherme de 24/12/2026, aplicadas nos importadores e nos pacotes:

1. **lux-1:** de 1987/88 a 1993/94, os grupos de rebaixamento da 2ª fase, que misturavam clubes da 1ª e da 2ª divisão, saíram do pacote, como as barragens com a 2ª divisão (o mesmo que o geo-1 fez com o grupo misto de 2011/12). Ficam a 1ª fase e o grupo do título. Os clubes da 1ª divisão de fora do grupo do título ficam na classificação com os números só da 1ª fase, com uma observação. Saíram 252 jogos e 2 clubes que só jogaram esses grupos (CS Hollerich e CS Sanem); a varredura não dá mais "jogou e não está na classificação". O pacote tem agora 13.505 jogos e 62 clubes.
2. **gib-1:** o St Joseph's passa a se chamar "St Joseph's (Gibraltar)" na exibição, porque o "St. Joseph's" do hkg-1 só difere pelo ponto. A chave do cadastro não muda; o nome muda em todos os arquivos do pacote.

Os dois passaram no teste de carga, e o importador dá o mesmo pacote em duas execuções. Commit: o destas correções.

## Pendências da Europa, etapa 1 — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. O levantamento completo está em `docs/coleta/pendencias-europa.md`. Nesta etapa, sem decisão de conteúdo:

1. **"1 ponto a menos":** a tradução das notas de punição fazia "1 pontos a menos"; corrigida no `notas_wiki.py`. Pacotes refeitos: alb-1, cyp-1, gre-1, isr-1, ita-1, mda-1, mne-1 e svn-1 (no gre-1 e no ita-1 também os nomes de jogadores do conserto de 16/12, que ainda não estavam nesses pacotes).
2. **bul-1:** os clubes de Skopje passam a usar as chaves do yug-1 e do mkd-1: "Vardar Skopje" -> "Vardar" e "Makedonia Skopje" -> "Gragjanski Skopje" (os mesmos artigos da Wikipédia). Os jogos, os gols e os clubes são os mesmos; os ids dos jogos foram renumerados e a ordem de empatados do mata-mata de 1940/41 mudou.
3. **clubes_yug.py:** o padrão do Trepča apontava para uma chave que não existe; corrigido, sem mudança nos pacotes.
4. **Fichas (`coleta/comum-europa/documentacao/`):** a seção falsa "Rebaixamentos fora de campo" (uma regex com o nome de um dicionário) saiu de 27 fichas.

Os pacotes refeitos passaram no teste de carga e pedem recarga se já estiverem no banco. Commit: o desta etapa.

## Pendências da Europa, decisões aplicadas — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. O Guilherme aprovou em 24/12/2026 as recomendações do `docs/coleta/pendencias-europa.md` (seções 2 e 3). Aplicadas nos importadores e nos pacotes:

1. **mlt-1 (PE-T2, uma regra só para o mando):** o mando da matriz só muda quando o ogol e a RSSSF concordam; 89 jogos voltaram ao mando da matriz. Nas temporadas sem data, a ordem dos jogos sai do mandante, e os ids de 39 outros jogos mudaram: **recarregar o mlt-1 inteiro, não por id**.
2. **fin-1 (PE-T3):** 32 clubes com o nome curto na exibição (HJK, TPS, KuPS, MyPa, VPS...); a chave não muda, mas o nome muda em todos os arquivos do pacote.
3. **mkd-1 (PE-T5):** a linha do Vardar de 2010/11 ganhou a observação (caiu em campo e ficou com a vaga comprada).
4. **bih-1 (PE-09):** os 7 clubes de 1994/95 que não estão em 1995/96 ficam como não rebaixados (D-18).
5. **irl-1 (PE-24):** 31 jogos anulados entram como n/p (sem placar, fora das tabelas): 17 do Dublin City em 2006 e 14 do Monaghan United em 2012. O pacote passa a 16.099 jogos. O importador também deixou de mudar o relatório a cada execução.
6. **ltu-1 (PE-29):** o "Sakalas Šiauliai" (antes da guerra e 2001 a 2003) é um clube novo, separado do FK Kareda (120 clubes); o Kareda de 2000 não caiu (D-18).
7. **lux-1 (PE-31):** a 1909/10 tem 21 jogos (o pacote, 13.525); dois sem placar estão como `vit_m`, que o painel ainda não mostra (fica "sem placar").
8. **smr-1 (PE-44):** o vencedor do play-off do 2º lugar fica na observação das edições de 2022/23 a 2025/26.

Os pacotes passaram no teste de carga e pedem recarga se já estiverem no banco. Commit: o desta etapa.

## Pendências da Europa, etapa 2 (achados da revisão) — 24/12/2026

Para o agente de revisão (reconferir e atualizar o `achados.csv`) e o agente 1 (recarga). Os 48 achados abertos para a coleta Europa em 24/12/2026: 41 corrigidos, 2 não são erro, 2 precisam de decisão do Guilherme (SWE1-012 e FR-009; PE-52 e PE-53 no `pendencias-europa.md`) e 3 ficaram para depois (PT-010, PT-020, CL4-036). Pacotes refeitos, cada um com duas execuções iguais e o teste de carga OK: swe-1, cro-1, hun-1, ita-1, cze-1, fra-1, por-1, ger-1, den-1, sui-1, bel-1, nor-1, tur-1 e gre-1. **Recarregar inteiros, não por id:** no swe-1, no cro-1 e no hun-1 os ids dos jogos foram renumerados (datas corrigidas mudam a ordem). Os achados novos estão na seção 4a do `pendencias-europa.md`.

- **BEL1-005 (corrigido):** Os 5 números agora seguem a regra da D-17 (vale a contagem oficial), no novo dicionário GOLS_ARTILHEIRO de coleta/bel-1/importar.py. 1946/47: Mermans 38 → 39, porque as Wikipédias fr (lista da Belgium Soccer History) e nl dão 39, como a lista en. 1962/63: Wegria fica com 24, pelas Wikipédias fr e nl (lista de artilheiros da KBVB); só a lista en dá 29. Desde os play-offs, a contagem oficial da Pro League é a da temporada inteira; o artigo en de 2021–22 diz "official statistics calculated after the play-offs". Por essa regra: 2015/16 Perbet 20 → 22 (infobox sport.be e lista en), 2021/22 Undav 25 → 26 (Pro League Awards, 25/05/2022) e 2022/23 Cuypers fica com 27 (ranking goalsoverall da Pro League). As páginas fr e nl estão em data/coleta/bel-1/wikipedia-fr/ e wikipedia-nl/, baixadas pela nova função wikiart do baixar.py. As outras temporadas com play-off, em que a RSSSF e a lista en concordam, não foram reconferidas.
- **CRO1-001 (corrigido):** Segui a D-74 A em 1995/96, 1997/98 e 1998/99. A classificação final agora é a tabela da última fase. J/V/E/D/GP/GC vêm só dos jogos do grupo do título, do grupo de rebaixamento ou do play-off da liga A. Os pontos levados da fase regular ficam em ajuste_pontos, como valor positivo: 1995/96 Dinamo +5; 1997/98 Croatia +25; 1998/99 Croatia +27. Cada linha diz isso na observação. A observação da edição também mudou. Posições e pontos não mudaram. Conferi as 38 linhas com as tabelas oficiais da hnl.hr (sid=5, 7 e 8), por exemplo 1995/96 Croatia 10 j, 7-0-3, 28-14, 26 pts.
- **CRO1-002 (corrigido):** Criei o dicionário ORDEM_OFICIAL, com a fonte hnl.hr (sid=15, 19, 20 e 21). Ordem nova: 2005/06 9º NK Zagreb e 10º Cibalia; 2009/10 5º Karlovac e 6º Osijek; 2010/11 12º NK Zagreb e 13º Šibenik; 2011/12 5º NK Zagreb e 6º Cibalia. O critério passou a 'pontos, confronto direto, saldo de gols' em 2009/10, 2010/11, 2011/12 e no grupo de rebaixamento de 2005/06 (este com gols fora, que o cálculo não usa; o relatório diz isso). Saiu do relatório a frase 'nas outras posições vale o saldo de gols'. Efeito previsto: a classificação rodada a rodada de 2009/10 a 2011/12 agora desempata pelo confronto direto.
- **CRO1-003 (corrigido):** Corrigi os dois placares em CORRIGE_OGOL. 1992-09-13 Cibalia 2-2 Varaždin (ogol 8673388). 1993-03-28 Varaždin 1-2 Cibalia (ogol 8673503). Fontes: hnl.hr sid=2, Wikipédia hr e a matriz da Wikipédia en. As duas linhas 'placar diferente na matriz' saíram do relatório.
- **CRO1-004 (corrigido):** Apliquei a D-80 A num dicionário novo, INVERTE_MANDO. Agosto: Dinamo Zagreb 3-0 Cibalia (ogol 8672605). Novembro: Cibalia 2-2 Dinamo Zagreb (ogol 8672672). Fontes: hnl.hr sid=5 (2. e 13. kolo), Wikipédia hr e matriz da en. A observação guarda o mando nominal do ogol e da RSSSF ([ZG], [VI]). A data de agosto ficou a do ogol (18/08), porque não há 3ª fonte; a observação registra que a hnl.hr e a Wikipédia hr dão 20/08, a data da rodada. Atualizei EXPLICACOES['1995/96'].
- **CRO1-005 (corrigido):** 2009/10, em INVERTE_MANDO: 08/08 Varaždin 2-1 Lokomotiva, rodada 3 (ogol 836103, só o mando). 25/02/2010 Lokomotiva 2-0 Varaždin, rodada 18 (ogol 836223, mando e placar). O ogol tinha os dois jogos como Varaždin 2-1. Fontes: hnl.hr sid=19 e o calendário do transfermarkt 2009/10 (baixado). Os dois jogos agora estão marcados como corrigidos e o bloco da matriz não os toca mais.
- **CRO1-006 (corrigido):** Corrigi as 17 datas em CORRIGE_OGOL, cada uma com a fonte. Em 16 delas o transfermarkt e a hnl.hr concordam e o ogol difere. A 17ª é 2008/09 Rijeka x Dinamo (ogol 435700): 19/11/2008 pelo transfermarkt e pela RSSSF; a hnl.hr põe a data da rodada (26/10) em todos os jogos da 12ª. Conferi cada uma nos JSON novos. Efeitos: as linhas 'N datas do ogol diferentes da RSSSF' caíram (17 para 13 temporadas) e os ids das partidas se renumeraram dentro das temporadas, porque os jogos são ordenados pela data. Mudou também o texto de um jogo antigo: 2015/16 ogol 4504711 passou de 'data e placar corrigidos' para 'data corrigida', porque o placar era o mesmo. Duas observações deixaram de ser apagadas e agora se juntam: 2017/18 5439625 e 2018/19 6046968.
- **CRO1-007 (corrigido):** Os 4 jogos da 8ª rodada do play-off da liga A de 1995/96 foram para 24/04/1996, a data oficial da hnl.hr sid=5. São os ids do ogol 8672786, 8672788, 8672785 e 8672787. A observação registra que o ogol e a RSSSF dão 28/04 e a Wikipédia hr dá 23/04 (baixada). Na varredura não sobrou nenhum aviso de clube com 2 jogos no mesmo dia. Atualizei EXPLICACOES['1995/96'].
- **CRO1-008 (corrigido):** Criei CORRIGE_RODADA para os 12 jogos (2016/17, 2023/24, 2024/25 e 2025/26), com a rodada do transfermarkt. Confere com a ordem das datas da hnl.hr. A classificação rodada a rodada dessas 4 temporadas foi refeita.
- **CRO1-009 (corrigido):** Leon Benko 2012/13: 18 gols, em CORRIGE_ARTILHEIRO. Fontes: Wikipédia en e hr, transfermarkt (baixado) e a lista oficial da federação (PDF da HNS, ligado na hnl.hr, coluna 12/13 = 18). O importador para com erro se a HNS não confirmar o número.
- **CRO1-010 (corrigido):** Achei uma 3ª fonte oficial: o PDF da HNS com os gols de cada jogador por temporada ('Strijelci SuperSport HNL - bez AG', baixado; extraído em data/coleta/cro-1/hns/strijelci.json). Ele dá a Mate Baturina 19 gols em 1997/98. A Wikipédia en e a lista de artilheiros da Wikipédia hr também dão 19, e a RSSSF dá 18. Ficou 19. Conferi os 37 artilheiros com a HNS: 36 batem; 2025/26 ainda não está no PDF.
- **CRO1-011 (corrigido):** A função nova grafia() copia os acentos da caixa 'league topscorer' da Wikipédia en (já baixada). Quando o nome inteiro é igual sem acento, fica o da Wikipédia: Antonio-Mirko Čolak, Márkó Futács, Ramón Miérez, Eduardo da Silva. Quando o prenome difere, só as palavras iguais ganham acento: 'Tomo Šokota' (o prenome da RSSSF e da HNS; a en diz Tomislav) e 'El Arabi Soudani'. Ao todo, 26 linhas ganharam acento.
- **CRO1-012 (corrigido):** Apliquei a D-79 A: ficam os 30 jogos. A observação da linha do Varaždin de 2011/12 agora traz a tabela oficial (hnl.hr sid=21, 'VARAŽDIN (-1) *': 24 j, 2-3-19, 16-52, 8 pts; os 3-0 só contam para os adversários). Atualizei EXPLICACOES['2011/12'].
- **CZE1-002 (corrigido):** O que faltava desde 16/12 eram os 20 jogos de 1999/00 com a data errada nas rodadas de dois dias. Isso foi resolvido pelo RC5-129, abaixo. As datas da RSSSF de 1993/94 a 2008/09 continuam no pacote, e nenhuma data impossível voltou: o teste de carga, que trava data impossível, deu OK.
- **DE-010 (corrigido):** Baixei com coleta/ger-1/baixar.py tm as 73 fichas pendentes do transfermarkt (agora o site responde 200; antes dava 405). Dos 10 jogos de 2001/02 em diante, 9 ganharam os autores pela ficha, conferidos com o placar. O 10º, Union Berlin x Bochum 2024/25, não é erro: é o 0-2 dado pela federação (awd), e a ficha só tem os gols do 1-1 de campo. Também entraram 61 dos 63 jogos de 1999/00 e 2000/01. Os outros 2 não estão no calendário do transfermarkt. Uma grafia do transfermarkt, "Robson Ponté", passaria para as linhas da ESPN pela regra de uma grafia por clube (RC4-015). Por isso o importador a troca por Robson Ponte (en.wikipedia), no novo dicionário NOMES_TM.
- **FR-017 (corrigido):** Corrigidos 3 dos 4 casos (1935/36, 1937/38 e uma data a mais); 1945/46 e 1950/51 seguem abertos (ver pendências). Fonte: o jornal do dia seguinte (letempsarchives.ch). Conferi pelo recorte da imagem, e os outros resultados da rodada no jornal batem com o pacote. 1935/36: a Gazette de Lausanne de 02/09/1935 dá Valenciennes 2-2 Marseille, e o Journal de Genève de 27/01/1936 dá Marseille 1-0 Valenciennes, como a Wikipédia fr. A base troca os placares dos dois jogos; os totais não mudam. 1937/38: a Gazette de 08/11/1937 dá Valenciennes 1-0 Excelsior, e a de 11/04/1938 dá Excelsior 5-0 Valenciennes (o OCR lê 6-0, a imagem mostra 5-0). Com isso, a tabela da Wikipédia passa a fechar com os jogos e dá a ordem, que é a mesma. Os placares entraram no CORRECOES de coleta/fra-1/importar.py, e a EXPLICACOES foi atualizada. A mais: o mesmo Journal de Genève de 27/01/1936 traz Fives 2-1 Red Star em 26/01/1936; o ogol dava 19/04/1936, dia de outro jogo dos dois. Entrou em correcoes/datas.csv, e a varredura do fra-1 caiu de 13 para 11 casos de clube com 2 jogos no dia. Textos e recortes estão em data/coleta/fra-1/jornais/, pela nova função jornais do baixar.py.
- **HUN1-020 (corrigido):** Os textos já estavam certos desde 16/12. Faltava a conta dos jogos esperados, e ela sai do importador (conferencia.csv). Antes era a soma dos jogos da tabela, que esconde os jogos não disputados. Agora é o calendário completo: n clubes × (n−1) × turnos ÷ 2, com os turnos pelo número de jogos mais comum na tabela. Pacote novo: 1905 dá 71 de 72, 1918/19 dá 129 de 132, 1971/72 dá 238 de 240 e 1999/00 dá 291 de 306 (antes 272). 1983/84 fica 240 de 240, porque os 2 jogos anulados (0-0 sem pontos) estão no pacote. A ficha (documentacao/hun-1.md, seção 3) só muda quando o documentar.py rodar de novo. Isso é arquivo compartilhado e ficou para a integração.
- **RC4-007 (corrigido):** Na Seção piemontesa de 1921/22 (FIGC), o 'Calendario' vem em duas subseções ('Girone d'andata' e 'Girone di ritorno'), e o antigo.py não as lia. Agora lê (SUB_CALENDARIO e GENERICOS). Também entrou o apelido 'G.C. Cappuccini' para Giovani Cappuccini. Os 20 jogos sem data ganharam a data do calendário. Os 4 jogos da Biellese ficam fora, como já estavam: ela desistiu e os jogos foram anulados, pela nota da classificação. O relatório registra isso. Novese 2-0 Giovani Cappuccini (22/01/1922) virou awd pela nota 'A tavolino per rinuncia'. Os 2 duplicados do CCI saíram com o RC5-130. Restam 24 jogos sem data na era antiga. Conferi na fonte: são '???' ou 'a tav.' sem data, então estão certos.
- **RC5-126 (corrigido):** hun-1/importar.py, 2001/02. (1) Quando o mesmo par tem o mesmo placar duas vezes, os jogos do ogol entram pela data, na ordem das fases. Assim Vasas 1-1 Győri ETO (18/05) e Vasas 2-1 Haladás (22/05) do grupo de rebaixamento ganharam data. Com isso, os 15 jogos sem data de 2001/02 e os 6 de 2000/01 também ganharam data. (2) Sopron 2-2 Vasas foi para 2002-05-03 (CORRIGE_OGOL 12724091; o ogol dá 13/05; RSSSF hong02 'Round 34 [May 3]' e transfermarkt). (3) Haladás 0-3 Győri ETO agora é awd, com o 0-0 de campo e o motivo (AWD_MATRIZ; RSSSF 'awarded 0-3; originally 0-0' e nota da matriz). (4) As rodadas vêm do ogol, contadas dentro da fase, como nas outras ligas e em 2002/03: as 34 a 38 da RSSSF viram 1 a 5. Por isso 2000/01 e 2001/02 inteiros ganharam rodada (antes não tinham nenhuma). (5) Os 60 jogos dos grupos finais de 2003/04 receberam a rodada da RSSSF hong04 (Round 23 a 32, ou seja, 1 a 10; RODADA_GRUPOS_RSSSF). Para isso, 'Balaton' foi lido como o Siófok renomeado, só nessa leitura. Conferido: nenhum clube aparece duas vezes na mesma rodada de 2000/01 em diante.
- **RC5-127 (corrigido):** hun-1/importar.py: CORRIGE_RODADA ganhou os 16 jogos (8 pares) pelo código do ogol, com a rodada do transfermarkt (cache da revisão, rodadas_tm.txt). Conferi com a RSSSF (hong2015, 2016, 2021, 2024), e ela bate em todos, menos em um. Honvéd 1-2 Újpest de 2015/16: o transfermarkt dá 16 e a RSSSF 15. Fica a 16, porque os dois clubes já jogam a 15ª em 1-2/12/2015 e a 16ª de 21/11 só tem 5 jogos sem esse. 2025/26 ficou só pelo transfermarkt. A classificação rodada a rodada dessas 5 temporadas mudou junto.
- **RC5-128 (corrigido):** hun-1/importar.py: nos jogos trocados (TROCA_MATRIZ de 1910/11, 1916/17 e 2001/02, e VAGA_VENDIDA de 1999/00), o lado trocado fica marcado (sem_nome). O nome da matriz nesse lado é o do outro clube, então não vai mais para nomes_fonte. Conferido no clubes.csv novo: saíram 33 FC 'wikipedia:Újpest:1910/11', Újpest 'wikipedia:33 FC:1910/11', BAK 'wikipedia:Magyar AC:1916/17', Magyar AC 'wikipedia:Budapesti AK:1916/17', Gázszer 'wikipedia:Pécs:1999/00', Debrecen 'wikipedia:Sopron:2001/02' e Sopron 'wikipedia:Debrecen:2001/02'. Os nomes certos das tabelas ficam.
- **RC5-129 (corrigido):** cze-1/rsssf_cze.py: jogos() ganhou o parâmetro dois_dias, que só o cze-1 passa. Com ele, o leitor reconhece o cabeçalho de dois dias ('[Nov 20,21]', '[Feb 19, 20]', '[Mar 11-12]'): os jogos do bloco ficam sem data da RSSSF e com o intervalo. No importar.py, nesse caso fica a data do ogol; se ela cair fora do intervalo, a observação diz. Sem o parâmetro, o leitor faz o mesmo de antes, então os outros 9 importadores que o usam não mudam. Pacote novo: os 20 jogos de 1999/00 foram para 21/11/1999, 20/02/2000 e 12/03/2000. A regressão do Sigma Olomouc x Slovan Liberec (de volta a 12/03) também saiu. Em 2000/01 o leitor achou mais 10 jogos de rodadas de dois dias, mas nenhuma data mudou.
- **RC5-130 (corrigido):** ita-1/wiki_antigo.py marca as linhas da 'Giornata zero'. O antigo.py trata cada uma como o jogo das eliminatórias, com o mesmo mando e placar ('repete'). Ela fica uma vez só e conta na conferência do grupo final. Saíram as cópias Vigor Senigallia 0-1 Ancona e Macerata 2-3 Helvia Recina. Helvia Recina x Ancona ficou 1-2, pelo tabellone, que fecha com a classificação: Ancona 19-3, Helvia 8-13 (PLACAR_TABELLONE). O 1-3 do calendário está na observação. Os dois jogos do Ancona em 19/02/1922 (Folgore 2-7 Ancona e Ancona 5-0 Vigor) ficaram sem data, com a data na observação, como no RC5-036 do den-1 (DATA_EM_DUVIDA). Não achei outra fonte: a it.wikipedia não tem artigo da temporada do Anconitana. Pacote novo: 1921/22 (CCI) tem 446 jogos (antes 448). Ancona tem 9 jogos, 16 pontos e 31 gols pró. O grupo final das Marcas passou a fechar com a tabela: conferidas 6 e divergentes 3, antes 5 e 4.
- **RC5-131 (corrigido):** O conserto ficou em cada importador, sem mexer no nomes_jogadores.py. tur-1: a entidade HTML da ESPN é decodificada e a letra seguinte vai para minúscula (İbrahim Akdağ, Muammer Sarıkaya). Mehmet Göktuğ Bakırbaş vem da tr.wikipedia "Göktuğ Bakırbaş". gre-1: Josip Tomašević, pela en.wikipedia "List of foreign Super League Greece players" (Atromitos, 2020–2021). por-1: o UTF-8 lido como latin-1 é desfeito (Cristian Suárez). nor-1: bastou refazer o pacote, porque o _consertar do RC5-044 já troca o \x92: os 6 gols ficam como Abdoulaye M'Baye. A varredura de nomes com &#, Ã e ¿ nas 11 ligas não acha mais nada.
- **RC5-132 (corrigido):** Corrigido nos leitores das três ligas. tur-1 (coleta/tur-1/wiki_antigo.py): o "<br>" agora separa os autores, e o nome pode começar em qualquer letra. Os 46 nomes com "br>" e "[[...]]" de 1932 a 1949 viraram nomes limpos (Zeki Rıza Sporel, Naci Bastoncu, Halit Deringör...), e "aban Topkanlı" de 1935 voltou a ser Şaban Topkanlı. ger-1: em coleta/ger-1/rsssf_gols.py, quando a página da RSSSF esquece o ")", o parêntese agora fecha antes do jogo seguinte. Weinkauff fica com 57' (antes estava com 73'). Kraus e Fischer ganham o gol certo. Com isso, 683 gols de 1971/72 a 1998/99 que se perdiam voltaram a ter autor, todos conferidos com o placar (ex.: duit82, Hamburger 3-1 Köln e Bochum 3-2 Frankfurt). Em coleta/ger-1/antigo.py saíram o "&nbsp;" (Binder, Hinz) e o "(pen.)" escrito depois do gol (Baßler, final de 1955, agora pênalti). por-1: em coleta/por-1/rsssf_gols.py, o "]" esquecido fecha antes do jogo seguinte, e um minuto acima de 130 descarta a linha. Por isso o Braga 1-1 Alverca de 2000/01 passou para a ficha do ogol 16886, baixada agora: Riva 24', Veríssimo 87', o mesmo que a ficha 2854588 do transfermarkt. O Porto 1-0 Marítimo voltou a ter Jesus Pena 26'. "(pk)" e "(og)" de 1999/00 viraram tipo: Jokanovic e Panduru de pênalti, Carlos gol contra.
- **SUI1-004 (corrigido):** A Gazette de Lausanne (letempsarchives.ch) resolveu a rodada que faltava. A edição de 23/05/1955 (p. 6) traz só os 7 jogos da 24ª rodada em 22/05/1955. A de 06/06/1955 (p. 6) traz Fribourg 2-0 Chiasso, Granges 0-1 Thoune, Lugano 5-2 Lucerne e La Chaux-de-Fonds 2-2 Bellinzone em 05/06/1955, com o mesmo placar. Os 4 jogos entraram no CORRIGE_OGOL de coleta/sui-1/importar.py, com a data 1955-06-05 e o motivo. O texto das páginas está em data/coleta/sui-1/jornais/ (nova função jornais do baixar.py; os PDFs ficam em data/cache/letemps-sui-1/). A varredura não acusa mais 1954/55. Duas mudanças a mais: os ids de 1954-55-0167 a 0175 se reordenaram pela data, e a observação passou a dizer "data corrigida" quando o placar não muda (também nos 4 jogos de 2004/05 e 2014/15, que diziam "data e placar corrigidos").
- **SWE1-001 (corrigido):** copa.py: o título de seção agora aceita uma nota <ref> com "=" dentro, e a nota sai do nome. Em 1919 os 2 jogos de 28/09 passaram para a fase "Semifinal". Classificação: 3º Helsingborgs IF, 4º IFK Eskilstuna, 5º Sandvikens AIK, 6º IFK Uddevalla. Só 1919 mudou na copa por causa disso. Fonte: Wikipédia sv "Svenska mästerskapet i fotboll 1919".
- **SWE1-002 (corrigido):** Pela D-74 A: ULTIMA_FASE de 1991 e 1992 = Grupo do título, e o filtro da 1ª fase passou a aceitar "Fase regular". BONUS de 1991 e 1992 = a metade dos pontos da 1ª fase, arredondada para cima. Os 6 da Mästerskapsserien ficam com 10 jogos e o bônus em ajuste_pontos (1991: IFK Göteborg 6-1-3 14-10 36, +17; 1992: AIK 6-2-2 23-11 34, +14). Os números batem com a Wikipédia sv nos 12 clubes. A ordem e os pontos finais não mudam. Do 7º ao 10º ficam os números da 1ª fase.
- **SWE1-003 (corrigido):** Rodadas 1 a 18 sem o bônus: em 1991 o IFK Göteborg tem 33 pontos na 18ª rodada. Entram as rodadas 19 a 28 só com os 6 da Mästerskapsserien, a partir do bônus. A 28ª rodada é igual à classificação final (Göteborg 36, Norrköping 31...). Outros pacotes já têm rodadas com menos clubes (bel-1, bra-*).
- **SWE1-004 (corrigido):** Pela D-02 e pela D-94 B (números só da liga): campeão e vice, depois os eliminados nas semifinais, depois os das quartas (na mesma fase, pela ordem da liga), depois o resto. Só 1984 mudou: 3º Hammarby IF, 4º IK Brage, 5º AIK, 6º Malmö FF, 7º Kalmar FF, 8º Halmstads BK. 1982 e 1990 ficam como estavam (pontos só da liga, como manda a D-94 B). Fonte: Wikipédia sv 1984 (SM-slutspel) e RSSSF zwedhist.
- **SWE1-005 (corrigido):** Novo PLACAR_PLAYOFF no importador (código do ogol -> placar, pênaltis e motivo). 1984: Hammarby 0-0 Norrköping, pênaltis 4-5. 1989: Malmö 1-0 GAIS e Norrköping 3-0 Örebro. 3º jogo da final de 1989: Malmö 0-0 Norrköping, pênaltis 3-4. A Wikipédia sv e a RSSSF (zwedhist, "SM-Slutspel") dão os mesmos placares. A nota de "2 pontos ao vencedor nos pênaltis" agora só aparece nos jogos da liga.
- **SWE1-006 (corrigido):** DECIDIDOS[(2004, GIF Sundsvall, Örgryte IS, 18/04)] = 3-0, resultado_especial awd, com a observação "1-1 em campo; vitória dada ao GIF Sundsvall pela SvFF em 05/11/2004". Agora Sundsvall tem 9-7-10 30-29 34 e Örgryte 6-9-11 24-35 27, como a tabela oficial (Wikipédia sv e en). A tabela da RSSSF (com o 1-1) é que fica diferente no relatório. Fonte: Wikipédia sv "Fotbollsallsvenskan 2004", que cita a decisão da SvFF.
- **SWE1-007 (corrigido):** PUBLICADOS_CONFIRMADOS de 1953/54: IFK Göteborg 22-26 e Kalmar FF 33-42. As três tabelas concordam (en, RSSSF e o modelo sv, baixado em wikipedia-sv/Mall_Poängtabell...). 1943/44: AIK 16-0-6 32 e Degerfors 9-7-6 25, pela tabela. Ressalva: em 1943/44 os gols ficam os dos jogos. A sueca dá Degerfors 42-30 e Elfsborg 63-30, igual à matriz; a en e a RSSSF dão 42-31 e 63-29. Uma 3ª fonte não existe, então isso não é "as três concordam", como dizia o achado. Some o "pontos fora de ordem" (AIK 32 abaixo do Elfsborg 32).
- **SWE1-008 (corrigido):** Fonte nova: o calendário do transfermarkt de 1998 a 2026. Leitor novo em coleta/swe-1/tm_swe.py, porque o leitor comum perde os links "Match preview", 1/3 dos jogos de 1998. O JSON fica em data/coleta/swe-1/transfermarkt/ e o HTML em data/cache. Regra: fica a data do transfermarkt quando ela é igual ao dia da RSSSF ou à do football-data e o ogol dá outra. datas_rsssf foi corrigida (RC5-129): lê "[Apr 4,5]", "[Apr 26-28]", "[Aug 30-Sep 1]" como intervalo e a data à direita do jogo adiado. São 169 datas, mais que as 84 da revisão. Em 2003 o ogol dá a data nominal da rodada (a segunda-feira) em 80 jogos, e o transfermarkt e a RSSSF dão o dia real. Mais 6 de 2013 e 1 de 2014, com 3 fontes contra o ogol. As 2 entradas manuais de 2000 ficam. Efeito colateral: os ids das partidas mudam de ordem, e 3 gols e cartões da ESPN entram em 2016 (o Malmö x Häcken agora casa pela data). Fica de fora 1998 Örgryte x AIK: o ogol dá 05/04, o transfermarkt 11/06 e a RSSSF 12/06. Sem uma 3ª fonte, ficou o ogol (ver pendências).
- **SWE1-009 (corrigido):** Pela D-95 b: no clubes_swe.py sai o apelido "IF Svithiod" -> "IF Swithiod", e o IF Svithiod tem cadastro próprio, com cidade Helsingborg. 1905: Väsby FK 10-2 IF Svithiod. A edição passou de 52 para 53 clubes. Achei na mesma linha um caso igual: o "IF Sleipner" de 1904 (Norrmalms SK 3-0, em Estocolmo) estava no IK Sleipner de Norrköping. O artigo sv "IF Sleipner" é de um clube de Estocolmo, de 1897, "förväxlas med IK Sleipner". Ganhou cadastro próprio (Estocolmo). Os links "IF Sleipner" das Allsvenskan en estão só nos mapas, que o importador não lê.
- **SWE1-010 (corrigido):** Pela D-95 a: LINKS "IF Gothia" -> "Kalmar FF", e o cadastro "IF Gothia" (Gotemburgo) foi apagado. O jogo de 1917 (IK Sleipner, vitória por W.O.) agora é do Kalmar FF, com "wikipedia-sv:IF Gothia:1917" em nomes_fonte. O teste de carga apaga o clube antigo, que ficou sem jogos. Fonte: Wikipédia sv 1917 (chave "[[Kalmar FF|IF Gothia]]") e o artigo Kalmar FF, baixado.
- **SWE1-011 (corrigido):** COPA_ANULADOS[(1905, Gefle IF, Sandvikens AIK, 27/08)]: n/p, com "jogo anulado (2-1): o resultado depois da prorrogação foi anulado...". O jogo de 10/09 tem agora "jogo repetido (o de 27/08 foi anulado)" no lugar de "desempate". A mesma nota passou ao IFK Sala x IF Norden de 09/07, que não tinha nenhuma. Fonte: a nota da Wikipédia sv 1905.
- **SWE1-013 (corrigido):** ARTILHEIRO_CERTO[2026] = Paulos Abraham, Hammarby IF, 18 gols, pela D-75. Duas fontes: a Wikipédia sv "Fotbollsallsvenskan 2026" (cita a estatística da SvFF) e a en "2026 Allsvenskan", que já estava na coleta. A linha está no artilheiros.csv, com nota no relatório.
- **SWE1-014 (corrigido):** A linha do Malmö FF de 1933/34 continua com zeros. A observação ganhou "13 jogos (5-0-8, 27-38 gols) apagados com a exclusão (Wikipédia inglesa e sueca; a RSSSF dá zeros)". Os números são os da tabela en (win/draw/loss_MFF) e conferem com o modelo sv Mall_Poängtabell 1933/1934, baixado.
- **SWE1-015 (corrigido):** Novo COPA_OBS no importador. 1905-07-20 Örgryte IS 3-0 IK Vikingen ganhou "o IK Vikingen saiu de campo aos 60 min, em protesto contra o 3º gol; vale o 3-0 (Wikipédia sueca)". Fonte: a nota nr=<ref> da página de 1905.
- **SWE1-016 (corrigido):** Baixei os artigos sv dos 9 clubes. Só 3 existem, e eles dão a cidade: IF Norden = Sala (fundado em 1904 como IF Nord, IF Norden desde 1906, até 1908); IS Göta = Helsingborg; Vikingarnas FK = Estocolmo. Os outros 6 (IF Ellnar, IF Nord, IF Vikingen, IK Amatören, Jannelunds SK, Rantens IF) não têm artigo, e as páginas só dão o local do jogo. Ficam sem cidade, como limite de fonte. Dica para depois: o artigo do IF Norden diz que o IF Nord de 1904 é o mesmo clube. Não juntei os dois, porque o link de 1904 não tem artigo.
- **CL4-036 (fonte para depois):** O escudo vem do baixar_escudos.py (do agente 1). Ele lê os calendários do ogol (data/cache/ogol*/calendario_*.html) e os nomes "ogol:" do clubes.csv, e o gdr-1 não tem nenhum dos dois. Não achei o endereço da DDR-Oberliga no ogol: /competicao/ddr-oberliga e variantes caem na página geral de competições. Plano: 1) achar o slug no ogol e criar ogol() no coleta/gdr-1/baixar.py (cerca de 43 calendários); 2) no importador, casar cada jogo do ogol pelo placar e pela rodada e gravar os nomes "ogol:" em nomes_fonte; 3) o agente 1 roda o baixar_escudos.py. A outra via é pôr as páginas dos 47 clubes no PAGINAS (ver compartilhados).
- **DEN1-003 (não é erro):** Os 3 números do pacote estão certos. 1989: a própria da.wikipedia traz os três com 14 (célula de gols com rowspan=3: Molnar, Flemming Christensen, Lars Jacobsen); a revisão leu só a primeira linha. 1956/57: o artigo da temporada na da.wikipedia (infobox: "Søren Andersen, Frem - 27 mål") e o do jogador ("27 mål i 24 kampe") dão 27, como a RSSSF; só a lista dá 26. 2013/14: a en.wikipedia (UEFA) dá 18. O pacote não mudou. Só a ficha passa a citar a 3ª fonte, pelo novo CONFERIDO_3A em coleta/den-1/importar.py. As duas páginas estão em data/coleta/den-1/wikipedia-da/, e o baixar.py wiki agora as baixa.
- **FR-009 (precisa de decisão):** Os 41 de 3 dias ou mais já estavam certos. Para os 99 de 1-2 dias, tentei uma 3ª fonte: os artigos de temporada dos clubes na fr.wikipedia (17 artigos de 1996/97 e 1997/98). Nos 6 jogos que deu para casar, ela fica com o transfermarkt/ogol em 3, com a base em 2 e com nenhum dos dois em 1. Exemplo: Nantes x Monaco é 09/08 no transfermarkt e no ogol, 11/08 na base e 10/08 na fr.wikipedia. O ligue1.fr (ficha oficial) dá 404, e o footballdatabase limita a ~50 páginas por dia. Opções: A) manter a base, com a lista anotada na ficha; B) usar a data do transfermarkt e do ogol nos 99 (duas fontes, mas talvez da mesma linhagem, como no sui-1); C) corrigir só onde uma 3ª fonte confirmar, jogo a jogo. Recomendo A: o site não publica datas e as fontes estão divididas mesmo com a 3ª.
- **POL1-004 (não é erro):** Para 1927-1962 o 90minut não tem os autores. As páginas de liga dessas temporadas (todas as 36 guardadas em data/cache/90minut-pol-1, conferidas também ao vivo: liga11134 de 1928 e liga11159 de 1955) não têm link de ficha de jogo (mecz.php). Só há data, hora e público, que já estão no pacote, e os links rep_mecze são da seleção. A ficha "sem autores dos gols" está certa nesse período. As fichas com autor existem no 90minut de 1988/89 em diante (240 a 306 links por temporada, cerca de 10 mil no total): fonte para depois, fora deste achado.
- **PT-010 (fonte para depois):** Faltam só 1938/39 Belenenses x Sporting (R6, 06/02/1939) e 1939/40 Académico do Porto com 2 jogos em 04/02/1940. Não há artigo de temporada do Sporting nem do Porto na pt nem na en.wikipedia. O Stadium da Hemeroteca de Lisboa só começa em 1943, e o site dá 403 para script. Plano: ler o Diário de Lisboa (casacomum.org) ou Os Sports de 06/02/1939, 27/02/1939, 05/02/1940 e 12/02/1940, umas 4 edições, e lançar as datas num DATAS do importador.
- **PT-020 (fonte para depois):** O placar diário da ESPN do por-1 não traz árbitro (competitions sem officials). A ficha do transfermarkt traz (ex.: "Referee: Carlos Xistra"), mas são cerca de 11 mil fichas de 1990/91 em diante. Com 3 s por página, dá umas 9-10 horas, mais o calendário de cada temporada. As 46 fichas do transfermarkt e as 450 do ogol já guardadas cobrem 2% dos jogos; não usei, para não deixar uma cobertura salpicada. Plano: uma função tm_arbitro no baixar.py, rodada em lotes de 2-3 temporadas, e o importador lendo o árbitro da ficha.
- **SWE1-012 (precisa de decisão):** Não apliquei. A revisão diz que o jogo não está na chave, mas ele está. A chave (Spelträd) de 1915 tem "[[IF Sleipner]] 1 - 3 [[IFK Stockholm]]" na Kvalomgång 1. Já a ficha do jogo (06/09/1915, IK Sleipner, Norrköping, 1-3) é cópia exata do IK Sleipner 1-3 IFK Stockholm de 06/09/1914, com o mesmo dia, placar e local. Isso é impossível em 1915: o IK Sleipner jogou a 2ª eliminatória e o IFK Stockholm caiu em 08/08. O IF Sleipner existia, era de Estocolmo (artigo sv), e os outros jogos da Kval 1 são de clubes de Estocolmo. Opções: A) tirar o jogo (o que a revisão sugere); B) manter como IF Sleipner (cadastro de Estocolmo, que já existe pelo SWE1-009) 1-3 IFK Stockholm, sem data e sem local, com a observação de que a ficha copia a de 1914. Recomendação: A. O placar e o adversário são os mesmos de 1914, então a chave provavelmente foi feita a partir da ficha copiada. Não há 3ª fonte (a RSSSF só tem as finais).

Commit: o desta etapa.

## Pendências da Europa, hora local (PE-T1) — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Decisão do Guilherme de 24/12/2026: a coluna `hora` das partidas passa a ser a hora local do jogo, no fuso do país da liga (`coleta/comum-europa/fuso.py`), em todas as ligas da Europa. Mudaram 198228 horas em 48 ligas: alb-1, and-1, arm-1, aut-1, aze-1, bih-1, blr-1, bul-1, cro-1, cyp-1, cze-1, den-1, esp-1, est-1, fin-1, fra-1, fro-1, geo-1, gib-1, hun-1, irl-1, isl-1, isr-1, kaz-1, kvx-1, ltu-1, lux-1, lva-1, mda-1, mkd-1, mlt-1, mne-1, ned-1, nir-1, nor-1, pol-1, por-1, rou-1, sco-1, smr-1, srb-1, sui-1, svk-1, svn-1, swe-1, ukr-1, urs-1, wal-1. A hora do ogol (horário de Brasília) foi convertida; a "hora desconhecida" do ogol (a meia-noite vista de Brasília) saiu, e esses jogos ficam sem hora, com o aviso no relatório da liga. Foram juntos: o conserto comum dos nomes de jogadores (`nomes_jogadores._consertar`: entidades HTML da ESPN e UTF-8 lido como latin-1), o leitor do transfermarkt, as decisões PE-52 a PE-54 (swe-1 e fra-1) e o "Son Heung-min" do eng-1.

1. **Recarregar todas as ligas da Europa** que já estiverem no banco: a hora mudou em quase todas, e no swe-1 saiu um jogo da copa de 1915 (PE-52).
2. **Painel:** se ele mostra a hora, agora é a local (antes era a de Brasília na maior parte das ligas). O defeito conhecido THA1-012 / AUS1-013 está resolvido para a Europa.
3. **Revisão:** as decisões novas PE-55 a PE-57 e os achados da hora estão na seção 3a do `pendencias-europa.md`.

Commit: o desta etapa.

## Ajustes da revisão e etapa 4 — 25/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Ordem do Guilherme e recado da revisão de 25/12/2026: só ajustes
e consertos da revisão; nenhum campeonato novo. As 9 ligas congeladas pela revisão (urs-1, rus-1, ukr-1, blr-1, kaz-1,
geo-1, arm-1, aze-1, mda-1) não foram tocadas. O detalhe de cada liga está na seção 3b de
`docs/coleta/pendencias-europa.md` e no relatório `docs/coleta/<slug>.md`.

1. **Ligas que mudaram:**
   - já revisadas: eng-1, esp-1, ger-1, bel-1, tur-1, gre-1, pol-1, por-1, aut-1, cyp-1, hun-1, cze-1, den-1, gdr-1,
      sui-1, swe-1, cro-1;
   - sem a 1ª revisão: rou-1, srb-1, yug-1, isr-1, svn-1, bih-1, kvx-1, alb-1, mkd-1, lva-1, ltu-1, est-1, fin-1, and-1,
      smr-1, gib-1, mlt-1, lux-1, irl-1, nir-1, wal-1, isl-1, fro-1.
2. **Testes de carga:** em todas as ligas mudadas, o importador rodou duas vezes com o mesmo md5, o `testar_carga.py`
   deu OK e a `carga_varre` deu a mesma saída antes e depois. O número de jogos, edições e clubes não mudou em nenhuma;
   as diferenças são de data, hora, observação, autores dos gols, árbitro, público e artilheiros, explicadas no
   relatório. Mudam de id: 84 jogos do mkd-1 (2005/06 e 2006/07), 7 do alb-1 (2023/24), 6 do lva-1 e 2 do fro-1 (a data
   mudou e a ordem também).
3. **Pedido de recarga (agente 1):** recarregar as ligas acima que já estão no banco, **só depois que a revisão
   reconfirmar**. No gdr-1, rodar também `python baixar_escudos.py --ogol` (20 clubes ganharam o código do ogol,
   CL4-036).
4. **Revisão:** prontas para a 1ª revisão: rou-1, svn-1, svk-1, bul-1, srb-1, yug-1, isr-1, isl-1, lva-1, bih-1, kvx-1,
   fin-1, fro-1, alb-1, mkd-1, ltu-1, gib-1, and-1, mlt-1, est-1, nir-1, lux-1, mne-1, wal-1, smr-1. O irl-1 ainda não
   (8 temporadas da matriz não fecham). Os altos CRO1-001, CRO1-002 e SWE1-001 já estavam corrigidos (a1bdab5c); PT-010,
   PT-020 e CL4-036 estão na seção 3b do `pendencias-europa.md`, com as decisões novas PE-58 a PE-64 (nenhuma muda
   campeão, vice ou títulos).

Commit: o desta etapa.

## Decisões PE-58 a PE-64 aplicadas — 26/12/2026

Para o agente 1 e o agente de revisão. O Guilherme aprovou as sete recomendações da seção 3b do `pendencias-europa.md`
em 26/12/2026. PE-58, PE-59, PE-60 e PE-62 ficam como estão (a PE-58 é revista pela D-245 de 26/12, na próxima etapa).
Mudaram:

- **PE-61 (and-1):** os 6 jogos da rodada 12 de 1996/97 ("[Mar 9 or 16]") seguem sem data, com "data 09/03 ou 16/03 (a
  página dá as duas)".
- **PE-63 (ger-1, bel-1, tur-1, gre-1):** 1.549 jogos sem hora ganharam a hora do ogol onde o transfermarkt dá a mesma:
  ger-1 867 (1986/87, 1989/90, 1991/92), bel-1 263 (2004/05), tur-1 261 (2005/06), gre-1 158 (2004/05). No tur-1, 133
  jogos de 2002/03 a 2004/05 também têm as duas fontes iguais, mas ficaram fora (a decisão nomeia só as 6 temporadas).
- **PE-64 (pol-1):** a ESPN não cobre a liga polonesa; as três fontes dos 2 jogos são o 90minut, o football-data e o
  ogol. Pela PE-57 sem ESPN, fica a do football-data, com as outras horas na observação.

**Testes:** nas 6 ligas, importador 2 vezes com o mesmo md5, `testar_carga` OK e `carga_varre` igual antes e depois; só
mudaram as colunas `hora` (PE-63, PE-64) e `observacao` (PE-61), sem mudar jogos, edições ou clubes. **Recarga:** and-1,
ger-1, bel-1, tur-1, gre-1 e pol-1, depois da reconferência da revisão.

Commit: o desta etapa.

## Parecer da revisão de 26/12/2026 (ex-URSS e itens comuns) — 26/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Feito o parecer da 1ª revisão das 9 da ex-URSS. Primeiro o
código comum (`coleta/comum-europa/`: `ordem.py`, `fora_de_campo.py`, `intervalos.py`, `epocas.py`,
`artilheiros_rsssf.py`, `wiki_ru.py`, e os ampliados `rebaixados.py`, `datas.py`, `transfermarkt.py`,
`testar_carga.py`). Depois os altos e as decisões das 9 e os itens comuns nas outras ligas. Status de cada id e decisões
novas (PE-65 a PE-81): seção 3c do `docs/coleta/pendencias-europa.md`.

1. **Ids das 9:**
   - **feitos:**
     - URS1-001 a 012;
     - RUS1-001 a 008;
     - UKR1-001 a 006, 008, 009 e 011;
     - BLR1-001 a 005;
     - KAZ1-001 a 021;
     - GEO1-001 a 007;
     - ARM1-001 a 007 e 009 a 012;
     - AZE1-001 a 009 e 014;
     - MDA1-001 a 004.
   - **não feitos:**
     - RUS1-009, UKR1-007 e BLR1-006: mando com as fontes divididas, sem uma 4ª fonte (PE-80);
     - UKR1-010: falta a coluna `observacao` no `clubes.csv` comum;
     - UKR1-012 e AZE1-010: a recarga é do agente 1.
   - **esperam o Guilherme:** ARM1-008 (PE-79).
   - **não são erro:** URS1-013 a 015, RUS1-010 e 011, UKR1-013 e 014, BLR1-007 e 008, KAZ1-022 a 024, GEO1-008 a 011,
     ARM1-013 a 015, AZE1-011 a 013 e MDA1-005 e 006.
2. **Ligas que mudaram:**
   - as 9 da ex-URSS;
   - ita, ger, fra, sco, bel, tur, gre, pol;
   - gdr, cze, tch, den, sui, aut, hun, swe;
   - rou, bul, srb, yug, isr, svn, svk, bih, kvx, alb, mkd;
   - fin, est, lva, ltu, wal, irl, isl, and, smr, gib, lux, mlt.
   - Sem mudança: eng, esp, por, ned, nor, cyp, cro, mne, fro, nir.
3. **Testes:**
   - em cada liga mudada: o importador 2 vezes com o mesmo md5, o `testar_carga` OK e a `carga_varre` igual antes e
     depois;
   - as 9 da ex-URSS e as ligas com exceções declaradas fecham com `--estrito`; a alb-1 dá AVISO de 13 casos (PE-73);
   - nenhum jogo entrou nem saiu, fora os 9 anulados da urs-1 de 1952/53 (agora n/p) e os desempates da ukr-1 (2006) e
     da aze-1 (2001);
   - **mudam de id** (o id é a posição pela data):
     - kaz-1 3.068, ukr-1 1.483, rus-1 1.151, mda-1 797, geo-1 737, urs-1 264;
     - irl-1 338, lux-1 266, wal-1 96, ltu-1 91, gib-1 5, est-1 3.
4. **Pedido de recarga (agente 1):** as ligas acima que já estão no banco (ukr-1 e aze-1, entre as 9), **só depois que a
   revisão reconfirmar**.
5. **Revisão:**
   - **as 9 da ex-URSS estão prontas para a reconferência;**
   - **ajustes terminados, prontas para a 1ª revisão:**
     - lote 2: rou-1, srb-1, yug-1, svn-1, bih-1, kvx-1;
     - lotes 3 e 4: fin-1, est-1, lva-1, ltu-1, isl-1, fro-1, nir-1, wal-1, and-1, smr-1, gib-1, lux-1, mlt-1;
   - **ainda não:**
     - bul-1, svk-1, mne-1, mkd-1: a nota D-245 ou D-246 que falta;
     - isr-1: a nota D-245 e a PE-65;
     - alb-1: a PE-73;
     - irl-1: 8 temporadas da matriz não fecham.

Commit: o desta etapa.
