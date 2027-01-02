# Coleta América do Sul — comece aqui

Para o agente de coleta América do Sul (agente 4) que for continuar este trabalho. Leia antes o guia geral
`docs/agentes-internacionais-COMECE-AQUI.md`, com o formato do pacote, as pastas de cada agente e as regras de identidade
dos clubes. Este arquivo diz o que já foi feito, como foi feito e de onde continuar.

Última atualização: 04/12/2026 (correções da revisão de 03/12, bloco "Antes da próxima coleta").

**Documentação completa:** `coleta/comum-sulamerica/documentacao/`. Tem o índice (`README.md`) e uma ficha por competição,
com:
- tudo o que o pacote tem e se já está no banco;
- como as edições foram definidas, fontes e regras;
- conferência com as tabelas publicadas;
- cobertura de cada campo, década a década;
- formato ao longo do tempo;
- campeões, vices e ajustes de pontos;
- todas as correções e decisões, com o motivo;
- o que não deu para coletar;
- pendências, com os achados da revisão ainda abertos.

A documentação é gerada por `python coleta/comum-sulamerica/documentar.py` a partir dos pacotes, do código e dos relatórios.
Rode depois de toda importação ou correção e mantenha à mão só a lista `PENDENCIAS`, no começo do script. Os relatórios
`docs/coleta/<slug>.md` continuam com o detalhe edição a edição.

## 1. Regras da casa (combinadas com o Guilherme)

- **Uma competição por vez, e só quando ele pedir.** Ao fim de cada uma:
  - resumo curto;
  - pedido de ok para o commit;
  - **recado de fim de coleta** (regra de 22/11): seção "Recado de fim de coleta — <slug> — <data>" no fim de
    `docs/coleta/pedidos-sulamerica.md`, para o agente 1 (banco e painel) e para o agente de revisão, e o mesmo texto ao
    Guilherme, num bloco de código. Conteúdo:
    1. o que foi feito: edições, jogos, clubes, gols com autor, cartões e fontes;
    2. commits;
    3. resultado do teste de carga;
    4. pedidos ao banco e ao painel: o que carregar, formatos novos, colunas vazias, casos especiais;
    5. decisões tomadas (com o motivo) e as que esperam o Guilherme;
    6. o que não deu para coletar e as pendências, com a fonte que poderia resolver;
    7. onde a revisão deve olhar primeiro;
    8. próxima competição.
- **Mexeu no leitor comum?** Diga no recado quais competições mudaram e se ids de partidas mudaram.
- **Mexa só nas suas pastas:**
  - `coleta/<slug>/` e `coleta/comum-sulamerica/`;
  - `data/coleta/<slug>/`, `data/cache/*-sulamerica*/` e `data/cache/ogol-<slug>/`;
  - `docs/coleta/<slug>.md` e `docs/coleta/pedidos-sulamerica.md`.

  Nunca toque em `db/`, `futebol/`, `serie_b/`, `painel/`, `coleta/comum/`, `coleta/comum-europa/` nem nas pastas dos
  outros agentes (`bra-*`, `eng-1`, `por-1`...).
- **Banco só para leitura:** `sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)`. O teste de carga usa uma cópia
  (seção 5).
- **Git:**
  - nunca `git add -A` nem `git add .`: adicione só os seus caminhos;
  - **commit só com o ok explícito do Guilherme** (o agente 1 reclamou do `ba21d2a`, feito sem ok);
  - push só quando ele pedir;
  - não troque de ramo;
  - a mensagem de commit termina com `Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>`.
- **A pasta é compartilhada com os outros agentes:**
  - antes do `git add`, confira que `git diff --cached` está vazio;
  - em 21/11 o agente 2 commitou no mesmo instante, e os meus arquivos entraram no commit dele.
- **Logs e conferências vão para o scratchpad**, nunca soltos no repositório.
- **Nome de clube único no mundo:** confira na tabela `clube` do banco e nos `data/coleta/*/pacote/clubes.csv` antes de
  batizar. Homônimo leva a cidade (Barcelona de Guayaquil, Libertad de Loja, Nacional de Asunción, River Plate de
  Montevideo).
- **Critério nas dúvidas:** "o que for mais fiel à história". Pesquise em mais fontes quando divergem e registre a
  decisão com o motivo em `explicacoes.py` e no relatório.
- **Depois de toda importação ou correção:**
  - rode o `documentar.py` e atualize este arquivo;
  - os dois entram no mesmo commit da competição.
- **Fale com ele em português, curto e por partes.** Trabalhe sozinho, sem perguntar a cada passo; pergunte só as decisões
  que são dele.

## 2. O que está pronto

| Competição | Edições | Jogos | Clubes | Commit do pacote | No banco |
|---|---|---|---|---|---|
| `arg-1` Argentino | 197 (1891–2026 Ap.) | 43.726 | 173 | ba21d2a, 665fe93; correções 30f0b00, e698941 | sim (versão antes das correções) |
| `uru-1` Uruguaio | 126 (1900–2025) | 12.456 | 84 | 0ead727; correções 31c14b0 | sim (versão antes das correções) |
| `chi-1` Chileno | 109 (1933–2025) | 22.586 | 53 | 36e0690; correções 209641e, b8b5a57 | sim (versão antes das correções) |
| `col-1` Colombiano | 101 (1948–2025) | 22.512 | 42 | 3f5c1d0; correções b8d739d, d6bec05 | sim (versão antes das correções) |
| `par-1` Paraguaio | 134 (1906–2026 Ap.) | 7.823 | 50 | dc2b360, 9d1ca3b, 0b793ba; correções 4583f7e, a22c1ff | sim (versão antes das correções) |
| `per-1` Peruano | 109 (1912–2025) | 17.318 | 167 | 9d1ca3b, 0b793ba; correções 55c7066, 70d8caf | sim (versão antes das correções) |
| `ecu-1` Equatoriano | 68 (1957–2025) | 14.175 | 63 | 0b793ba; correções 4577457, cf612c6 | sim (versão antes das correções) |
| `bol-1` Boliviano | 94 (1950–2025) | 8.563 | 77 | 9ed3dcd | sim |
| `ven-1` Venezuelano | 106 (1921–2025) | 13.580 | 108 | 35dc0a2; leitor comum 415911b; cf612c6 | sim (versão de 22/11) |
| `uru-copa` Copa AUF Uruguay | 4 (2022–2025) | 221 | 100 | 1fe6d99 | não |
| `par-copa` Copa Paraguay | 7 (2018–2025, sem 2020) | 296 | 110 | e31a932 | não |
| `ecu-copa` Copa Ecuador | 5 (1970, 2018/19–2025) | 208 | 80 | e216792 | não |
| `col-copa` Copa Colombia | 21 (1950-51, 1952-53, 1956-57, 2008–2025) | 2.441 | 58 | 3683817 | não |
| `arg-copa` Copa Argentina | 15 (1969, 1970, 2011/12–2025; só a fase final) | 952 | 174 | 1dbc701 | não |
| `chi-copa` Copa Chile | 45 (1958–2025, com buracos) | 3.497 | 174 | 683177b | não |
| `ven-copa` Copa Venezuela | 66 (1932–2025, com buracos) | 1.397 | 161 | 025eb7f | não |

Os números de gols, cartões, conferência e cobertura estão no `README.md` da documentação. Com isso, as 1ªs divisões
da América do Sul estão todas coletadas (a do Brasil é de outros agentes).

## 3. De onde continuar (pendências, em ordem)

**Revisão de 03/12/2026: plano `docs/revisao/plano-coleta-sulamerica.md` FECHADO em 09/12 (a `par-2` veio depois)** (137 ids; a
correção de cada um está no `docs/revisao/achados.csv`, depois de "SUGESTÃO:"). Ordem: "Antes da próxima coleta", depois
"Errado no ar", depois cada competição de cima para baixo. Depois de cada bloco: reimportar, `testar_carga.py`,
`documentar.py` e escrever os ids corrigidos no fim de `docs/coleta/pedidos-sulamerica.md`.
- **04/12: bloco "Antes da próxima coleta" feito e no GitHub (e71b7f4e).**
- **04/12: bloco "Errado no ar" feito e no GitHub (545ad864).** Ids no fim de `pedidos-sulamerica.md`.
  Mecanismos novos: `SOMA_TABELAS` (col-1 1986 e 1988, bol-1 1994: soma das tabelas da RSSSF de cada fase quando faltam
  jogos), `SAIRAM` e `EMPATE_POR_SALDO` (arg-1), `CALCULADA` (uru-1), `VICE_DECIDIDO`/`OBS_VICE` e vice = finalista de
  1977-1999 (bol-1, D-54), `CAMPEAO_DECIDIDO` (ecu-2 1988), `BONUS_NA_TABELA` (chi-1 1969/1970); nas copas, a fase final de
  pontos vai pela tabela dela. Abertos: CH-007 e CO-004 (sem fonte).
- **04/12: resto do plano, Colombiano e Chileno, no GitHub (b9cdb42f).** Ids no fim de `pedidos-sulamerica.md`.
  Novos: `_grupos_pelos_jogos` (col-1), "Cuadrangular A" como grupo na Wikipédia, `rebaixados_hist()` e `REBAIXADOS`
  (chi-1), `ajustes_publicados` junta tabelas de grupo.
- **04/12: Argentino, Bolívia e Venezuela, no GitHub (92fc5919).** Novos: `FECHA_2016` (ven-1: cada torneio com o seu
  playoff), `NAO_OFICIAL` e coluna `oficial` (ven-1, D-47). Próximo: 2ªs divisões (arg-2, ecu-2, uru-2, col-2), ecu-1,
  par-1, uru-1, per-1 e as copas. O que mudou:
  - `rsssf_sul.py`, datas: mês por extenso ("August 13", `_mes` só aceita começo de nome de mês: "Junior" não é junho);
    colchete que fecha na linha de baixo e "[Apr 24, Estádio]" (`_colchete_de_data`; "[Julio 60; Marzán 40]" é linha de
    autores); ano escrito fora da temporada vale só para a linha; temporada aaaa/bb: julho a dezembro em `ano_ini`, o resto
    em `ano_fim` (`por_mes`; as copas usam `por_mes=False`, a ordem da página); temporada de um ano: vira o ano só com até 3
    meses de distância ("[Nov 1]" -> "[Mar 12]" é a 2ª zona); copas: fase nova sem data não herda a data
    (`data_por_fase`). Resultado: nenhum jogo nem placar mudou; datas fora da temporada (revisao/SAB/datas_ano_errado.py)
    arg-2 2.000 -> 135 (1928, que terminou em 1929), ven-1 559 -> 0, arg-1 926 -> 612 (1922-1930, temporadas que terminaram
    no ano seguinte, com acerto próprio no importar).
  - `ordem_final.py` (novo), classificação pela D-02: tabela publicada só com todos os jogos da edição
    (`tabela_da_edicao`); senão calculada: campeão, vice, fase alcançada, ordem da fase final de liga com grupos
    (`ordem_fases`; quadrangular é fase de liga mesmo onde o `eh_mata` o põe fora da conferência), pontos da campanha;
    `notas_rebaixamento` ("Relegated" da página; "to Relegation Group" e "Relegation Playoff" não são queda);
    `ajustes_publicados` (punição da tabela, chi-1); `vencedor` e `aplica_desempates` (gols, pênaltis, gol fora). Usado em
    arg-2, bol-1, chi-1, col-1, col-2, ecu-1, ecu-2, uru-2 e ven-1 (ainda não em arg-1, par-1, per-1, uru-1).
  - copas (`copa_rsssf.py`): vencedor da disputa do 3º lugar em 3º; relatório lista os placares diferentes da ESPN.
  - `outras_fontes.casar()` das 10 ligas: sem lado reconhecido não casa; a ligação só fica se o código da ESPN, pela
    maioria das ligações, é o clube do jogo (a mesma função está copiada em ligas de outros agentes: avisado no recado).
  - Pendências que ficaram do bloco: rebaixado do desempate do rebaixamento (antes os dois saíam rebaixados; agora
    nenhum); 1997 Clausura do chi-1 sem os rebaixados da "Overall Table" (ela está só no trecho do Apertura); nomes "2011
    Adecuación" e "2017 Clausura" da bol-1 (só o ano foi corrigido); datas da Wikipédia nas copas (CHICOPA-002,
    VENCOPA-001: hoje ficam vazias).
- **08/12: 2ªs divisões (arg-2, ecu-2, uru-2, col-2), no GitHub (c2307357).** Ids no fim de `pedidos-sulamerica.md`.
  Novos: troca `None` no `CONSERTA_TEXTO` da arg-2 apaga a linha toda (jogo repetido; o `documentar.py` mostra "linha
  apagada"); grupo "Interzonal" por faixa de linhas e cópia interzonal fora no `conferir` (arg-2 1996/97); vice da lista
  quando a edição só tem o campeão (ecu-2 pela RSSSF; uru-2 pela tabela de temporadas da Wikipédia es, `lista()` em
  `campeoes_wiki.py`); campo `torneio` na col-2 (2025-I e 2025-II saem da mesma página, sem o prefixo da fase);
  `VICE_DECIDIDO` e `OBS_CLASSIF` na col-2 (2002); ecu-2 vai até 2026 (`baixar_wikipedia.py 2026`); "Leones de Atuntaqui"
  junta os três Leones do Equador (ok 08/12). Esperam: arg-2 2026
  (final do reducido em 12 e 19/12) e col-2 2026 (temporada fechou em 08/12). Próximo: ecu-1, par-1, uru-1, per-1 e as
  copas.
- **08/12: Equatoriano, Paraguaio, Uruguaio e Peruano, no GitHub (ea329d18).** Ids no fim de `pedidos-sulamerica.md`.
  Novos no `rsssf_sul.py`: `_DATA_LOCAL` (data com o local antes, "[Cusco, Apr 11]", no título ou em linha própria) e a
  fase nova zera a rodada (mata-mata sem rodada herdada). par-1: `_estadio` com uma grafia por estádio (`_ESTADIO_IGUAL`).
  per-1: `PONTOS_ES` (pontos da es por clube, 2022) e `ranking_liga` devolve os números da linha (pontos de 1912). uru-1:
  CORRIGE aceita "data". Próximo: as copas.
- **09/12: Copas, no GitHub (06a9971b).** Ids no fim de `pedidos-sulamerica.md`. Novos no `copa_rsssf.py`: pênaltis da
  nota ("4-5pen") nas colunas, vencedor nos pênaltis sem placar na observação, `ordem_fases` na edição, classificação pelas
  tabelas publicadas (somadas) nas edições sem jogos. Correções de placar pelas `trocas` da edição, com a fonte na
  observação (`_CORRIGE_RSSSF` na col-copa e na arg-copa; `_PEN_WIKI` na chi-copa). Abertos: datas da Wikipédia nas
  edições modernas da chi-copa e da ven-copa (páginas por baixar). Com isso o plano da revisão de 03/12 está feito, fora
  os que pedem 3ª fonte, os que esperam 2026 (arg-2, col-2) e os do agente 1.
- **09/12: datas da Wikipédia nas copas, no GitHub (6f1dc428).** `datas_wiki_copas.py` (novo) e o campo `datas_wiki` da
  edição: 174 datas na ven-copa e 47 na chi-copa, só em jogos sem data (mesmo mandante, visitante e placar).
- **09/12: `par-2` coletada (escopo A, ok do Guilherme em 09/12).** Recado no fim de `pedidos-sulamerica.md`; detalhe no
  item D6 abaixo. Junto: cidades de 8 clubes na `par-copa` (Wikipédia dos clubes; Benjamín Aceval é de Villa Hayes).
  Próxima: `ven-2` (escopo antes), **mas só depois que o agente de revisão rever tudo (pedido do Guilherme, 10/12)**.
- **10/12: Marte Atlético em Luque na par-1 (e na par-2).** Só o `clubes.csv` das duas muda.
- **11/12: parecer da revisão de 10/12 (`docs/revisao/reconferencia-2026-12-10.md`).** Ordem dada pela revisão: 1) regressões, 2) código comum, 3) notas das decisões, 4) altos que restam; depois o resto dos abertos e a par-2; só então a `ven-2`. Bloco 1 (regressões) no GitHub (0633c0d5). Blocos 2 e 3 feitos (leitor de datas: intervalo, texto depois da data, "[dates?]", fase nova sem herdar data; D-02 no par-1, uru-1 e per-1 1981/1983; "Relegation Playoff" não é queda em todas as ligas; rebaixados da par-2 pela Wikipédia; notas D-26, D-29 f, D-54, D-18 a), mais PE-003, VEN1-001, PAR2-004 e PAR2-005 do bloco 4; detalhe no fim de `pedidos-sulamerica.md`. Falta do bloco 4: CO-004 (1966 sem fonte), CH-007 (3ª fonte); aberto novo: D-02 no per-1 2002-2023 e no arg-1. Novo: `ordem_fases` deixou de depender da ordem de um `set`; heredoc do Bash vira `\b` em backspace: patch de regex sempre por arquivo (Write) e conferir caracteres de controle.
- **15/12: parecer de 10/12, par-2 e parte do resto.** Blocos 2 e 3 no GitHub (ae42712e). Feitos: os 15 ids da par-2 (D-68 e D-69 nas observações; Meilicke = General Caballero e C.A.L.T. = Atlético Corrales; Soccerway como 3ª fonte, `coleta/par-2/soccerway.py`, com 112 jogos novos em 2017; tabelas da RSSSF que caíam como repetidas; artilheiros da lista da RSSSF; edição 2026), CHICOPA-003 (campo "resultado penalti" no `wiki_copas.py`; 2011 em fase de pontos), BOL1-012, RC5-026, RC5-027, RC5-032 e RC5-034. No GitHub (558f0bc7). Parte 2 dos abertos (15/12): datas impossíveis (o `rsssf_sul` deixa vazia data que não existe; per-1 1950; o teste do Brasil, `coleta/comum/testar_carga.py`, pega essas), chi-1 2020 (rodadas de fev-mar/2020 com o ano escrito; `acerta_ano` desligado), AR-023, CO-019, CH-014, CH-018, RC4-021, PN4-016, PARCOPA-003, VEN1-009, COL2-003 (col-2 2026), COL2-004, ECU2-006 (parte), ARGCOPA-003. No GitHub (8c2778dd, 16/12). Ficam: 3ª fonte (CO-015, PE-017, CH-013, QU-005, BOL1-013, VEN1-007, ARG2-012, ECU2-005, EC-017, CH-007), trabalho grande (CO-016, CO-020, CO-022, CH-028), CO-004 e ARG2-013 (depois de 19/12); depois avisar a revisão; só então a `ven-2`. Heredoc com aspas (`<<'X'`) e string Python comum também transformou `\b` em backspace (chi-copa): patch de regex só pelo Write.
- **16/12: `ven-2` coletada (escopo A, ok do Guilherme em 16/12).** No GitHub (1cc43352). Recado no fim de `pedidos-sulamerica.md`. Mexeu também na `ven-copa` (só `clubes_copa.py` e o pacote: cidades de 23 clubes; Academia Rey = Barquisimeto SC; TFC Maracaibo = Titanes FC). Próxima: `chi-2` (escopo antes).
- **16/12: `chi-2` coletada (escopo A, ok do Guilherme em 16/12).** No GitHub (7b851971). Recado no fim de `pedidos-sulamerica.md`. Próxima: `per-2` (escopo antes).
- **16/12: `per-2` coletada (escopo A, ok do Guilherme em 16/12; anos com dois campeões em duas edições).** No GitHub (48e96788). Recado no fim de `pedidos-sulamerica.md`. Próxima: `bol-2` (escopo antes).
- **16/12: `bol-2` coletada (escopo A, ok do Guilherme em 16/12; todas as fases da Copa Simón Bolívar, opção 1 do 16/12).** No GitHub (f6d78125). Recado no fim de `pedidos-sulamerica.md`. Com ela a fase 3 (2ªs divisões) fica completa na região. Próxima: fase 4, pela Argentina (escopo com o Guilherme antes).
- **16/12: `arg-3` coletada (fase 4, letra a; escopo A, ok do Guilherme em 16/12: o 3º nível de cada época, 1900-2026, a linha metropolitana da AFA; a letra a da fase 4 vai na região inteira antes das letras b e c).** No GitHub (5a2fdd07). Recado no fim de `pedidos-sulamerica.md`. Próxima: perguntar ao Guilherme se a Argentina segue com a 4ª divisão (Primera C) ou se passa ao 3º nível do Uruguai (ele escolheu o Uruguai).
- **16/12: `uru-3` coletada (fase 4, letra a; escopo A, ok do Guilherme em 16/12: o 3º nível de cada época, 1913-2026).** No GitHub (04970464). Recado no fim de `pedidos-sulamerica.md`. Ficou para trás a Colômbia (10º, antes do Uruguai no ranking): levantar o 3º nível colombiano (escopo antes) e depois o Equador.
- **16/12: `col-3` coletada (fase 4, letra a; escopo A, ok do Guilherme em 16/12: a Primera C, 1991-2010 pela RSSSF e 2021-2026 pela ficha da Wikipédia, quase só campeão e vice).** No GitHub (30414096). Recado no fim de `pedidos-sulamerica.md`. Próxima: `ecu-3` (Equador, 3º nível; escopo antes).
- **22/12: `ecu-3` coletada (fase 4, letra a; escopo A, ok do Guilherme em 22/12: a Segunda Categoría nos anos em que ela foi o 3º nível, 1971-1972, 1974-1982 e 1989-2026; só a etapa nacional).** No GitHub (5bf45d00). Recado no fim de `pedidos-sulamerica.md`. Próxima: `par-3` (Paraguai, 3º nível; escopo antes).
- **22/12: `par-3` coletada (fase 4, letra a; escopo A, ok do Guilherme em 22/12: a Primera B da região de Assunção, 1939-2026; o torneio do interior fica de fora).** No GitHub (492d2db3). Recado no fim de `pedidos-sulamerica.md`. Próxima: `ven-3` (Venezuela, 3º nível; escopo antes).
- **22/12: `ven-3` coletada (fase 4, letra a; escopo A, ok do Guilherme em 22/12: o 3º nível de cada época, 1999/00-2026: Aspirantes, Segunda B, Tercera).** No GitHub (ba650736). Recado no fim de `pedidos-sulamerica.md`. Próxima: `chi-3` (Chile, 3º nível; escopo antes).
- **22/12: `chi-3` coletada (fase 4, letra a; escopo A, ok do Guilherme em 22/12: o 3º nível de cada época, 1981-2026: Tercera División até 2011, Segunda División Profesional de 2012 em diante).** No GitHub (b6c216b1). Recado no fim de `pedidos-sulamerica.md`. Próxima: `per-3` (Peru, 3º nível; escopo antes).
- **22/12: `per-3` coletada (fase 4, letra a; escopo A, ok do Guilherme em 22/12: o 3º nível de cada época, 2006-2026: Copa Perú até 2024, Liga 3 de 2025 em diante; opção B: da Copa Perú, só o mata-mata da Etapa Nacional).** No GitHub (811e84e8). Recado no fim de `pedidos-sulamerica.md`. Próxima: `bol-3` (Bolívia, 3º nível; escopo antes).
- **22/12: `bol-3` coletada (fase 4, letra a; escopo A, ok do Guilherme em 22/12: a Copa Bolivia, 2012-2016; o Interprovincial e as ligas departamentais ficam de fora).** No GitHub (952a1422). Recado no fim de `pedidos-sulamerica.md`. Com ela o 3º nível fica pronto nos nove países; depois, ver com o Guilherme (4º nível e abaixo ou letra b).
- **23/12: `arg-copa-liga` coletada (fase 4, letra b; escopo A, ok do Guilherme em 23/12: a Copa de la Superliga 2019 e 2020, esta abandonada na 1ª rodada e sem campeão, e a Copa de la Liga Profesional 2020-2024; 7 edições).** No GitHub (b536583e). Recado no fim de `pedidos-sulamerica.md`. Próxima: `arg-supercopa` (escopo antes).
- **23/12: supercopas argentinas coletadas (fase 4, letra b; opção B: uma competição por troféu): `arg-supercopa` (Supercopa Argentina, 12 edições, 2012-2019 e 2022-2025), `arg-trofeo-campeones` (8 edições, 2019-2026; 2020 sem campeão; 2026 pela Wikipédia), `arg-supercopa-internacional` (4 edições, 2022-2025) e `arg-copa-campeonato` (2013/14).** No GitHub (f85af3ff). Recado no fim de `pedidos-sulamerica.md`. Próxima: os outros países da letra b, pelo ranking (Colômbia; escopo antes).
- **23/12: letra b dos outros oito países coletada em multiagente (pedido do Guilherme): 13 competições, 65 edições, 912 jogos, 1 clube novo de fato (Pedro Anselmo Bazalar, per-torneo-inca; o teste conta 3, com 2 da per-3).** Pesquisa de escopo e construção em dois workflows (um agente por país; os agentes não commitam). No GitHub (b09e2f83). Recado no fim de `pedidos-sulamerica.md`. Próxima: a ver com o Guilherme (4º nível e abaixo, letra c ou as copas antigas).
- **23/12: pendências (pedido do Guilherme, menos as deixadas por escopo):** 1) importador comum das copas (fonte de cada jogo, `fonte_titulo`; contornos fora) no GitHub (b3df63f7); 2) identidade de clubes (decisões de 23/12): General Velásquez em San Vicente de Tagua Tagua e o de Puchuncaví à parte (Copa Chile 2010); General Caballero de Campo Grande na par-copa (5 jogos) e em Luque, o jogo de 2023 do JLM; Peru: Cultural Santa Rosa = Los Chankas, Alianza Unicachi e ADA Jaén um clube só, Coopsol em três (Coopsol Trujillo com o UPAO, Sport Coopsol, Deportivo Coopsol com o Aviación); Depor FC, vices da col-2 e Morón x Ferro já estavam decididos em 04/12 (só textos); 3) os 25 achados da arg-3 (ARG3-001 a 025; D-153 2014 sem campeão; D-154 2019/20 e Transición 2020 à parte). No GitHub (2c8553c8). Ficam: a 3ª fonte (QU-005, CO-015, PE-017, CH-013, BOL1-013, VEN1-007, ARG2-012, ECU2-005, EC-017, CH-007, CO-004) e os trabalhos grandes (CO-016, CO-020, CO-022, CH-028, ARG2-013).
- **23/12: achados da 3ª fonte e trabalhos grandes (parte final das pendências):** arg-1 QU-005 (1977 e 1989/90 trocadas pela lista de Walter Duer; 1945 e 1954 ficam, jogos completados depois); arg-2 ARG2-013 (2026 inteira pela Wikipédia em espanhol, 670 jogos, ESPN de prova; Godoy Cruz campeão) e ARG2-012 em parte (5 placares de 1938 e 1955); chi-1 CH-007 e CH-013 feitos, CH-028 em parte (17 datas); col-1 CO-004 (1966 com 364 jogos) e CO-015 (2 placares) feitos, CO-016, CO-020 (1562 datas) e CO-022 em parte; per-1 PE-017 (+1 jogo de 1999); ven-1 VEN1-007 (artilheiro de 2023 com 17); bol-1 BOL1-013 e ecu-2 ECU2-005 só explicação; ecu-1 EC-017 (1988 aberto). Testes de carga OK nos 6 pacotes (a arg-1 trava no teste comum por 2 datas de desempate de 1937 e 1939, de antes). No GitHub (3a80a2e9).
- **24/12: parecer de 23/12, parte 1 (código comum, os 8 defeitos repetidos):** leitor de tabela, datas (RC5-150, ARGCL-001, trava de data fora da edição no testar_carga), placar/W.O. (o importador para em linha não lida; 403 listadas em LINHAS_NAO_LIDAS), D-75 e local (parte 1a); fases, Fase final por estrutura e as 26 edições sul-americanas da lista de 67 (parte 1b, ordem_final.py); Wikipédia num módulo comum wikipedia_jogos_sul.py (parte 1c); rebaixados (rebaixados_sul.py) e punições (ajustes_sul.py) nas 2ªs e 3ªs (parte 1d). Nenhum campeão mudou; vices novos: chi-2 1984, 1985, 1986, 1988, per-2 1995, 2011, 2012, uru-2 1998, uru-3 2026. Ids no recado de 24/12 em pedidos-sulamerica.md. Testes de carga OK nos 52. No GitHub (8c115538).
- **25/12: parecer de 23/12, parte 2 (decisões D-195 a D-209 e altos por competição; 5 agentes em paralelo, um por país, sem tocar no código comum):** Chile (D-198 O'Higgins Braden 1954; D-199 1946, 1950, 1951 e a División de Ascenso; D-200 Deportes Santa Cruz; D-201; CHI2/CHI3), Peru (D-206 Ayacucho 2008; D-207 Hijos de Yurimaguas; per-2 1930 e 1933 com 12 clubes novos; Pirata FC; Deportivo Moquegua; '_' dos autores), Venezuela e Equador (D-196 Torneo de Ascenso 2006; D-197 2016-2018; D-202 Milagro 1977; D-203 coluna oficial; homônimos da ecu-3), Colômbia, Paraguai e Bolívia (D-204 1992 e 2002; D-205 El Cerrito 2000; D-208; D-209; Real Trópico 2012), Argentina e Uruguai (D-195 `arg-copa-superliga`). Ids no recado de 25/12 em pedidos-sulamerica.md. No GitHub (e9465198).
- **26/12: parecer de 23/12, parte 3 (altos que faltavam, D-228, médios e baixos):** código comum (D-228: intervalo de datas = sem data + "data entre ..."; local, autores de 2ª fonte, artilheiros_fontes e corrige nas copas; ordem_final.ordem_rebaixamento; CHI2-024); altos VEN2-001/003/005 (002 em parte), URU3-001 a 005, CHI3-006; médios e baixos dos 9 países; RC5-137 (desempates fora da campanha em bol-1, ven-1, arg-2, col-2, uru-2). REGRA de 25/12: campeão, vice e títulos só com ok do Guilherme antes (perguntas e respostas em pedidos-sulamerica.md, 25 e 26/12). Ids no recado de 26/12. No GitHub (9b13dd49).
- **29/12: parecer de 23/12, parte 4 (reconferência):** CO-015 (2018 Medellín 2-2 Tolima, El Comercio), RC5-149, RC5-152 (col-copa 2011-2012 com cidade, hora e público), ARG3-020 (nota nos sem data), QU-005 (REGRA: jogo suspenso e completado depois = data do início + nota "suspenso em ... e completado em ..."; 171 jogos em arg-1/2/3), ARG2-012 em parte (52 datas pela es com o site do Almagro; placares sem 3ª fonte). O parecer de 23/12 está todo tratado. No GitHub (c91955e2).
- **30/12: reconferência de 29/12 (os 4 altos, D-257 a D-260, médios e baixos):** RC5-417 (`rebaixados_sul` pela fase regular da edição seguinte), VEN2-002, VEN2-004, URU3-005 (D-260: vice Sportivo Bella Italia); código comum: D-257 (`copa_rsssf._intervalo_ida_volta`), D-259 (`rsssf_sul.data_suspenso`/`suspenso`, RC5-421, RC5-394), RC5-413 (`rsssf_sul._data_na_nota`), RC5-407 ("awd" sem gols com vencedor = "wo", 152 jogos em 13 ligas), D-247 (pontos por jogo em `ordem_final.chave`, RC5-408), `ordena_desempates` no `ordem_final` (RC5-405), `linha_tabela` com pontos negativos; por liga: RC5-388 a 393, 395 a 404, 406, 410 a 420, CHI2-025, D-258 (par-2 2011). Detalhe e partida_id (RC5-409) no fim de `pedidos-sulamerica.md`. No GitHub (95cd0159).
- **30/12: parecer de 30/12 (a ordem restrita, D-263, e os 5 altos):** REGRA da ordem no `ordem_final`: fase alcançada; pontos por jogo (`por_jogo`) só com fase de grupos completos de tamanhos diferentes que todos do nível jogaram; a disputa do 3º decide o 3º (`fases.terceiro`); a tabela da página vale dentro da fase alcançada (D-74, `ordem_publicada`: col-2 Tabla de reclasificación, per-3 Tabla Acumulada); desempate saldo e gols pró. Altos RC5-454, 455, 456, 461, 462; RC5-457, 458, 463, 464 (bol-2 2020, e o RC5-408), 465 (`rsssf_sul.nota_em_coluna`), 466 a 470, 407 e 421 (o resto); `copa_rsssf._autores_da_perna` (RC5-459); desempates fora da campanha também na per-1; per-1 1991-0030 pela Wikipédia (Guilherme, 30/12); arg-1 1968 e 1976 sem os jogos escritos duas vezes (508 ids trocam). Detalhe no fim de `pedidos-sulamerica.md`. No GitHub (d7c68337).
- **30/12: recado da revisão de 30/12 (3º):** pódios RC5-474 (arg-2 1932, jogo anulado = n/p), RC5-475 (desempate pela média de gols: REGRA `fases.desempate = "media"` só nas edições em que a página fala em goal average, `MEDIA_DE_GOLS` na arg-1 e arg-2; arg-2 1959 pela `ORDEM_DA_PAGINA`), RC5-476 + D-267 (per-1 1931 e 1933 pela tabela oficial com o bônus das reservas; o bônus é fracionário e fica na observação), RC5-477; REGRA D-268/D-292 (`ordem_final._fases_comuns`: contam só as fases que todos jogaram, quando as que nem todos jogaram ficam abaixo); RC5-494 a 504 (rsssf_sul nas notas, RC5-499; gols de campo na classificação, RC5-500). Detalhe no fim de `pedidos-sulamerica.md`. No GitHub (76d1f5d4).
- **30/12: RC5-564 (recado de 30/12, 4º):** um nome só na ven-3 e na ven-copa para Cenfemaca FC, Atlético Córdoba (Venezuela), Pacairigua SC e Marineros de Margarita (a grafia da fonte; os dois cadastros já estavam no banco). Orinoco SC x Orinoco FC e Deportivo La Fría x Atlético La Fría são clubes diferentes. No GitHub (29166d9b).
- **02/01/2027: recado da revisão de 02/01:** RC5-498 (ordem da página nos empates que batem: arg-2 1941, 1955, 1960, 1962; arg-2 1965 e arg-1 1930 não batem; arg-1 1959 já certo), RC5-589, RC5-590 (uru-1 1965, chi-1 1964, chi-2 1960 e 1967, esta com `empates_da_pagina`), RC5-591 (per-3: fases.csv na ordem das datas), RC5-592 (per-1 1931, 1933, 1934: números da Final Table, `NUMEROS_DA_PAGINA`), BOL2-003 (bol-2 2023 Huayna Potosí -3), CH-028 (chi-1: 791 datas do solofutbol.cl pelo Wayback, `coleta/chi-1/solofutbol.py`; 1951-1957 e 1959 "sem-prova"), D-295 no docstring. No GitHub (bcba5894).
- **02/01/2027: recado da revisão de 02/01 (2º):** RC5-498 (arg-2 1965 pelo `EMPATES_DA_PAGINA`, só nos blocos empatados que batem), RC5-621 (arg-1 1930-0257 W.O. do Sportivo BA; a tabela da página vira a classificação, com os 2 rebaixados dela), RC5-618 (chi-1 1970 final 1970-0340, último id), RC5-619 (chi-1 1967, 1969, 1970: 244 jogos com o mando do solofutbol), RC5-620 (chi-2 1967-0173 Colchagua x Concepción), RC5-622. No GitHub (ec0e20ca).
- **02/01/2027: RC5-623 (recado de 02/01, 3º):** chi-1 1970-0197 e 0223 voltam ao mando da RSSSF; REGRA no `solofutbol.py` (`ESTADIOS`, `casa_do_2o`): não trocar o mando quando o estádio da linha é a casa do visitante (clássico de Santiago e campo neutro das liguillas não barram); 242 trocados. No GitHub (5916145f).
- **02/01/2027: RC5-624 (recado de 02/01, 4º):** chi-1 1967-0162 Deportes Temuco 2-4 Unión Española, em Temuco, pela revista Estadio nº 1264 (memoriachilena; texto em data/coleta/chi-1/estadio/) e o solofutbol; `MANDO_DO_2O` no solofutbol.py. Commit e push pendentes (pedir ok).

**Vale acima de tudo: `docs/coleta/plano-de-coleta.md` (Guilherme, 25/11).** Fases: 1) 1ªs divisões; 2) copas
nacionais; 3) 2ªs divisões; 4) o resto (3ª divisão e abaixo, supercopa e copa da liga, regionais). Sempre na ordem do
ranking abaixo, uma competição por vez, com proposta de escopo e ok do Guilherme antes de começar.

**Ranking (foto fixa de 25/11/2026):** ranking FIFA masculino de 18/11/2026, o que valia em 25/11 (o próximo sai em
16/12/2026), só com os países da CONMEBOL. Fontes:
[FIFA (nota de 18/11)](https://inside.fifa.com/en/news/coca-cola-mens-world-rankings-november-2026-morocco-canada),
[ESPN top 50](https://www.espn.com/soccer/story/_/id/46664763/fifa-mens-top-50-world-rankings) e
[Global Football Rankings](https://globalfootballrankings.com/rankings/fifa-world-ranking/men) (posições de 50 em diante).

| # | País (posição FIFA) | Fase 1: 1ª divisão | Fase 2: copa | Fase 3: 2ª divisão |
|---|---|---|---|---|
| 1 | Argentina (2º) | pronta `arg-1` | pronta `arg-copa` | pronta `arg-2` (no GitHub, 02/12) |
| 2 | Brasil (7º) | agente 2 | agente 2 | agente 2 |
| 3 | Colômbia (10º) | pronta `col-1` | pronta `col-copa` | pronta `col-2` (no GitHub, 02/12) |
| 4 | Uruguai (20º) | pronta `uru-1` | pronta `uru-copa` | pronta `uru-2` (no GitHub, 02/12) |
| 5 | Equador (24º) | pronta `ecu-1` | pronta `ecu-copa` | pronta `ecu-2` (no GitHub, 02/12) |
| 6 | Paraguai (31º) | pronta `par-1` | pronta `par-copa` | pronta `par-2` (09/12) |
| 7 | Venezuela (50º) | pronta `ven-1` | pronta `ven-copa` | pronta `ven-2` (16/12) |
| 8 | Chile (51º) | pronta `chi-1` | pronta `chi-copa` | pronta `chi-2` (16/12) |
| 9 | Peru (52º) | pronta `per-1` | sem copa (decisão de 24/11) | pronta `per-2` (16/12) |
| 10 | Bolívia (79º) | pronta `bol-1` | sem copa (decisão de 24/11) | pronta `bol-2` (16/12) |

**Fase 4 (decisão de 16/12):** a letra a (3ª divisão e abaixo) na região inteira, pelo ranking, antes das letras b
(supercopa, copa da liga) e c (regionais). Argentina: `arg-3` pronta (16/12). Uruguai: `uru-3` pronta (16/12). Colômbia: `col-3` pronta (16/12). Equador: `ecu-3` pronta (22/12). Paraguai: `par-3` pronta (22/12). Venezuela: `ven-3` pronta (22/12). Chile: `chi-3` pronta (22/12). Peru: `per-3` pronta (22/12). Bolívia: `bol-3` pronta (22/12): o 3º nível está pronto nos nove países.
**Letra b (decisão de 23/12, escopo A):** só as modernas agora, uma por vez: Argentina `arg-copa-liga` e `arg-copa-superliga` prontas (23/12; separadas em 25/12 pela D-195 B;
Copa de la Superliga e Copa de la LPF, 2019-2024); as supercopas prontas (23/12; opção B, recomendação aceita pelo
Guilherme: uma competição por troféu, como a AFA conta os títulos): `arg-supercopa`, `arg-trofeo-campeones`,
`arg-supercopa-internacional` e `arg-copa-campeonato`. Os outros oito países (23/12, multiagente pedido pelo Guilherme;
escopos aprovados de uma vez, tudo como recomendado): `col-supercopa`, `uru-supercopa`, `ecu-supercopa`,
`par-supercopa`, `ven-supercopa`, `chi-supercopa`, `chi-copa-liga`, `per-copa-liga`, `per-copa-bicentenario`,
`per-torneo-inca`, `per-supercopa` (Copa Federación 2012 + Supercopa Peruana 2020), `bol-copa-liga` (a decisão de 24/11,
Bolívia sem copa, continua) e `bol-torneo-play-off`. A letra b moderna está completa na região. Ficam para depois, com
as copas antigas: a Supercopa Ecuatoriana 1969, a Copa de Campeones 1965 (Venezuela), o Torneo Intermedio 1993 (Peru),
as copas antigas do Paraguai e do Uruguai e a ecu-copa-liga (1ª edição em 2027); a Copa de la Liga AUF 2026 é amistoso
de verão e fica de fora. As copas antigas da AFA (Copa de Honor, Copa de
Competencia, Copa Ibarguren, Copa Escobar, Copa Suecia...) ficam para depois, como competições à parte.

Fases 1 e 2 terminadas na região. Antes da fase 3: fechar a D5b (abaixo) no que tiver fonte acessível; o que depender de
jornal ou arquivo fica anotado como limite de fonte.

**Lista completa das pendências (levantada em 24/11 a pedido do Guilherme, para nada ficar para trás).** Os itens 1 a 6
abaixo são o histórico; o que está em aberto é esta lista.

- **A. Do agente 1 (banco e site):**
  - A1. Recarregar 7 ligas que estão no banco numa versão anterior às correções de 23-24/11: `uru-1`, `chi-1`, `col-1`,
    `par-1`, `per-1`, `ecu-1`, `ven-1` (jogos no banco x pacote em 24/11: uru 12.464 x 12.456, chi 22.601 x 22.586,
    col 22.788 x 23.418, par 7.865 x 7.823, per 17.316 x 17.318, ecu 14.195 x 14.175, ven 13.582 x 13.580). `arg-1`,
    `bol-1` e as 7 copas estão iguais. Pedido registrado em `docs/coleta/pedidos-sulamerica.md` (24/11).
  - A2. Opcional: recarregar `par-copa`, `ecu-copa`, `col-copa` e `chi-copa` (só a coluna `nomes_fonte` do `clubes.csv`).
- **B. Da revisão:**
  - B1. `docs/revisao/achados.csv` ainda marca "aberto" cerca de 190 ids da América do Sul já corrigidos (recados com os
    ids em `pedidos-sulamerica.md`). Reconferir depois da recarga (A1) e fechar. O arquivo é da revisão: não mexer.
  - B2. Nunca revisados: `bol-1`, `ven-1` e as 7 copas.
- **C. Decisões do Guilherme:**
  - C1. RESOLVIDA (24/11, "pesquise e veja o que acha"): o Atlético Zulia é o Unicol renomeado (páginas da RSSSF de
    1995/96 e 1996/97, Wikipédia em espanhol, ForoVinotinto; a ULA jogou o Torneo de Promoción de 1997 ao mesmo tempo).
    `clubes_ven.py`: Unicol e Atlético Zulia viram "Atlético Zulia" (Maracaibo); título de 1997/98 e vice de 1996/97
    saem da Universidad de Los Andes. `ven-1` e `ven-copa` reimportados.
  - C2. RESOLVIDA (24/11): a Bolívia fica de 1950 em diante, como está.
  - C3. RESOLVIDA (24/11, ok do Guilherme: fica como está, Galicia em 1970 e 66 edições; nota na observação da edição). Edições: 66; o anexo da Wikipédia e a lista da RSSSF contam as
    mesmas 66, e o "63" não aparece em nenhuma fonte. 1970: a RSSSF (jogos da final 2-0 e 1-1, tirados de três jornais de
    Caracas, e a lista de campeões) e a página do Deportivo Galicia na Wikipédia em inglês dão o Galicia; a Wikipédia em
    espanhol (lista, anexo, texto e palmarés do Galicia e do Deportivo Miranda) e a lista da Wikipédia em inglês dão o
    Deportivo Italia, com os mesmos placares e sem citar jogo. Decidido: fica como está (Galicia, pelos jogos), com a
    divergência registrada.
- **D. Trabalho do agente 4 (quando o Guilherme mandar):**
  - D1. FEITO (24/11), pesquisa de 3ª fonte:
    - QU-005: só River 1-0 Boca de 1945 tinha 3ª fonte (vai para 29/07); as outras 4 datas ficam e estão nas
      EXPLICACOES do arg-1.
    - CO-015: América 2-2 Once Caldas (2001) confirmado pela FutbolRed, fica; os "6 jogos com a ESPN" da revisão não têm
      lista e o relatório não mostra placar diferente da ESPN (pedir a lista à revisão, se ainda valer).
    - CO-004 (1966) e CO-006 (1986, 1988): sem fonte (Wikipédia baixada de novo, igual); nas EXPLICACOES do col-1.
    - CO-022: `esperados()` não soma de novo as fases quando a tabela é a do ano inteiro (1963, 1969-1979, 1988...) e o
      "o erro é desta tabela" só quando a outra tabela cobre os mesmos jogos (de 107 para 11); EXPLICACOES do col-1
      deixou de ser vazia.
  - D2. FEITA (24/11, ok do Guilherme): `rsssf_sul._continuacao` junta as linhas dos autores até o "]" (no máximo 3;
    sem o "]" não junta). +19.060 gols com autor nas 9 ligas; restam os "outros formatos" abaixo. Conferência de antes: O `rsssf_sul.ler` só guarda a 1ª linha dos autores
    ("[A 9, B 68;" e perde "   C 87]"); a conta não fecha com o placar e o jogo fica sem nenhum autor (texto em
    `partidas.gols_texto`). Nos pacotes das 9 ligas: 5.214 jogos com autores não separados, dos quais 3.766 com a lista
    cortada (texto termina em "," ";" ou "/"): arg 19, uru 998, chi 322, col 169, par 505, per 361, ecu 123, bol 1.187,
    ven 82. Correção: juntar as linhas de continuação no leitor comum (como o `_autores_inteiros` das copas) e reimportar
    as 9 ligas. Os outros 1.448 têm outros formatos (sem ";" entre os times, "53'", "og." etc.: arg 332, uru 76, chi 24,
    col 86, par 65, per 487, ecu 24, bol 335, ven 19).
  - D2b. "Outros formatos" de autores FEITOS em parte (24/11): +3.767 gols com autor; restam 688 jogos sem separar
    (arg 183, uru 125, per 105, col 88, bol 57, par 51, chi 34, ecu 25, ven 20), quase todos com nota ou duas colunas
    emendadas no texto, autor "?" ou formato único. Mudanças nos `autores.py`: `bol-1` (2ª leitura "G. Galindo 2" =
    quantidade; data grudada no fim; parêntese sem par), `per-1` (minuto "36´(pk)" sem vírgulas, "/" entre os times, gol
    contra do lado do time do jogador, notas grudadas), `arg-1` ("76' and 78' (p) Gancedo", "/" entre os times, divisão
    pelo placar quando as colunas vêm emendadas, `_pelo_placar`), `uru-1`, `par-1`, `ecu-1` ("/" entre os times).
  - D3. CONFERIDA (24/11): o formato "Alario 11m pen / Musto 26m" que o `coleta/arg-1/autores.py` não separa só aparece em
    3 jogos da liga (1906, 1961, 1963); entra junto com os "outros formatos" da D2.
  - D4. FEITA (24/11) no `bol-1` (27 linhas) e no `ven-1` (33 linhas): `classificacao()` põe no fim os clubes com jogos fora da tabela da fonte (mesma
    posição para a mesma fase). Era o pedido do agente 1 (22/11): classificação final de `bol-1` com todos os
    clubes com jogos em 1960, 1976, 1990, 1993 e 1994; talvez também nas edições incompletas do `ven-1`.
  - D5. FEITA (25/11) nos jogos que a Wikipédia em espanhol traz. Leitor novo `coleta/comum-sulamerica/wiki_copas.py`
    (`tabela_jogos`, `partidos`, `tabela_modulo`; fonte `wiki-es_<chave>:<linha>`); páginas em `data/coleta/<copa>/wikipedia/`.
    - `chi-copa` 3.497 -> 4.034 jogos (+21 clubes): grupos de 2013/14, 2014/15, 2015 e 2025 (29 -> 125 cada); 2022
      (13 -> 91: fases 1 a 3 e oitavas, com os anexos `es_2022_tercera` e `es_2022_octavos`); 2023 (13 -> 88: 2ª fase
      preliminar e fase regional, anexos `es_2023_fase1` e `es_2023_regional`; a "final" regional da RSSSF virou
      "Fase regional: final"). Nos grupos de 2013/14 e 2014/15, 4 e 2 clubes ficam com 1 gol de diferença da tabela da
      RSSSF (conflito entre as fontes; ficam os jogos da Wikipédia).
    - `ecu-copa` 208 -> 274 jogos (+31 clubes): 2024 e 2025 (17 -> 50 cada: primeira fase, segunda fase e 16-avos).
    - `ven-copa` 1.397 -> 1.457 jogos (+4 clubes: Academia Rey, Deportivo Miranda, Héroes de Falcón; AIFI = Fundación
      AIFI): fase de grupos de 2024 (15 -> 75; 10 grupos de 3, sem datas). O "Deportivo Anzoátegui" da RSSSF em 2024 é o
      Anzoátegui FC (2021) da Wikipédia: regra da copa de 2021 em diante.
    - Sem fonte: Copa Chile 1984-1986 (a Wikipédia só tem a tabela dos grupos e o mata-mata, que a RSSSF já dá).
    - Regressão achada e corrigida: a arg-copa não tinha sido regerada depois dos "outros formatos" do `arg-1/autores.py`.
      Agora `eh_autores` recusa colchete que é só data ("[Mar 26 Th]", 5 jogos de 2014/15 que tinham "gol" falso) e
      `_lado` lê "Alario 11m pen, 40 m pen" (finais de 2015/16 e 2016/17 e 3 gols de 1961 no `arg-1`).
  - D5b. FEITA (25/11) no que tinha fonte: ESPN nas copas.
    - `coleta/comum-sulamerica/baixar_espn_copa.py <liga> <slug> <anos>` grava `data/coleta/<copa>/espn/<liga>_<ano>.json`
      (cache por dia em `data/cache/espn-sulamerica/<liga>/`; cada jogo leva a `temporada` da ESPN). Ligas: `chi.copa_chi`
      (2014-2025), `col.copa` (2014-2025), `arg.copa` (2011-2025). A Copa Venezuela não está na ESPN.
    - `copa_rsssf.py`: `Copa.espn` (`espn_arquivos(slug, liga)`), `Copa.fuso` e `Copa.espn_corrige`. Casamento em 3
      passadas, cada jogo da ESPN uma vez só: 1) clubes, mando e placar iguais (data até 1 dia, se houver); 2) com data:
      mando invertido ou um só clube reconhecido; 3) mesmo par e mesmos gols de cada um, data até 15 dias. A edição usa a
      temporada da ESPN com mais jogos iguais aos da fonte (pelo menos 10%, mínimo 3). Dos jogos casados vêm hora,
      estádio, cidade, público e o id `espn:` no `fonte_id`.
    - Com `espn_corrige` (Chile e Colômbia): a data da ESPN vale mais quando difere mais de 1 dia (a fonte dava o começo
      da rodada; nota "data pela ESPN" na observação) e o mando também, só no mata-mata e com estádio da ESPN (a Copa
      Chile 2017-2018 da RSSSF põe o mesmo clube como mandante nos dois jogos do confronto; o estádio confirma a ESPN).
      Na Argentina não (campo neutro).
    - Resultado: `chi-copa` 978 jogos ligados, 225 datas novas, 40 datas e 27 mandos trocados; `col-copa` 1.041, 203
      datas novas, 15 datas e 4 mandos; `arg-copa` 746 (só hora, estádio, cidade e público). Sem data agora: chi-copa
      1.296 (era 1.521), col-copa 49 (era 252).
    - Limite de fonte (fica anotado): Copa Venezuela com 12 edições sem jogos (1938, 1949/50, 1959, 1963, 1971, 1972,
      1975, 1983, 1989, 1990, 1992, 1993; o anexo da Wikipédia só tem link para 1963 e 1983, e as duas páginas não
      existem); datas da Copa Chile 1958-1986 e 2009-2013 e da Copa Venezuela (703; sem ESPN); Copa Ecuador 1970 (3).
  - D6 = fase 3 do plano (2ªs divisões), pelo ranking acima. Próxima: `arg-2`.
    - **Escopo da `arg-2` (ok do Guilherme, 25/11, opção A):** a 2ª divisão de cada época, 1899-2025 (cerca de 130
      edições), com o nome que a AFA deu em cada era: Segunda División (1899-1910), Intermedia (1911-1926), Primera B
      (1927-1985), Nacional B / Primera B Nacional / Primera Nacional (1986/87 em diante). Nos anos de ligas rivais
      (1912-1914, 1919-1926, 1931-1934), uma edição por liga ("1912 Asociación", "1912 Federación"). 1899-1926: só
      campeão ou tabela, quando não houver jogos. Times reservas campeões entram como clube à parte ("River Plate
      (reservas)"), sem somar títulos ao principal. A AFA conta a Primera Nacional desde 1986/87; a Primera B antiga
      seguiu como Primera B Metropolitana (hoje 3ª divisão): anotar na observação da competição.
    - **PRONTA e no GitHub (c8fef51f, 02/12/2026); ajuste da promoção no mesmo dia (recado do agente 1).** Código em `coleta/arg-2/` (edicoes, ler_rsssf, clubes_arg2,
      explicacoes, conferir, importar, outras_fontes, campeoes_wiki, ver); páginas em `data/coleta/arg-2/rsssf/`; ESPN
      `arg.2` 2007-2025 em `data/coleta/arg-2/espn/`; listas da Wikipédia em `data/coleta/arg-2/wikipedia/`. Rodar
      `python coleta/arg-2/importar.py` (pacote e `docs/coleta/arg-2.md`) e `conferir.py [-v temporada]`.
      Números: 142 edições (28 sem jogos: 25 só campeão, 3 só tabela), 38.503 jogos, 204 clubes (28 de reservas ou time B),
      23.849 gols com autor, 41.134 cartões (ESPN), 8.063 jogos com a ESPN. Conferência: 42 edições
      fecham, 64 com divergência explicada (quase toda de 1 gol ou de um jogo que falta na página), 8 com jogos e sem
      tabela. Campeão: 2 divergências com a Wikipédia em inglês (1906 reservas x time principal; 1970 Morón x Ferro:
      D-26, Ferro campeão, Almirante Brown vice, Morón com nota); 2014: a Wikipédia não dá campeão (os 10 primeiros subiram). Teste de carga OK.
      Mecanismos próprios: `Edicao.zonas` (fase e grupo por faixa de linhas, para zonas sem título reconhecível e grupos de
      desempate com rodadas), `Edicao.reservas_exceto` (1934 Liga), `Edicao.retirados` (1931: jogos anulados), reservas
      pela marca "[R]" da tabela, tabelas de uma linha só juntadas (1934 Liga), tabelas "não oficiais"/de média descartadas.
      Ajuste de 02/12 (recado do agente 1): a promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª
      divisão)" (plano, seção 2.2), com os títulos de cada época ("Third and Fourth Promotion/Relegation Playoff" 1999/00-
      2002/03 pelo bloco; "Promotion/Relegation Playoff(s)" sem o nível 2004/05-2006/07 por `Edicao.zonas`); os clubes da 1ª
      ficam fora da classificação. Os playoffs contra a 3ª divisão (fora do escopo) saem: "Playoff to confirm participation"
      e "Reclassification tournament" no `FIM_PADRAO`; os de 1997/98 a 2007/08 pela linha final (`_FIM_N`); 2011/12 até a
      linha 1844. O reducido com título em duas linhas ("Playoff" / "for the Second Promotion Place", 1982-85, 1996/97,
      1997/98) abre o bloco do reducido. Checagem: todo clube com jogo e fora da classificação só joga fase "Desempate".
      Cuidados: `clubes_arg2.py` tira as pastas do arg-1 e da arg-copa do `sys.path` depois do import (os nomes de módulo
      coincidem); patch com regex sempre pela ferramenta Write ou Edit (o heredoc do Bash vira `\b` em backspace).
    - Fontes achadas: RSSSF `arg2champ.html` (campeões), `arg2hist.html` (tabelas finais 1935-2006/07), uma página por
      temporada `arg2-YY.html` com jogos de 1927 a 2010 (antes de 1927 só tabelas); ESPN `arg.2` de 2007 a 2025; ogol e
      Wikipédia em espanhol para datas e conferência. Páginas de teste em `data/coleta/arg-2/rsssf/`.
    - **Escopo da `col-2` (ok do Guilherme, 02/12/2026):** Categoría Primera B, 1991-2025 (antes de 1991 não houve 2ª
      divisão nacional). Uma edição por título da lista da RSSSF (`col2champ.html`), 37 ao todo: 1995/96 e 1996/97
      (calendário europeu), 1997 Adecuación à parte, 2021-I e 2021-II. Apertura e Finalización de cada ano são fases da
      edição anual (como no `col-1`). A final extra de 2021 (Huila, campeão de 2020, x Quindío, campeão de 2021-I) é fase
      de desempate da 2021-I, sem título à parte. Fontes: RSSSF (completa 2005-2010 e 2018; parcial 1996-2004; 1991-1995
      só ordem final) e Wikipédia em espanhol (uma página por temporada: base onde a RSSSF não tem jogos, conferência
      onde tem). Sem ESPN (não tem a Primera B). Edições com jogos incompletos entram com aviso no formato.
      Amostras já baixadas: `data/coleta/col-2/rsssf/col2champ.html`, `data/coleta/col-2/wikipedia/es_*.txt`.
    - **PRONTA e no GitHub (e1f4948c, 02/12/2026).** Código em `coleta/col-2/`: edicoes (37; trechos da RSSSF, wiki,
      wiki_fases = fases que vêm só da Wikipédia, tabelas, ranking), ler_rsssf (torneios do ano como prefixo da fase:
      "Copa Concasa I", "Torneo I: Quadrangulares semifinais", "Apertura: Final"; formato "A - B 2-0" da Concasa II;
      'GROUP "A"' com aspas; "Final Ranking" 1991-1998; campeões da col2champ), wikipedia_jogos (cópia da col-1 com pilha de
      tabelas, molde "Partidos" fechado no fim da linha e as fases da Primera B), wiki_tabelas (tabelas "Clasificación"
      das páginas: módulo Football table e tabela wiki; conferência dos anos da Wikipédia), clubes_col2 (regras antes da
      col-copa e da col-1; reservas de 2002; identidade pelo artigo da Wikipédia es), campeoes_wiki (ficha das páginas),
      conferir e importar adaptados, ver, baixar_wikipedia. Rodar `python coleta/col-2/importar.py` e `conferir.py [-v t]`.
      Números: 37 edições (2 sem jogos: 1993 e 1994), 8.260 jogos, 89 clubes (13 reservas de 2002; 42 novos no banco),
      614 gols com autor. Conferência: 17 edições fecham, 17 com divergência explicada (quase toda de 1 gol ou de tabela da
      Wikipédia que não soma), 3 sem tabela (1993, 1994, 1998). Teste de carga OK. Vices: 2002 Alianza Petrolera com o Tolima
      B na nota (D-57 a); 2025 em duas edições, 2025-I e 2025-II (D-48); Depor FC junto com o Atlético FC de Cali também
      na col-copa (D-65 d).
      Cuidados: `clubes_col2.py` tira as pastas da col-1 e da col-copa do `sys.path` depois do import (nomes de módulo
      iguais); a classificação de quem só joga "Desempate" (promoção contra a 1ª, final extra de 2021) fica de fora.
    - **Escopo da `uru-2` (ok do Guilherme, 02/12/2026, opção A):** a 2ª divisão de cada época, 1903-2025: Segunda
      División (1903-1914, reservas da 1ª misturados com primeiros times; 1904 sem torneio), Divisional Intermedia
      (1915-1941; ligas rivais AUF x FUF em 1922-1925 como edições à parte; 1925, 1926 e 1930 sem campeão; 1932-1936 a
      Intermedia da Liga Amateur) e Primera "B" / Segunda División Profesional (1942-2025; 1948 abandonado; 2016 com o
      torneio de transição à parte). Antes de 1942, só o campeão (lista da Wikipédia em espanhol: "Segunda División de
      Uruguay (1903-1914)" e "Divisional Intermedia de Fútbol de Uruguay"). 2026 fica para quando a uru-1 tiver 2026.
      Fontes de 1942 em diante: RSSSF `uru2champ.html` (lista) e as páginas anuais da uru-1 (jogos completos 2010-2025;
      parciais 1996-1998 e 2005/06; só tabelas 1942-1959, 1965, 1969, 1983-1995) e Wikipédia em espanhol
      ("Campeonato Uruguayo de Primera División "B" <ano>": jogos 1942-1955, 1960, 1970, 1993, 1995; "Campeonato Uruguayo de
      Segunda División <ano>": 2005, 2006, 2009-10 a 2026). Sem jogos em nenhuma fonte: quase todo 1956-1992, 1994,
      1999-2004, 2007-2008 (entram com campeão e tabela, quando houver). ESPN `uru.2` existe mas vazia; o ogol só tem a 1ª.
      Amostras em `data/coleta/uru-2/`.
    - **PRONTA e no GitHub (4df9fced, 02/12/2026).** Código em `coleta/uru-2/` (edicoes, ler_rsssf, wikipedia_jogos,
      wiki_tabelas, clubes_uru2, campeoes_wiki, conferir, importar, explicacoes, ver, baixar_wikipedia). A RSSSF tem bem mais
      jogos do que a proposta dizia: 1942-1956, 1965, 1969, 1983-1998 e 2009/10-2025 (o placar com travessão e as linhas
      "A - B  3-0  1-1" de ida e volta não eram contados). Números: 119 edições (52 com jogos; 62 só campeão; 5 só tabela:
      1957-1959, 2005, 2006), 6.108 jogos, 69 clubes (7 novos no banco; reservas do Peñarol e do Nacional de 1909-1910),
      7.607 gols com autor. Conferência: 39 edições fecham, 13 com divergência explicada (1 gol, jogo que falta na página,
      tabela da Wikipédia que não soma), 67 sem tabela. Campeão: as 36 edições com ficha na Wikipédia batem com a RSSSF.
      Teste de carga OK. Mecanismos: linhas de ida e volta com W.O. ("w/o", "o/w") e nota; `_desempates` (o leitor comum
      volta à fase regular no "Round 1" do triangular de desempate); torneio "Competencia" como prefixo (2022-2025);
      `_vitoria_dada` da col-1 ("awarded 1-1 win to X"); "All Results" volta à fase regular; molde {{AUF|X}} e
      {{abreviación|Pts.|...}} na Wikipédia; `Edicao.so_tabelas` (2005, 2006). Cuidado: patch com regex sempre pela
      ferramenta Write ou Edit (o heredoc do Bash vira `\b` em backspace; aconteceu de novo em 02/12).
    - **Escopo da `ecu-2` (ok do Guilherme, 02/12/2026, opção A):** o 2º nível de cada época, 1967-2025, uma edição por
      título da lista da RSSSF (`ecua2champ.html`, até 2024; 2025 pela Wikipédia): Segunda División 1967 (Sierra e Costa),
      1968-1970, 1973 e 1983-1988; Serie B 1971-1982 e 1989-2025 (cada etapa com título é uma edição: 1972, 1974,
      1976-1982, 1989-1992, 2005 Apertura/Clausura, 2006). Cerca de 75 edições. Fontes: Wikipédia em espanhol
      ("Campeonato Ecuatoriano de Fútbol Serie B <ano>" 1971-2018, "Serie B de Ecuador <ano>" 2019-2025, "Segunda
      Categoría de Ecuador <ano>"): jogos 1971, 1972, 1982 (parcial), 2013-2025; tabelas na maioria; RSSSF (páginas
      anuais da ecu-1): jogos 2000, 2002-2010, tabelas 2011, 2012, 2018. Sem jogos: 1967-1970, 1973-1981, 1983-1999,
      2001, 2011, 2012. ESPN `ecu.2` existe mas vazia; o ogol não tem a 2ª. Independiente Juniors (filial do
      Independiente del Valle, vice em 2022) como clube à parte. Amostras em `data/coleta/ecu-2/`.
    - **PRONTA (02/12/2026), no GitHub.** Código em `coleta/ecu-2/` (edicoes, ler_rsssf, wikipedia_jogos,
      wiki_tabelas, clubes_ecu2, campeoes_wiki, conferir, importar, explicacoes, ver, baixar_wikipedia), copiado da uru-2.
      Números: 75 edições (31 com jogos; 36 só campeão e vice; 8 só tabela: Segunda 1983-1988, 2001, 2011), 5.211 jogos,
      83 clubes (17 novos no banco), sem autores dos gols. Conferência: 13 edições fecham, 14 com divergência explicada
      (quase toda tabela da Wikipédia que não bate com os próprios resultados), 48 sem tabela. Campeão: as 19 edições com
      ficha na Wikipédia batem com a RSSSF; 2025 pela ficha (Guayaquil City). Teste de carga OK. Mecanismos: `Edicao.etapa`
      (edição de uma etapa filtra jogos e tabelas pelo prefixo da fase); torneios da RSSSF ("Torneo Apertura", "Second
      Stage (Torneo Finalización)", "Primera Etapa (First Stage)") como prefixo; zonas provinciais da Segunda de 1983-1988
      fora; nome genérico da tabela de 2000 resolvido pela cidade entre colchetes ("Deportivo [Quevedo]"); molde
      "{{Tabla de posiciones equipo|...}}" (2013 em diante) no wiki_tabelas. Próxima: `par-2` (escopo antes).
    - **`par-2` PRONTA (09/12/2026; escopo A, ok do Guilherme em 09/12).** O 2º nível de cada época, 1910-2025, uma
      edição por título de `para2champ.html` (em `data/coleta/par-2/rsssf/`): Segunda División 1910-1917, Intermedia
      1918-1950, Segunda 1951-1963, Primera de Ascenso 1964-1996, Intermedia 1997-2025 (sem torneio em 1912, 1922,
      1932-1936, 1947 e 2020). Código em `coleta/par-2/`, copiado da ecu-2. Números: 107 edições (28 com jogos; 79 sem:
      1910-1997, com 1981 só tabela), 4.527 jogos, 77 clubes, 1.530 gols com autor (RSSSF 2000-2010). Fontes: RSSSF
      (páginas anuais da par-1: 1994 final, 1999 parcial, 2000-2010; tabelas 2011-2019), Wikipédia em espanhol
      ("División Intermedia <ano>" 1998-2025, o anexo de resultados de 2011 e a lista "Campeones por año" do artigo
      "División Intermedia (Paraguay)", única fonte do vice antes de 1998). Conferência: 10 edições fecham, 13 com
      divergência explicada, 84 sem tabela. Mecanismos novos: no leitor da Wikipédia, "Jornada N", coluna "Día", placar em
      link externo, matriz com siglas sem link, `{{Partido}}` numa linha só e `{{partidos|` com "campo = valor|";
      `Edicao.wiki_jogos` (2011: jogos do anexo), `renomeia` (final de 2011 = desempate do título), `classif_tabela`
      (2017: tabela publicada), `parcial` (vai para a observação); `AJUSTE_PONTOS` (pontos tirados sem jogo
      identificável); `_data_repetida` (data de rodada copiada de outra rodada sai); protestos das notas da tabela da
      Wikipédia em `CORRIGE` (2011, 2015, 2016, 2018, 2019). Identidade: Cerro Porteño e Olimpia na 2ª são o de
      Presidente Franco e o de Itá; "12 de Octubre" de 1937 é o de Villa Aurelia e o de 2000 o de Santo Domingo; times B
      campeões como "(reservas)". Pendências na ficha (`documentacao/par-2.md`).
    - **`ven-2` PRONTA (16/12/2026; escopo A, ok do Guilherme em 16/12).** O 2º nível de cada época, 1944-2026: a
      Segunda División amadora de 1944 (venez43.html, só o campeão), o Canarias de 1962 (só a Wikipédia), uma edição por
      título de `venez2champ.html` de 1979 a 2024 (sem torneio em 1983, 1995/96 e 1999/00; o Llaneros "campeão de 1995/96"
      da Wikipédia jogou a 1ª divisão) e 2025-2026 pela Wikipédia. Código em `coleta/ven-2/`: edições e importador copiados da
      col-2; o leitor da RSSSF montado do da ven-1 (mesmas páginas). Números: 48 edições (21 sem jogos), 4.259 jogos, 2.670
      gols com autor (RSSSF 2002/03-2007/08), artilheiros de 2002/03 a 2016 (ficha da Wikipédia). Fontes: RSSSF (seção da
      2ª divisão das páginas anuais da ven-1, 2000/01-2010/11; tabelas de 1991/92-1993/94) e Wikipédia em espanhol
      ("Segunda División de Venezuela <ano>", 2010/11 Clausura e 2011/12-2026). Fora do escopo: Segunda B e Aspirantes (3º
      nível) e as séries mistas com a 3ª ("Torneo de Ascenso y Permanencia" 2005/06, "Promoción y Permanencia" 2012/13-2015).
      Mecanismos novos: matriz de siglas sem link com a diagonal ("X" ou célula pintada) no leitor da Wikipédia; fase pelo
      título mais fundo (`fase_de`), grupo com nome ("Grupo Occidental", "Hexagonal A"); tabela de layout sem "|}" para no
      título seguinte; fase só com tabela entra na campanha da classificação (`so_tabela`, fora da conferência). Times B:
      "(reservas)", também sem o "B" quando o time principal estava na 1ª (`edicoes._RESERVAS`; Caracas 2000-2011).
      Pendências na ficha (`documentacao/ven-2.md`).
    - **`chi-2` PRONTA (16/12/2026; escopo A, ok do Guilherme em 16/12).** O 2º nível de cada época, 1935-2026: Serie B
      (1935-1941) e DIVHA (1943-1949), só com o campeão; Segunda División (1952-1995), Primera B (1996-2024) e Liga de
      Ascenso (2025-2026), uma edição por título (`chile2champ.html` até 2020; historial da Wikipédia depois); 1997 com
      Apertura e Clausura; Transición de 2013 e 2017 à parte. 1974: Santiago Morning (a lista da RSSSF dá o Everton; a
      página da temporada e a Wikipédia, o Santiago Morning). Código em `coleta/chi-2/`: copiado da ven-2, com o leitor da
      RSSSF montado do da chi-1 (coluna de bônus da Copa Polla). Números: 89 edições (22 sem jogos), 14.187 jogos, 80
      clubes, 6.407 gols com autor (RSSSF). Fontes: RSSSF (seção da 2ª divisão das páginas anuais da chi-1: 1952-1983,
      liguillas de 1987-1991, 1996-2013 e o resumo de 2012 em diante) e Wikipédia em espanhol (jogos de 2012 em diante,
      "Local / Resultado / Visita"). Fora: o "Campeonato de Apertura" (1969-1990, sem título) e a copa curta de 1983; a
      Regional e a Tercera das páginas; a "Segunda División Profesional" (3º nível). Mecanismos novos: Apertura e Clausura
      como torneio do ano no leitor da chi-1; "Promotion Group", "Regional/National Stage"; `wiki_fases = "*"` (Wikipédia
      como base, sem o jogo que ela já traz com outro nome de fase); conferência da tabela do torneio inteiro; data sem ano
      em temporada de dois anos (jan-jun no segundo ano). Pendências na ficha (`documentacao/chi-2.md`).
    - **`per-2` PRONTA (16/12/2026; escopo A, ok do Guilherme em 16/12).** O 2º nível de cada época, 1912-2026, uma edição
      por título de `peru2champ.html`: as ligas de Lima até 1972, a Segunda de 1983-1987 e as Intermedias de 1984 e 1985,
      a Segunda Profesional (1988-2018) e a Liga2. Anos com dois campeões (1949, 1986, 1987): duas edições ("1949 I" e
      "1949 II"), sem a ficha da Wikipédia (que dá um campeão só). Fora: a Copa Perú e a Región IX (1973-1983). Código em
      `coleta/per-2/`: copiado da chi-2, com as fases e os torneios do leitor da per-1. Números: 103 edições (74 sem
      jogos), 4.525 jogos (1998-2026), 148 clubes, 2.484 gols com autor. Cortes: as ligas regionais das páginas de 2006,
      2009 e 2020 (Liga Distrital/Superior de Arequipa, base da Copa Perú). Identidade: Olímpico Somos Perú = Olímpico Aurora
      Miraflores; Aviación FAP = Deportivo Aviación, que virou Deportivo Coopsol (decisão de 23/12/2026); "U" de América = Universitario de América (a regra da per-1 casava com
      o Universitario); reservas também com “B” (aspas tipográficas); "II" não é reserva (Juan Pablo II). Pendências na
      ficha (`documentacao/per-2.md`).
    - **`bol-2` PRONTA (16/12/2026; escopo A, ok do Guilherme em 16/12; todas as fases).** O 2º nível nacional, 1989-2026,
      uma edição por título de `bolcuphist.html` (na pasta da bol-1): a Copa Simón Bolívar como torneio de acesso
      (1989-2010, 2016/17 em diante) e a Nacional B (2011/12-2015/16); 2026 pela Wikipédia (San Juan). Fora: a Copa Bolivia
      de 2012-2016 (3º nível), as ligas departamentais (Primera A) e a Simón Bolívar de 1960-1976 (já na bol-1). Código em
      `coleta/bol-2/`: copiado da per-2. Números: 38 edições (9 sem jogos, 1989-1997), 2.485 jogos (1998-2026), 174
      clubes novos (48 só com o departamento), 957 gols com autor. Mecanismos novos: ida e volta na mesma linha com
      pênaltis e as datas das duas pernas (1998-1999; "17-1 w/o": a volta não entra); fases "Segunda/Terceira fase" e as
      três etapas de 2020 em diante (departamental, Segunda Fase, Tercera Fase), com "Fase de grupos" = Segunda fase só de
      2020 em diante (`wikipedia_jogos.ANO`); fases de um trecho só (`FASES_TRECHO`: os mata-matas departamentais de 2024
      ficam "Desempate departamental"); grupos 2026 por departamento ("Beni A") e coluna "Grupo" das listas; chaveamento
      {{Copa}} da Wikipédia (2026, mando presumido); em `wiki_fases = "*"`, em cada fase fica a fonte com mais jogos;
      tabela sem jogo entre os seus clubes fica fora da conferência (grupos só com tabela). Identidade: muitos clubes de
      nome igual (Universitario, Municipal, Libertad, Primero de Mayo, Stormers): o nome com o que vem entre parênteses
      casa antes, e `clubes_bol2.CONTEXTO` põe o departamento pelo grupo ou pela fase; a nota da tabela ("[Tarija]")
      também; as regras da bol-1 casam por prefixo e não valem para esses nomes. Pendências na ficha
      (`documentacao/bol-2.md`).
    - **`arg-3` PRONTA (16/12/2026; fase 4 letra a; escopo A, ok do Guilherme em 16/12).** O 3º nível de cada época,
      1900-2026, uma edição por título de `arg3champ.html` (baixado em `data/coleta/arg-3/rsssf/`): Tercera División,
      Segunda División, Intermedia, Primera Amateur, Primera C e Primera B Metropolitana (1986/87 em diante); ligas rivais
      em 1912-1914 e 1919-1926; 2014 em dois grupos. Fora: o 3º nível do interior (Torneo del Interior, Argentino A,
      Federal A), os Torneos Zonales, os playoffs contra a 4ª divisão e o Torneo Complemento de 2021. Código em
      `coleta/arg-3/`: copiado da arg-2 (mesmo leitor das páginas anuais), com o leitor da Wikipédia da bol-2 para 2012/13
      e 2026. Números: 139 edições (97 sem jogos, 1900-1985), 14.339 jogos (1986/87-2026), 26 clubes novos. Mecanismos:
      `Edicao.zonas` para o reducido e a promoção contra a 2ª divisão onde o título não basta; `TABELAS_FORA`; clubes pelo
      `clubes_arg3.py`, que encadeia o da arg-2 (carregado pelo caminho do arquivo; `CLUBES` é um ChainMap) e corrige os
      homônimos que as regras de cima mandam para o clube errado (Talleres = Remedios de Escalada; Brown = Adrogué;
      Estudiantes = Buenos Aires; Central Córdoba = Rosario; "A. de Quilmes" = Argentino de Quilmes); "III" vira
      "(terceiro time)". Pendências na ficha (`documentacao/arg-3.md`).
    - **`uru-3` PRONTA (16/12/2026; fase 4 letra a; escopo A, ok do Guilherme em 16/12).** O 3º nível de cada época,
      1913-2026, uma edição por título das listas da RSSSF (`uruexchamp.html`: División Extra 1913-1941; `uru3champ.html`:
      Intermedia 1942-1971 e Segunda División Amateur e sucessoras de 1972 em diante; baixadas em
      `data/coleta/uru-3/rsssf/` com as páginas `uru3-*` de 1999 a 2008/09). Fora: OFI e Divisional D. Código em
      `coleta/uru-3/`: copiado da uru-2 (mesmas páginas anuais). Números: 111 edições (81 sem jogos, 1913-1995), 2.840
      jogos (1996-2026), 12 clubes novos, 7.260 gols com autor. `clubes_uru3.py` encadeia o da uru-2 pelo caminho do
      arquivo; a limpeza de módulos do clubes_uru2 tirava os da uru-3 em importação (guardados e devolvidos); `_base` tira
      os prefixos formais das listas ("C:A:", "Club Social y Deportivo", "F.C."). Huracán = Paso de la Arena (1954 em
      diante); Italiano = Deportivo Italiano (1990 em diante). Pendências na ficha (`documentacao/uru-3.md`).
    - **`col-3` PRONTA (16/12/2026; fase 4 letra a; escopo A, ok do Guilherme em 16/12).** A Categoría Primera C: 17
      edições de 1991-2010 pela lista `col3champ.html` (campeão e vice; 1992, 2002 e 2005 "not played") e 6 de 2021-2026
      (torneio amador nacional, sem acesso) pela ficha da Wikipédia em espanhol. Jogos só de 2000 e 2007 (parciais); 2003
      só com a tabela. Código em `coleta/col-3/`: copiado da col-2; `clubes_col3.py` encadeia o da col-2 (times B = "(reservas)";
      Chicó FC de 2000 = Boyacá Chicó). O importar escreve o vice da lista nas edições sem jogos e põe campeão e vice na
      lista de clubes; sem classificação quando o campeão não está nos jogos (2000). Divergências de campeão com a
      Wikipédia (1992, 2000, 2002, 2005) na ficha (`documentacao/col-3.md`).
    - **`ecu-3` PRONTA (22/12/2026; fase 4 letra a; escopo A, ok do Guilherme em 22/12).** A Segunda Categoría nos anos
      em que foi o 3º nível: 49 edições (1971-1972, 1974-1982 e 1989-2024 pela lista `ecua2champ.html`, com o vice; 2025 e
      2026 pela ficha da Wikipédia). Jogos da etapa nacional: RSSSF 2002-2010 (seção do 3º nível das páginas da ecu-1) e
      Wikipédia em espanhol 2011-2026 ("Segunda Categoría de Ecuador <ano>", baixadas em `data/coleta/ecu-3/wikipedia/`);
      os campeonatos provinciais ficam de fora. Números: 49 edições (24 sem jogos, 1971-2001), 3.602 jogos, 220 clubes
      novos. Código em `coleta/ecu-3/`: copiado da ecu-2; fase e grupo da RSSSF por faixa de linhas (`Edicao.zonas`, como
      na arg-3); o leitor da Wikipédia lê as tabelas de chaves de ida e volta de 2020-2025 ("Local en la ida | Global |
      ..."; a volta vem do lado de quem jogou a ida em casa) e o placar no rótulo do link da súmula (`{{Enlace roto}}`);
      `clubes_ecu3.py` encadeia o da ecu-2 pelo caminho do arquivo (módulos guardados e devolvidos) e usa as regras da
      Copa Ecuador em todos os anos. Pendências na ficha (`documentacao/ecu-3.md`).
    - **`par-3` PRONTA (22/12/2026; fase 4 letra a; escopo A, ok do Guilherme em 22/12).** A Primera B da região de
      Assunção (Tercera División 1939-1951, Segunda de Ascenso 1952-1996, Primera de Ascenso 1997-2007, Primera División
      B 2008-2026): 83 edições pela lista `para3champ.html` (só a parte de Assunção; 2026 pela Wikipédia), vice pela
      "Lista de campeones" do artigo "Primera División B Metropolitana (Paraguay)". Jogos: RSSSF 1964 (o fim) e 2000-2010
      (seção do 3º nível das páginas da par-1) e Wikipédia em espanhol 2012-2026 (páginas em `data/coleta/par-3/wikipedia/`;
      os anexos de resultados não fazem falta). O interior (UFI, Primera B Nacional) fica de fora. Números: 83 edições (59
      sem jogos), 4.024 jogos, 10 clubes novos. Código em `coleta/par-3/`: copiado da par-2; `clubes_par3.py` encadeia o
      da par-2 pelo caminho do arquivo e tem regras em todos os anos (os três General Caballero separados; o 3 de Febrero
      é o de Assunção); 2004 usa a "Final Standing" da RSSSF (`Edicao.ranking`); "points awarded to" vira W.O. com o placar
      de campo. Pendências na ficha (`documentacao/par-3.md`).
    - **`ven-3` PRONTA (22/12/2026; fase 4 letra a; escopo A, ok do Guilherme em 22/12).** O 3º nível de cada época: Torneo
      Aspirantes (1999/00-2005/06), Segunda División B (2006/07-2011/12) e Tercera División (2012/13 em diante; o
      "Nivelación" do 1º semestre de 2012 ainda era o 4º nível). 24 edições pela lista `venez3champ.html` (2026 pela lista
      da Wikipédia; 2025 fora). Jogos: RSSSF 2004/05-2010/11 e fases finais da Tercera 2016-2024 (páginas da ven-1);
      Wikipédia em espanhol 2009/10-2018 (`data/coleta/ven-3/wikipedia/`). Números: 24 edições (6 sem jogos), 2.865
      jogos, 146 clubes novos. Código em `coleta/ven-3/`: copiado da ven-2; `clubes_ven3.py` encadeia o da ven-2 pelo
      caminho do arquivo; fases novas na Wikipédia ("Permanencia", "Clasificatorio", "Nivelación" como torneios);
      `Edicao.sem_campeao` e `importar.SEM_CLASSIF` (2016-2018) deixam a edição sem classificação; times principais
      escritos sem o "B" no ano em que jogavam a 1ª ou a 2ª entram como reservas (`edicoes._RESERVAS`). Pendências na
      ficha (`documentacao/ven-3.md`).
    - **`chi-3` PRONTA (22/12/2026; fase 4 letra a; escopo A, ok do Guilherme em 22/12).** O 3º nível de cada época:
      Tercera División (1981-2011, pela lista `chile3champ.html`; 1985 com Apertura e Clausura; a "Tercera" de 2012 da
      lista já era o 4º nível) e Segunda División Profesional (2012-2026, pelo historial do artigo "Liga de Segunda" da
      Wikipédia; Transición de 2013 e 2017 à parte). Jogos: RSSSF 1981, 1982 e 1994-2011 (páginas da chi-1) e Wikipédia em
      espanhol (`data/coleta/chi-3/wikipedia/`). Números: 48 edições, 7.515 jogos, 98 clubes novos. Código em
      `coleta/chi-3/`: copiado da chi-2; `clubes_chi3.py` encadeia o da chi-2 pelo caminho do arquivo e põe as abreviações
      da RSSSF por extenso (`_expande`); o leitor da RSSSF lê "A - B   1-1", "A  2-1 1-4  B" e "A - B (1-0  0-1  4-2 pen.)"
      (ida e volta). Pendências na ficha (`documentacao/chi-3.md`).
    - **`per-3` PRONTA (22/12/2026; fase 4 letra a; escopo A e opção B, ok do Guilherme em 22/12).** O 3º nível de cada
      época: a Copa Perú (2006-2024; 2020 sem torneio), uma edição por título da lista `perucuphist.html`, e a Liga 3
      (2025 e 2026). Da Copa Perú, só o mata-mata da Etapa Nacional (`ler_rsssf.MATA_MATA`): a Etapa Regional, a
      primeira fase nacional de 50 clubes e as etapas distrital, provincial e departamental ficam de fora; a Copa Perú
      inteira (com 1967-2005 e a de 2025 em diante, 4º nível) pode virar uma competição à parte. Jogos: RSSSF (páginas
      `copaperu06` a `copaperu09` em `data/coleta/per-3/rsssf/`; seção da Copa Perú e da Liga 3 das páginas da per-1 de
      2010 a 2022, 2025 e 2026) e Wikipédia em espanhol (2023, 2024 e a segunda fase e os play-offs da Liga 3 2026). A
      "Tradición Copera 2026" (LINFA), no fim da página de 2026, fica de fora. Números: 20 edições, 1.459 jogos, 193
      clubes novos. Código em `coleta/per-3/`: copiado da per-2; `clubes_per3.py` encadeia o da per-2 pelo caminho do
      arquivo (decisões de identidade no começo); o leitor da RSSSF lê o jogo com a data antes ("Oct 22  A - B  1-1",
      "Nov 04/12  A - B  1-0 / 0-1 (3-1 penalty shootout)", "Oct 28/Nov 4", "09 Dec  Arequipa  A - B  2-0"), os pênaltis
      "2-4p" e "[Awd 3-0]", e tira os pontos de sigla no começo do nome ('A.D.T. "B"', que virava título). Pendências na
      ficha (`documentacao/per-3.md`).
    - **`bol-3` PRONTA (22/12/2026; fase 4 letra a; escopo A, ok do Guilherme em 22/12).** A Copa Bolivia (2012-2016), o
      3º nível nacional da época da Nacional B: os vices das ligas departamentais em dois grupos e mata-mata. Uma edição
      por título da lista `bolcuphist.html` (a seção "Copa Bolivia" depois da Nacional B; a "Copa Bolivia" de 1976-2002 da
      mesma página é a copa da liga da 1ª divisão e fica de fora). Jogos: RSSSF 2013 e o 3º lugar e a final de 2014
      (páginas da bol-1); Wikipédia em espanhol 2012 e os grupos de 2014 e 2015 (`data/coleta/bol-3/wikipedia/`); 2016 só
      as tabelas. Números: 5 edições, 136 jogos, 6 clubes novos. Código em `coleta/bol-3/`: copiado da bol-2;
      `clubes_bol3.py` encadeia o da bol-2 pelo caminho do arquivo (`CONTEXTO_3`: "Universitario" pelo grupo); o leitor
      da Wikipédia lê as rodadas da fase final só em negrito ("'''Semifinales'''", 2012). Fora: o Torneo Nacional
      Interprovincial (2011-2019) e as ligas departamentais. Pendências na ficha (`documentacao/bol-3.md`).
    - **25/12: D-195 B: a Copa de la Superliga (2019, Tigre campeão; 2020 sem campeão) virou a competição à parte `arg-copa-superliga` (`coleta/arg-copa-superliga/importar.py`; 2 edições, 61 jogos); a `arg-copa-liga` ficou com a Copa de la Liga Profesional, 2020-2024 (5 edições, 919 jogos). Ordem de importação: a `arg-copa-superliga` logo depois da `arg-copa-liga`. O texto abaixo é o de 23/12.**
    - **`arg-copa-liga` PRONTA (23/12/2026; fase 4 letra b; escopo A, ok do Guilherme em 23/12).** As copas da liga da
      1ª divisão: a Copa de la Superliga (2019; 2020, abandonada na 1ª rodada pela pandemia, sem campeão) e a Copa de
      la Liga Profesional (2020 "Diego Armando Maradona" a 2024); 2025 não teve. Jogos: a seção da copa nas páginas
      do ano da arg-1 (RSSSF), sem a tabela "não oficial" do começo de cada seção; campeão conferido com a Wikipédia.
      Números: 7 edições, 980 jogos, nenhum clube novo (os da arg-1). Código: só `coleta/arg-copa-liga/importar.py`,
      sobre o importador comum das copas (`copa_rsssf.py`), com o leitor e os clubes da arg-1; o grupo de 2021-2024 sai
      das tabelas da página (as duas zonas jogam juntas em cada rodada; o interzonal fica sem grupo); a fase do campeão
      de 2020 se chama "Fase do campeão" (com "Fase final" o leitor comum voltava à fase de grupos no "Grupo A").
      Todas as tabelas publicadas (2020, 2020 Superliga, 2021-2024) fecham com os jogos (conferência à parte: o
      importador das copas guarda as tabelas sem conferir; as de 2023 têm colunas de desempate e não entram no
      `tabelas_publicadas.csv`). A ficha é o relatório `docs/coleta/arg-copa-liga.md` (as copas não entram no
      `documentar.py`).
    - **Supercopas argentinas PRONTAS (23/12/2026; fase 4 letra b; opção B, uma competição por troféu).** Jogos de jogo
      único (2020 e 2022 do Trofeo com semifinal) da seção de cada troféu nas páginas do ano da arg-1 (RSSSF); o Trofeo
      de Campeones 2026 (River Plate 4-0 Belgrano, 19/12/2026) pela página da edição na Wikipédia em espanhol
      (`data/coleta/arg-trofeo-campeones/wikipedia/es_2026.txt`; a RSSSF de 2026 ainda não o tem). A edição tem o ano do
      troféu; o jogo, a data em que foi jogado (muitas no ano seguinte: `anos_leitura`). Campeões conferidos com a
      Wikipédia em espanhol (artigos "Supercopa Argentina", "Trofeo de Campeones de Primera División" e "Supercopa
      Internacional"): batem todos. Números: 25 edições, 26 jogos, nenhum clube novo. Código: a configuração comum em
      `coleta/arg-supercopa/supercopas.py` e um `importar.py` curto na pasta de cada troféu, sobre o `copa_rsssf.py`.
      Fichas: os relatórios `docs/coleta/<slug>.md`.
    - **Letra b dos outros oito países PRONTA (23/12/2026; multiagente; escopos aprovados de uma vez).** Todas pelo
      `copa_rsssf.py`, uma competição por troféu, a edição no ano do troféu e o jogo na data em que foi jogado; campeões
      conferidos com a Wikipédia em espanhol (nenhum DIVERGE). Configurações comuns por país: `coleta/per-copa-liga/copas_per.py`
      (as quatro do Peru), `coleta/bol-copa-liga/copas_bol.py` (as duas da Bolívia) e `coleta/chi-supercopa/wiki_partido.py`
      (leitor do {{Partido}} usado também pela `chi-copa-liga`): cada par sobe junto. Fontes: RSSSF local; as páginas
      `colsupcuphist.html` e `chilesupcuphist.html` baixadas para `data/coleta/<slug>/rsssf/`; a Wikipédia em espanhol
      (páginas em `data/coleta/<slug>/wikipedia/`) onde a RSSSF não tem: Equador, Paraguai, Venezuela, Uruguai 2018,
      Chile 2025-2026 e a Copa de la Liga 2026, Bolívia 2026, as finais do Peru 2026 e a Supercopa Peruana 2020.
      | Slug | Edições | Jogos |
      |---|---|---|
      | `col-supercopa` (Superliga, 2012-2026, ida e volta) | 15 | 30 |
      | `uru-supercopa` (2018-2026) | 9 | 9 |
      | `ecu-supercopa` (2020, 2021, 2023, 2025, 2026) | 5 | 9 |
      | `par-supercopa` (2021-2025; 2023 sem jogo) | 5 | 4 |
      | `ven-supercopa` (2025; 2026 sem jogo) | 2 | 1 |
      | `chi-supercopa` (2013-2026) | 14 | 16 |
      | `chi-copa-liga` (2026) | 1 | 53 |
      | `per-copa-liga` (2026) | 1 | 59 |
      | `per-copa-bicentenario` (2019, 2021) | 2 | 88 |
      | `per-torneo-inca` (2011, 2014, 2015) | 3 | 247 |
      | `per-supercopa` (2012 Copa Federación, 2020) | 2 | 2 |
      | `bol-copa-liga` (2023, 2025, 2026) | 3 | 306 |
      | `bol-torneo-play-off` (2008, 2009, 2010 Invierno) | 3 | 88 |
      Pendência do código comum RESOLVIDA (23/12, pedido do Guilherme): o `copa_rsssf.py` usa a fonte de cada jogo
      (RSSSF ou Wikipédia) nos gols, nos artilheiros, nos `nomes_fonte` e na conferência; grava hora, estádio, cidade e
      público dos jogos do `extras` pelos atributos opcionais do `Jogo` (`hora`, `estadio`, `cidade`, `publico`; sem
      eles, o `local` "Estádio, Cidade"); e a edição sem jogo ganhou `fonte_titulo` (fonte da edição, da classificação
      e da conferência; formato "só o campeão (título sem jogo)"). Os contornos da par-, ven- e ecu-supercopa saíram (a
      coluna "arbitro" da ven-supercopa, fora do formato, virou observação). As copas só da RSSSF saem idênticas; mudam
      14 pacotes (os rótulos e o estádio dos jogos da Wikipédia), entre eles chi-, col-, ecu- e ven-copa, que já estão
      no banco: recarregar. No GitHub (b3df63f7).
- **Ordem sugerida (24/11):** o Guilherme responde C1-C3 e avisa o agente 1 (A1); depois D2 e D3 (conferências de
  autores); depois D1, D4 e D5 conforme ele mandar; por último D6.


1. **Correções da revisão: FEITAS em 23/11** (`docs/revisao/plano-coleta-sulamerica.md`; um commit por liga, ids no fim
   de `docs/coleta/pedidos-sulamerica.md`): Argentino `30f0b00`, Uruguaio `31c14b0`, Chileno `209641e` (atenção: o leitor
   do Chile tinha `\b` virado backspace em três regex; corrigido), Colombiano `b8d739d`, Paraguaio `4583f7e`, Peruano
   `55c7066`, Equatoriano `4577457`. Leitor comum `415911b`: a data entre colchetes no título da fase ("Final [Dec 23]:")
   vale para os jogos de baixo (AR-023, UY-014, CH-012, CO-008, PY-009, PE-009, EC-009). O agente 1 ainda precisa
   recarregar as 9 ligas (o `ven-1` nunca foi carregado).
2. **Abertos da revisão (EM ANDAMENTO desde 23/11, ordem do Guilherme: "os abertos", sem perguntar):** uma liga por vez,
   com commit, push e recado: Equador, Peru, Paraguai, Chile, Argentina, Colômbia.
   - **Equador: feito (`cf612c6`)** (EC-013, EC-014). Junto: a regra "gol da ESPN sem lado não entra" (a do PY-020) foi para o
     `outras_fontes.py` de `ecu-1`, `chi-1`, `col-1`, `per-1` e `ven-1` (EC-013, CH-017, CO-018); a Venezuela foi
     reimportada no mesmo commit, e Chile, Colômbia e Peru entram com os seus.
   - **Peru: feito (`70d8caf`)** (PE-010, PE-012, PE-014, PE-015, PE-017, PE-022). Novo: `coleta/per-1/rebaixados_es.py`
     (seção "Ascensos y descensos" das páginas da es; `baixar_wikipedia.py` agora baixa todos os anos, "Liga1 <ano> (Perú)"
     de 2019 em diante).
   - **Abertos da revisão: FEITOS (24/11)**, fora os que esperam 3ª fonte (lista no fim de `pedidos-sulamerica.md`).
   - **Paraguai: feito (`a22c1ff`)** (PY-008, PY-012, PY-018, PY-019, PY-031). Novo: `coleta/par-1/goleadores_es.py`
     (coluna "Goleador" da es, guardada em `data/coleta/par-1/wikipedia/es_principal.txt`) e `explicacoes.REBAIXADOS`.
     Torneios (Apertura e Clausura) ligados no leitor só de 1996 a 2007 (`ANOS_TORNEIOS`).
   - **Chile: feito (`b8b5a57`)** (CH-006, CH-014 de 1986, CH-017, CH-022, CH-023, CH-028). Novo no `importar.py`:
     `_pontos_ultima_fase` (ordem pela fase final de pontos; `PONTOS_ACUMULADOS` = 1946 e 1951) e `acerta_grupos`; no
     `outras_fontes.py`: `OGOL_FORA` e o casamento sem data com placar igual quando o par se repete.
   - **Argentina: feito (`e698941`)** (AR-020, AR-021, QU-003; QU-005 aberto sem 3ª fonte). Novo:
     `coleta/arg-1/rebaixados_es.py` (anexo "Movilidad interdivisional" da es), `FASE_PELA_TABELA`, `FORA_DA_TABELA` e o
     3º passo da ESPN (jogo adiado, `adiado`) no `outras_fontes.py`.
   - **Colômbia: feito (`d6bec05`)**: CO-004, CO-006 (1976, 1989), CO-009, CO-012, CO-013, CO-015 (1948-1949),
     CO-016, CO-017, CO-018, CO-020. Abertos: CO-006 (1986, 1988), CO-004 (1966), CO-015 (2001-2018), CO-022. Novo:
     `goleadores_es.py`, `bonus_fase_final()`, `acerta_grupos()`, `ler_rsssf.cruzada()` (tabela de confrontos) e, no
     `wikipedia_jogos.py`, `ANOS_LISTAS`/`ANOS_TEXTO` (formatos de lista só nesses anos). ATENÇÃO: a chave do CORRIGE para
     jogo da Wikipédia é "wiki-es_<ano>:<linha>" (com hífen); "wiki:es_" nunca casou (corrigido no col-1 e no uru-1).
   - O detalhe de cada id está em `docs/revisao/achados.csv`; o que não tiver fonte fica registrado em `explicacoes.py`.
3. **Copas nacionais: FEITAS em 24/11 (decisões do Guilherme em `copas-nacionais.md`):** as sete (ARG, URU, CHI,
   COL, PAR, ECU, VEN), contagem da Wikipédia, das menores às maiores: Uruguai (FEITO, `uru-copa`), Paraguai (FEITO, `par-copa`), Equador (FEITO, `ecu-copa`),
   Colômbia (FEITO, `col-copa`), Argentina (FEITO, `arg-copa`), Chile (FEITO, `chi-copa`), Venezuela (FEITO, `ven-copa`). Slug `<país>-copa`. Importador comum: `coleta/comum-sulamerica/copa_rsssf.py`;
   cada copa só configura edições (página e trecho da RSSSF), fases, regiões e clubes (`clubes_copa.py`: regras da copa
   antes das da liga, nome inteiro, interior com a cidade). Não entra no `documentar.py` (que é de liga): o relatório
   `docs/coleta/<slug>.md` sai do próprio importador. Ver também: o leitor comum perde a continuação do colchete dos
   autores ("[A 9, B 68;" + "   C 87]"); o importador das copas junta (`_autores_inteiros`); conferir se as ligas perdem
   autores por isso (pendência).
   - **Copa Argentina (`arg-copa`) FEITA em 24/11:** só a fase final (decisão do Guilherme); 1969 e 1970 inteiras.
     Trechos e títulos de fase por página em `coleta/arg-copa/importar.py` (`TRECHOS`, `F_PAG`); homônimos desfeitos em
     `coleta/arg-copa/clubes_copa.py` (o ano das regras é o `ano_inicio` da edição: 2018/19 = 2018). O importador comum
     ganhou `anos_leitura` (datar 2019/20, que vai de fev/2020 a dez/2021) e `Copa.trocas` (troca de texto antes de ler:
     "[Mar 18 We]" da arg2015). 1969 é lida em trechos (cada região volta a dezembro).
   - **Copa Chile (`chi-copa`) FEITA em 24/11:** tudo o que a RSSSF traz de cada uma das 45 edições. Formatos por época
     no docstring de `coleta/chi-copa/importar.py`: siglas de 1990-1996 (`SIGLAS` em `clubes_copa.py`, troca feita antes
     de ler; jogos suspensos juntados com a linha do placar), linhas "A-B 3-1" de 1984-1986, grupos de 1991-1995 tirados
     das tabelas finais (`_grupos`). O importador comum ganhou: `trocas` por edição (aceita função), fases por trecho
     (4º elemento do trecho), `campeao_fonte` (final empatada sem placar dos pênaltis, 1958), `campeao_tabela`
     (quadrangular final, 1982), `grupos_clubes` e `Copa.fases_pontos` (grupos sem tabela legível). As outras copas
     não mudaram (rodei de novo).
   - **Copa Venezuela (`ven-copa`) FEITA em 24/11. AS SETE COPAS ESTÃO PRONTAS.** Contagem do anexo da Wikipédia
     ("Anexo:Temporadas de la Copa Venezuela", em `data/coleta/ven-copa/wikipedia/`): 66 edições (a pesquisa de 23/11
     falava em 63). Campeão e vice da Wikipédia (`CAMPEOES` em `coleta/ven-copa/importar.py`) quando os jogos não decidem;
     12 edições sem jogos (só tabela ou sem página). 1995 pelas tabelas de confrontos (`_cruzadas_1995`, leitor do ven-1).
     O importador comum ganhou: `vice_fonte`, campeão e vice entram na classificação mesmo sem jogo, `final_desempate`
     (final com "Replay": decide o último jogo) e clube só de tabela publicada vai para o `clubes.csv` (nas outras copas
     só a coluna `nomes_fonte` mudou).
   - Antes de cada commit de copa, cruzar os nomes com TODOS os `data/coleta/*/pacote/clubes.csv` e rodar o
     `testar_carga.py` (que agora pega os clubes já carregados das outras confederações: "Hispano" era de Honduras).
4. **Por último: 2ªs divisões**, na ordem do guia geral, só quando o Guilherme pedir (seção 7). Pedido do agente 1 para o
   `bol-1` (22/11, "quando o Guilherme mandar revisar"): a classificação final de 1960, 1976, 1990, 1993 e 1994 com todos
   os clubes com jogos (eliminados com a posição da fase em que caíram), como no `bra-sp-2`; o mesmo pode valer para as
   edições incompletas do `ven-1`.
5. **Decisões em aberto:**
   - **Venezuela:** Atlético Zulia = Unicol (RESOLVIDA em 24/11, item C1 da lista do topo da seção 3).
   - **Bolívia:** escopo de 1950 em diante (liga de La Paz semiprofissional, Integrado, Mixto), como a Wikipédia e a
     contagem de 93 campeonatos da RSSSF; a contagem "84 títulos desde 1958" da RSSSF deixaria de fora 1950-1957.
6. **Ficar de olho em `docs/coleta/pedidos-sulamerica.md`:** respostas do agente 1 e pedidos novos da revisão.

## 4. Como fazer uma competição nova

Copie a pasta da competição mais parecida e adapte. A mais recente é `coleta/ven-1/` (ESPN com fase por data e sem corte por data, tabelas cruzadas com a diagonal
em branco, era amadora com a liga antes das copas). A mais completa em módulos é `coleta/ecu-1/`, que tem:
- tabela de confrontos;
- jogos da ESPN com fase por data;
- `espn_fases`;
- `_FIM` nos títulos.

Para anos que só a Wikipédia tem, veja também `coleta/per-1/`. Os dois foram copiados um do outro e têm os mesmos
módulos:

| Arquivo | O que faz |
|---|---|
| `edicoes.py` | `EDICOES`: uma `Edicao` por título; `trechos` = (página da RSSSF, linha inicial, final); `FIM_PADRAO` (título que encerra o trecho); `espn`/`espn_fases` (jogos que vêm da ESPN); `wiki` (ano com jogos da Wikipédia) |
| `baixar_rsssf.py`, `baixar_espn.py`, `baixar_wikipedia.py` (`baixar_ogol.py` nos mais antigos) | baixam para `data/coleta/<slug>/<fonte>/` |
| `ler_rsssf.py` | lê cada edição: `FASES` (título -> fase), `TORNEIOS` (Apertura/Clausura dentro do ano), `FECHA`, `confrontos()` (tabela de confrontos), `espn_jogos()`, `campeoes()`/`vices()` |
| `wikipedia_jogos.py` | jogos da Wikipédia em espanhol (matriz `match_X_Y`, `OneLegResult`, `{{Partido}}`) |
| `clubes_<pais>.py` | `CLUBES` (nome de exibição -> cidade, província) e `REGRAS` (regex sobre a chave do nome, nome, ano inicial, ano final) |
| `explicacoes.py` | `CONSERTA_TEXTO`, `CORRIGE`, `EXTRAS`, `TABELAS_FORA`, `EXPLICACOES`, sempre com o motivo |
| `conferir.py` | soma dos jogos x tabelas publicadas; `python coleta/<slug>/conferir.py [-v temporada]` |
| `outras_fontes.py` | casa os jogos com a ESPN (e o ogol): hora, estádio, público, gols com minuto, cartões |
| `autores.py` | separa os autores dos gols do texto da RSSSF |
| `campeoes_wiki.py` | lista de campeões da Wikipédia em inglês (segunda fonte do campeão e do vice) |
| `importar.py` | monta o pacote e o relatório |
| `ver.py` | mostra os jogos entre dois clubes numa edição, com a linha da página |

Código comum em `coleta/comum-sulamerica/`:

| Arquivo | O que faz |
|---|---|
| `rsssf_sul.py` | leitor genérico das páginas da RSSSF: `texto`, `ler`, `linha_tabela`, `_jogo`, `chave`. **Mudou? Reimporte as nove competições e compare os pacotes (`git diff --stat`)** |
| `baixar.py` | `pegar(url, destino, espera)`: download educado, com cache |
| `espn.py` | URL do placar diário e `resumir(evento)` |
| `ogol.py`, `wikipedia.py` | calendário do ogol; wikitexto pela API |
| `documentar.py` | gera `documentacao/` |
| `testar_carga.py` | teste de carga numa cópia do banco |

Passos:

1. **Fontes:**
   - lista de campeões e de artilheiros da RSSSF (`tablesX/<pais>champ.html`, `<pais>tops.html`) e as páginas por ano;
   - ESPN (`<pais>.1`): baixe já no começo, porque leva de 30 a 60 minutos. Rode anos separados em paralelo
     (`baixar_espn.py 2025 2024`);
   - Wikipédia en (lista de campeões);
   - Wikipédia es, para os anos sem jogos na RSSSF.
2. **`edicoes.py`:** uma edição por título, como na lista da RSSSF. Ache onde cada página passa para outra competição
   (Serie B, copa, regionais) e ponha em `FIM_PADRAO`.
3. **`ler_rsssf.py`:** rode `python coleta/<slug>/ler_rsssf.py` e veja as fases de cada edição. Um esqueleto da página
   (títulos, blocos de jogos e de tabelas) ajuda muito.
4. **`clubes_<pais>.py`:** todo nome de toda fonte precisa resolver (`conferir.py` mostra "sem nome"). Confira a unicidade
   (seção 1).
5. **`conferir.py`:** cada tabela publicada contra a soma dos jogos. Toda divergência:
   - vira correção com motivo em `explicacoes.py`; ou
   - é erro da própria página (um gol, um resultado), que o relatório explica sozinho.
6. **`importar.py`:**
   - troque os textos do relatório e o `competicao.json`;
   - confira que campeão e vice batem com a Wikipédia e que "jogos = jogos esperados".
7. **Teste de carga** (seção 5).
8. **Documentação e recado:** ponha a competição em `LIGAS`, `PAIS` e `PENDENCIAS` no `documentar.py`, rode-o, atualize
   este arquivo e escreva o recado em `pedidos-sulamerica.md`.
9. Peça o ok do commit.

## 5. Teste de carga

```
python coleta/comum-sulamerica/testar_carga.py <slug> <pasta temporária (o scratchpad)>
```

Deve terminar com `<slug>: N edições, N jogos, N clubes novos -> OK`. Em 22/11 ele achou dois erros que o `conferir.py`
não pega:
- **Peru:** clubes que só estão na classificação (1912-1921) e não estavam no `clubes.csv`;
- **Paraguai:** um clube sem regra que só aparece em tabela (8 de Diciembre, 1994).

## 6. Armadilhas já encontradas

**RSSSF (páginas por ano)**
- **Notas que quebram a linha.** Uma nota como "...qualified for / Octogonal Final." deixa "Octogonal Final." no começo
  da linha seguinte, e o leitor toma isso por título de fase. No `ecu-1`, título de fase de liga só vale se for a linha
  inteira (`_FIM`). O mesmo vale para `FECHA`.
- **Clube com nome de data** ("3 de Febrero", "12 de Octubre", "9 de Octubre"):
  - era lido como posição na tabela e como linha de data;
  - corrigido no `rsssf_sul.py` em 21/11;
  - nome em minúscula ("9 de octubre") ainda não é lido: corrija na página.
- **Siglas** ("U.T.C.", "A.D.T."): corrigido no `rsssf_sul.py` em 21/11.
- **Tabela de confrontos (`Cross-Table`):** mandante na linha, "xxx" na diagonal, linha sem nome = segundo turno do clube de
  cima, "0*2" = placar dado. Ver `ler_rsssf.confrontos` do `ecu-1`. Sem data nem rodada.
- **Jogo interrompido e completado depois:** aparece em duas linhas ("abd" e "[remaining 57']"). Descarte a primeira em
  `CORRIGE`.
- **Datas:** "First Leg [Dec 11]" não é lido como data. O jogo fica sem data, e o corte dos jogos da ESPN tem de ser por data
  explícita em `_ESPN`.
- **Títulos enganosos:**
  - "Championship Final:" que abre uma liguilla de pontos corridos (`ecu-1` 1999);
  - "Championship Playoff", que no Equador é a final;
  - desempate com "Round 1/2/3": o leitor comum volta à fase de liga a cada rodada (`ult` em `_torneios` do `ecu-1`);
  - "Finalización" começa com "Final": cuidado com `startswith("Final")` (`eh_mata` do `ecu-1`).
- **Erros de digitação:**
  - V+E+D diferente de J (a linha da tabela some);
  - clube trocado numa rodada (um clube duas vezes, outro nenhuma);
  - jogo sem placar com os autores dos gols.

  Corrija em `CONSERTA_TEXTO` com o motivo, conferindo com a tabela.
- **Páginas com outra competição no meio** (Sudamericana, Serie B, Copa Ecuador, Supercopa, regionais): use `FIM_PADRAO`
  ou `trechos` explícitos.
- **Acentos da página de código 437** ("Am‚rica", "Cat¢lica") e lixo na lista de artilheiros ("RODR-GUEZ", "P+REZ"):
  tradução em `ler_rsssf._CP437` e `importar._ACENTO_TOPS` do `ecu-1`.

**ESPN**
- **Cobertura:** começa em anos diferentes (Peru e Equador: 2005; 2001-2004 vazios) e tem buracos de lances (Equador
  2014-2020).
- **Fuso:** hora em UTC. Converta: Lima e Guayaquil UTC-5; Santiago e Assunção têm horário de verão (veja o
  `outras_fontes` de cada um).
- **Jogos que a RSSSF não tem:** a fase vem por data (`espn_fases`) ou pela tabela que tem os dois clubes (`"*"`).
- **W.O.:** traz como placar (Equador 2025, El Nacional x Delfín, 0-3) jogo que a RSSSF diz não disputado. Vale a RSSSF.

**ogol:** devolve a página de outra edição (confira o link canônico); para a Colômbia e para quase todo o Paraguai o calendário
vem vazio.

**Wikipédia:** a lista de campeões muda de página (o Equador está em "LigaPro Serie A", não em "List of ... champions");
siga o redirecionamento.

**Bolívia (22/11):**
- página de 2011/12 da RSSSF em UTF-16 (um caractere nulo entre as letras): `linhas()` tira os nulos;
- `bolhist.html` escreve os gols entre parênteses ("(40-32)");
- ida e volta numa linha só ("Oriente Petrolero  1-0 0-4 Bolívar"): `_IDA_VOLTA` em `ler_rsssf` vira dois jogos;
- tabela de confrontos com as siglas na mesma linha do título ("Crosstable  Bol Des Wil") e "XXX" maiúsculo;
- "awarded to X (originally 0-0)" é vitória dada; "points awarded to X" a RSSSF às vezes não conta na tabela (2007);
- a página "Copa Simón Bolívar <ano>" da Wikipédia em espanhol é de outro torneio (Colômbia x Venezuela);
- edição que já é um torneio ("2004 Clausura"): o título do torneio na página não vira fase (`tor = {}` em `ler`);
- "Liguilla" não pode encerrar o torneio (em 2024 era o mata-mata do Apertura); "Final" sozinho encerra (final do ano).

**Venezuela (22/11):**
- era amadora: a página traz a liga (às vezes só o campeão) e depois copas (Copa Venezuela, Copa IND, Copa del Distrito
  Federal); o trecho da liga acaba no primeiro título "Copa ..." mesmo sem jogo antes (`ler` do `ven-1`);
- "bt" / "lt" = venceu / perdeu sem placar (viram W.O.); "drw" = empate sem placar (fica de fora); "1-0 awd X" (1967) =
  placar dado antes do "awd";
- "Championship Playoff" é grupo final quando vem com "Final Table" (1968-1984, 1999/00, 2022, 2023) e final quando não;
  "Championhip" (sem s) é erro de digitação da página;
- "Liguilla (Cuadrangulares)" seguida de "Grupo A": o leitor comum volta à fase de grupos depois de "Fase final"; use
  "Liguillas" como nome da fase;
- tabela cruzada sem "xxx" (diagonal em branco, 1995/96): `linhas()` põe o "xxx";
- o mesmo nome em duas fases do ano é clube diferente ("Monagas" na Copa Venezuela 2000 = Atlético Monagas; no Torneo
  Nacional 2001 = Monagas SC): troque o nome na página, em `linhas()`;
- ESPN com placar absurdo (2011, "15-0"): a tabela final da RSSSF mostra o certo; corrija em `CORRIGE`;
- jogos da ESPN somados aos da página: em vez do corte por data, sai da ESPN só o jogo que a página já tem (mesmo par
  até 3 dias de diferença);
- artilheiro com dois clubes ("Estudiantes/Carabobo FC"): fica o último, os dois na fonte (o teste de carga pegou).

**Correções da revisão (23/11):**
- **Pódio oficial:** `campeoes_wiki.py` do `arg-1` lê campeão, vice e 3º da lista da Wikipédia em inglês; `importar.podio_oficial()`
  põe vice e 3º nas posições 2 e 3 (1891 fica como está: título dividido).
- **Tabela publicada como classificação** quando os jogos não fecham (W.O., punições, derrota para os dois clubes):
  `importar.TABELA_OFICIAL` do `arg-1`. Com só parte dos jogos, a tabela completa parece "acumulada" para a conferência:
  não filtre por isso.
- **Ano das datas:** `importar.acerta_ano()` do `arg-1` (janela da temporada; regra simulada pela revisão em
  `revisao/QU/sim_ano.py`) e `DATA_FIXA` para o ano escrito na própria linha.
- **Página com um `<PRE>` por linha** (arg26): o texto puro junta tudo numa linha. `ler_rsssf.PRE_POR_LINHA` quebra por
  `</PRE>`. Muda os números de linha da página: refaça trechos e correções dela.
- **Resumo no topo da página** com títulos de fase ("Playoff:", "Torneo por el Descenso"): o título vale para os jogos de
  baixo. Corte o resumo do trecho ou anule o título só nessa edição (`_FASES_EXTRA` do `arg-1`).

**Python no Windows:** editar arquivo por heredoc com `python - <<'EOF'` estraga `\b` (vira backspace) e às vezes `\n`. Para
regex, use o Edit e confira com `grep -c $'\x08'`. Em f-string com `rf"..."`, `\d{1,2}` vira tupla: use `{{1,2}}`.

## 7. Decisões do Guilherme já tomadas

- Uma edição por título de campeão, como na lista da RSSSF; Apertura e Clausura que dão título são edições separadas.
- Argentino: "2025 Liga" (tabela anual) entra como edição sem jogos; Hurlingham (1891) no cadastro.
- Uruguaio: C.U.R.C.C. = Peñarol (mantido em 21/11, depois de pesquisa mostrar que é disputado).
- Paraguaio: anos sem jogos entram como edição com campeão, vice e tabela parcial (posição e pontos) quando houver; os
  jogos soltos ("Known Results") ficam de fora.
- Peruano: 1912-1921 como edições só com campeão e vice (escolha recomendada aprovada em 21/11).
- 22/11: prioridade é coletar (Bolívia, depois Venezuela); a revisão do Argentino e do Uruguaio espera o plano da revisão.
- 22/11: depois da Venezuela, as 2ªs divisões, na ordem do guia geral, quando ele pedir.
- 23/11: primeiro as correções da revisão; depois as copas nacionais (documentadas em `copas-nacionais.md`); depois as 2ªs divisões.
- Não começar outra competição sem ele pedir.
