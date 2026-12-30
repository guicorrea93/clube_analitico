# Coleta Oceania — comece aqui

Para o agente de coleta Oceania (países da OFC) que for continuar este trabalho. Leia antes o guia geral
`docs/agentes-internacionais-COMECE-AQUI.md` (formato do pacote, pastas de cada agente, identidade dos clubes e as regras
da casa na seção 10). Este arquivo diz o que já foi feito, como foi feito e de onde continuar.

Última atualização: 23/12/2026 (**fase 3 concluída**: nzl-2 e mais 7 segundas divisões feitas por multiagente; 5 países pulados).

## 1. Escopo e regras

- **Plano único:** `docs/coleta/plano-de-coleta.md` (25/11/2026) vale acima deste guia: fase 1 = a 1ª divisão de todas as
  federações da OFC pelo ranking da FIFA (lista na seção 3); depois a fase 2 (copas), a 3 (2ªs divisões) e a 4 (o resto).
  A **Austrália não é nossa** (AFC, agente da Ásia).
- **Pastas nossas** (não grave em mais nada; o banco é só para leitura):
  - `coleta/<slug>/` e `coleta/comum-oceania/`;
  - `data/coleta/<slug>/`, `data/cache/*-oceania*/` e `data/cache/ogol-<slug>/`;
  - `docs/coleta/<slug>.md` e `docs/coleta/pedidos-oceania.md`.
- **Antes de cada liga:** mandar ao Guilherme, em poucas linhas, as decisões de escopo.
- **Ao fim de cada liga:** resumo curto, recado de fim de coleta (8 itens da seção 10 do guia geral) no fim de
  `docs/coleta/pedidos-oceania.md` e o mesmo texto ao Guilherme; listar os países novos (para o agente 1 baixar as
  bandeiras). Commit só com o "sim" dele; push só quando ele pedir; nunca `git add -A`/`git add .`; conferir antes que
  `git diff --cached` está vazio.
- **Wellington Phoenix e Auckland FC** jogam a A-League com o agente da Ásia, com país `NZL`: se aparecerem nas nossas
  ligas, use exatamente o mesmo nome que ele usar.
- **Clubes com sigla** ("AS Pirae", "AS Tefana"): nome curto de uso corrente, conferido contra homônimos no banco e nos
  `data/coleta/*/pacote/clubes.csv`.
- **Fonte fraca é o normal aqui:** edição só com o campeão, ou só com a tabela, é aceita; edição com parte dos jogos leva
  `formato` começando por "jogos incompletos" (use `rsssf_oce.formato_incompleto()`, que passa o "(jogos incompletos: ...)"
  do fim para o começo).
- **Jogo sem placar (regra de 23/12, parecer da revisão):**
  - "A bt B" / "A lt B" (e "w-l" / "l-w"): vitória sem placar conhecido, jogo disputado: `resultado_especial` "vit_m" ou
    "vit_v" (o vencedor no código), gols vazios, observação "vitória do X sem placar conhecido". Nunca "wo";
  - W.O. de verdade ("w/o", "wbd", "lbd", "dns", "forfeited"): "wo" (com "[awarded 3-0]", "awd" com o placar dado);
    "A w/o B" e "A wbd B" = W.O. a favor do A; "A lbd B" = do B.
- **Classificação das copas (regra de 23/12):** edição só com o campeão = uma linha (o campeão); só com a final = o campeão e
  o vice, com os números da final; sem campeão = nenhuma (D-31). Todas as copas chamam `rsssf_oce.classificacao_minima()`
  no fim do importar.py.

## 2. O que está pronto

| Competição | Edições | Jogos | Clubes | Commit do pacote | No banco |
|---|---|---|---|---|---|
| `nzl-1` Neozelandês | 56 (1970–2026) | 7.849 | 101 | d7a6379; 2026: cb2070ad | não |
| `tah-1` Taitiano | 79 (1948–2025/26; 31 com jogos) | 2.647 | 35 | 82549d6 | não |
| `ncl-1` Neocaledônio | 76 (1950–2026, sem 1955 e 2024; 36 com jogos) | 2.473 | 63 | 8f154e1 | não |
| `fij-1` Fijiano | 50 (1977–2026; 28 com jogos) | 2.175 | 17 | 8fa059a | não |
| `png-1` Papua-Nova-Guineense | 19 (2006–2026, sem 2021) | 1.337 | 76 | 60aaa017 | não |
| `sol-1` Salomonense | 25 (2000–2025, sem 2012/13; 21 com jogos) | 1.464 | 62 | "Campeonato Salomonense (sol-1)", no GitHub | não |
| `van-1` Vanuatuense | 16 (2010–2026, sem 2017 e 2022; duas em 2023) | 259 | 78 | "Campeonato Vanuatuense (van-1)" | não |
| `cok-1` Cookense | 53 (1950–2026; 1950-1991 não oficiais; 28 com jogos) | 817 | 11 | "Campeonato Cookense (cok-1)" | não |
| `sam-1` Samoano | 36 (1979–2026, sem 1986-96; 23 com jogos) | 1451 | 41 | "Campeonato Samoano (sam-1)" | não |
| `asa-1` Samoano-Americano | 30 (1976–2025, só anos com campeão conhecido; 20 com jogos) | 958 | 39 | "Campeonato Samoano-Americano (asa-1)", no GitHub (5bcde1eb) | não |
| `tga-1` Tonganês | 43 (1969/70–2025, só anos com campeão conhecido, mais 1991; 21 com jogos ou tabela) | 201 | 46 | "Campeonato Tonganês (tga-1)", no GitHub (e955be10) | não |
| `tuv-1` Tuvaluano | 35 (1980–1990, 2001–2023, 2026; 12 com jogos ou tabela) | 183 | 13 | 47bf8c84 | não |
| `kir-1` Kiribatiano (Te Runga) | 17 (1984–2025, só anos com campeão conhecido; 9 com jogos) | 431 | 50 | 823027d5 | não |
| `nzl-2` Ligas regionais da NZ (2º nível) | 57 (1970–2026; campeão só em 1970-1975 e 2000-2002) | 20.670 | 246 | parte 1 0403fba9; partes 2-4 4acc7d5d | não |
| `fij-2` 2ª Divisão Fijiana | 26 (1985–2026) | 526 | 18 | 0c2fd677 | não |
| `ncl-2` Promotion d'Honneur da Nova Caledônia | 21 (2002–2026) | 1.288 | 108 | 0c2fd677 | não |
| `tah-2` Segunda Divisão Taitiana | 31 (1965–2025/26) | 1.803 | 48 | 0c2fd677 | não |
| `van-2` Liga de Port Vila | 17 (2009/10–2025/26) | 1.011 | 20 | 0c2fd677 | não |
| `sam-2` Segunda Divisão Samoana | 13 (1984–2023) | 288 | 49 | 0c2fd677 | não |
| `asa-2` Segunda Divisão Samoano-Americana | 4 (2012–2015) | 102 | 13 | 0c2fd677 | não |
| `tga-2` Segunda Divisão Tonganesa | 6 (2009–2023) | 61 | 35 | 0c2fd677 | não |
| `nzl-copa` Chatham Cup (copa) | 98 (1923–2026, sem 1937, 1941-44 e 2020) | 8.360 | 673 | parte 1 e5a7c3af; parte 2 89b2c888; parte 3 14a3c3a7 | parte 1 |
| `sol-copa` Knockout Championship (copa) | 2 (2011 e 2012) | 24 | 8 (os da sol-1) | "Knockout Championship das Ilhas Salomão (sol-copa)" | não |
| `fij-copa` FACT (copa) | 35 (1991–2026, sem 2021) | 518 | 14 (os da fij-1) | 8212d77b | não |
| `ncl-copa` Coupe de Calédonie (copa) | 71 (1954–2026, sem 1955 e 2024; 2021 sem campeão) | 549 | 112 (57 só da copa) | 426942c3 | não |
| `tah-copa` Coupe de Polynésie (copa) | 82 (1938–2026, sem 1993; 2020 sem campeão) | 612 | 71 (38 só da copa) | e4c545a8 | não |
| `cok-copa` Cook Islands Cup (copa) | 45 (1950, 1978–1985, 1991–2026) | 104 | 8 (os da cok-1) | 960778f4 | não |
| `sam-copa` Copa de Samoa (copa) | 9 (1997–1999, 2002, 2005, 2009/10–2014) | 58 | 22 (2 só da copa) | ff23b43e | não |
| `asa-copa` President's Cup (copa) | 4 (2010, 2012–2014) | 17 | 16 (os da asa-1) | d230cb0b | não |
| `tga-copa` Copa de Tonga (copa) | 18 (1981–2024/25, com lacunas) | 55 | 32 (11 só da copa) | 5dd5645e | não |
| `tuv-copa` Independence Cup de Tuvalu (copa) | 28 (1988, 1990, 1998–2013, 2015–2024) | 86 | 8 (os da tuv-1) | b11b18e3 | não |

Números de gols, conferência e cobertura: `coleta/comum-oceania/documentacao/` (gerada por `documentar.py`). Detalhe edição a
edição: `docs/coleta/nzl-1.md`. Números de 09/12, depois das correções da revisão de 03/12 (item 12 abaixo).

## 3. De onde continuar

### Ordem da fase 1: ranking FIFA masculino, só a OFC (foto fixa)

Ranking de 18/11/2026, o último com os números à vista: tabela "FIFA Men's Rankings (as of 18 November 2026)" em
https://en.wikipedia.org/wiki/Oceania_Football_Confederation (a página oficial, https://inside.fifa.com/fifa-world-ranking/men,
só carrega a tabela no navegador e mostra uma atualização de 25/11 que não deu para ler; a ordem é a de 18/11 e não muda
mais, como manda o plano).

| OFC | Mundial | Seleção | Pontos | Slug | Estado |
|---|---|---|---|---|---|
| 1 | 84 | Nova Zelândia | 1283,46 | `nzl-1` | pronto (d7a6379) |
| 2 | 151 | Ilhas Salomão | 1035,95 | `sol-1` | pronto (da8a3f51) |
| 3 | 153 | Fiji | 1033,44 | `fij-1` | pronto (8fa059a) |
| 4 | 156 | Nova Caledônia | 1026,01 | `ncl-1` | pronto (8f154e1) |
| 5 | 158 | Taiti | 1018,70 | `tah-1` | pronto (82549d6) |
| 6 | 160 | Vanuatu | 1005,90 | `van-1` | pronto (02/12, commit "Campeonato Vanuatuense (van-1)") |
| 7 | 167 | Papua-Nova Guiné | 969,14 | `png-1` | pronto (60aaa017) |
| 8 | 188 | Ilhas Cook | 877,87 | `cok-1` | pronto (02/12, commit "Campeonato Cookense (cok-1)") |
| 9 | 189 | Samoa | 876,41 | `sam-1` | pronto (02/12, commit "Campeonato Samoano (sam-1)") |
| 10 | 191 | Samoa Americana | 871,61 | `asa-1` | pronto (15/12, 5bcde1eb) |
| 11 | 198 | Tonga | 835,64 | `tga-1` | pronto (15/12, e955be10) |
| — | — | Tuvalu | sem ranking (não é da FIFA) | `tuv-1` | pronto em 22/12 (47bf8c84) |
| — | — | Kiribati | sem ranking (não é da FIFA) | `kir-1` | pronto em 22/12 (823027d5; **fase 1 concluída**) |

Fase 2 (copas nacionais, `<pais>-copa`), na mesma ordem, começada em 16/12 (o Guilherme concordou em deixar Tuvalu e
Kiribati para o fim e passar às copas):

| OFC | Seleção | Copa | Slug | Estado |
|---|---|---|---|---|
| 1 | Nova Zelândia | Chatham Cup | `nzl-copa` | pronta em 16/12: partes 1 (e5a7c3af), 2 (89b2c888) e 3 (1998-2026, commit "Chatham Cup, parte 3") |
| 2 | Ilhas Salomão | Knockout Championship (2011-2012) | `sol-copa` | pronta em 16/12 (fd6bf7f1) |
| 3 | Fiji | FACT, Fiji FA Cup Tournament (1991-2026) | `fij-copa` | pronta em 16/12 (8212d77b) |
| 4 | Nova Caledônia | Coupe de Calédonie (1954-2026) | `ncl-copa` | pronta em 16/12 (426942c3) |
| 5 | Taiti | Coupe de Polynésie / Tahiti Nui (1938-2026) | `tah-copa` | pronta em 16/12 (e4c545a8) |
| 6 | Vanuatu | não há copa nacional (decisão de 16/12; ver "Vanuatu: sem copa") | — | pulada |
| 7 | Papua-Nova Guiné | não há copa nacional de clubes (decisão de 16/12; ver "Papua-Nova Guiné: sem copa") | — | pulada |
| 8 | Ilhas Cook | Cook Islands Cup (1950-2026) | `cok-copa` | pronta em 16/12 (960778f4) |
| 9 | Samoa | Cup / FA Cup / National Cup / Samoa Cup (9 edições, 1997-2014) | `sam-copa` | pronta em 22/12 (ff23b43e) |
| 10 | Samoa Americana | FFAS President's Cup (2010, 2012-2014) | `asa-copa` | pronta em 22/12 (d230cb0b) |
| 11 | Tonga | Tonga Chronicle Cup / Coca-Cola Trophy / TFA Cup / Challenge Cup (18 edições) | `tga-copa` | pronta em 22/12 (5dd5645e) |
| — | Tuvalu | Independence Cup (28 edições, 1988-2024) | `tuv-copa` | pronta em 23/12 (ficou para trás: a fase 2 fechou antes da tuv-1) |
| — | Kiribati | não há copa nacional de clubes com fonte (a "National Day Tournament" de 2025, na RSSSF kiri2025, é de Tarawa, edição única) | — | pulada (23/12) |

**Fase 2 concluída em 22/12.** O Guilherme escolheu fechar a fase 1 primeiro: Tuvalu (`tuv-1`, pronto em 22/12) e Kiribati
(`kir-1`, pronto em 22/12): **fase 1 concluída**.

Fase 3 (2ªs divisões, `<pais>-2`), na mesma ordem, começada em 22/12, com pesquisa e escopo antes de cada uma:

| OFC | Seleção | 2º nível | Slug | Estado |
|---|---|---|---|---|
| 1 | Nova Zelândia | ligas regionais e das federações em paralelo, como grupos | `nzl-2` | pronta em 22/12: parte 1 (1970-1992, 0403fba9) e partes 2 a 4 (1993-2026, 4acc7d5d) |
| 2 | Ilhas Salomão | não há 2ª divisão nacional (liga de Honiara em paralelo à S-League) | — | pulada (aprovado 23/12) |
| 3 | Fiji | zonas do 2º nível + final nacional (26 edições, 1985-2026) | `fij-2` | pronta em 23/12 (multiagente; 0c2fd677) |
| 4 | Nova Caledônia | Promotion d'Honneur (Nord, Sud, Îles; 2002-2026) | `ncl-2` | pronta em 23/12 (multiagente; 0c2fd677) |
| 5 | Taiti | 2ª divisão de Tahiti (1965-2025/26) | `tah-2` | pronta em 23/12 (multiagente; 0c2fd677) |
| 6 | Vanuatu | 1ª liga de Port Vila como feeder do nacional (2009/10-2025/26) | `van-2` | pronta em 23/12 (multiagente; 0c2fd677) |
| 7 | Papua-Nova Guiné | não há 2ª divisão nacional (NSL/PSL fechada) | — | pulada (aprovado 23/12) |
| 8 | Ilhas Cook | liga de reservas extinta (só campeões) | — | pulada (aprovado 23/12) |
| 9 | Samoa | 2º nível de Upolu (13 edições, 1984-2023) | `sam-2` | pronta em 23/12 (multiagente; 0c2fd677) |
| 10 | Samoa Americana | Division 2 da FFAS Senior League (2012-2015) | `asa-2` | pronta em 23/12 (multiagente; 0c2fd677) |
| 11 | Tonga | 2ª divisão de Tongatapu com acesso (6 edições, 2009-2023) | `tga-2` | pronta em 23/12 (multiagente; 0c2fd677) |
| — | Tuvalu | B e C-Division são ligas de times B e C, sem acesso | — | pulada (aprovado 23/12) |
| — | Kiribati | não há 2º nível com fonte | — | pulada (aprovado 23/12) |

Pesquisas de escopo dos outros países (workflow multiagente de 22/12): `coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`,
com recomendação, alternativas e as decisões de cada um. Aprovadas pelo Guilherme em 23/12 (todas as recomendações);
construídas no mesmo dia por um multiagente (um subagente por competição). **Fase 3 concluída.** Próximo: a fase 4
(o resto: ver as notas "fase 4" nas seções de escopo), com pesquisa e escopo antes.

### Estado de cada competição

1. **Nova Zelândia (`nzl-1`): pacote pronto e commitado em 23/11 (`d7a6379`, sem push)**; falta o agente 1 carregar. Recado
   de fim de coleta no fim de `docs/coleta/pedidos-oceania.md`.
2. **Taiti (`tah-1`): commitado em 24/11 (`82549d6`, sem push)**; falta o agente 1 carregar.
3. **Nova Caledônia (`ncl-1`): commitada em 24/11 (`8f154e1`, sem push)**, junto com as colunas de pontos do Taiti; falta o
   agente 1 carregar. Recado no fim de `docs/coleta/pedidos-oceania.md`. Fiji depois.
4. **Fiji (`fij-1`): commitado em 24/11 (`8fa059a`, sem push)**; falta o agente 1 carregar. Recado no fim de
   `docs/coleta/pedidos-oceania.md`.
5. **Papua-Nova Guiné (`png-1`): commitada em 25/11 (`60aaa017`, no GitHub)**; falta o agente 1 carregar; teste de carga OK.
   Recado no fim de `docs/coleta/pedidos-oceania.md`.
6. **Ilhas Salomão (`sol-1`): commitada e no GitHub em 25/11**; falta o agente 1 carregar; teste de carga OK.
   Recado no fim de `docs/coleta/pedidos-oceania.md`.
7. **26/11 — correções do plano (seção 3), commitadas e no GitHub** (commit "Coleta Oceania: correções do plano único"):
   leitor comum (`rsssf_oce.py`) trazido de novo do `rsssf_sul.py` (data no título da fase e autores em duas linhas); as
   seis ligas reimportadas e comparadas (mesmos jogos; ganharam datas de playoff e o lado do visitante nos autores; png-1
   +38 gols com autor, sol-1 +7); README da documentação sem o "2ªs divisões"; pedido de recarga ao agente 1 no fim de
   `docs/coleta/pedidos-oceania.md`.
8. **Vanuatu (`van-1`): pacote pronto em 02/12** — o campeonato nacional (2010-2026), pela recomendação (o Guilherme
   respondeu "continue"); decisões abaixo, em "Vanuatu: escopo"; teste de carga OK; recado no fim de
   `docs/coleta/pedidos-oceania.md`. **A confirmar com ele:** o campeão de 2016 e 2018 (ver "Vanuatu: escopo").
   Campeão de 2016 e 2018: o Guilherme respondeu só "ok" (fica a lista do nacional).
9. **Ilhas Cook (`cok-1`): pacote pronto em 02/12** (escopo aprovado; decisões abaixo, em "Ilhas Cook: escopo"); teste de
   carga OK; recado no fim de `docs/coleta/pedidos-oceania.md`; no GitHub (edda2b6a).
10. **Samoa (`sam-1`): pacote pronto em 02/12** (escopo aprovado; decisões abaixo, em "Samoa: escopo"); teste de carga OK;
   recado no fim de `docs/coleta/pedidos-oceania.md`. **Próxima: Samoa Americana (`asa-1`)**, com pesquisa a fundo e escopo
   antes.
11. Depois, na ordem do ranking (tabela acima): `asa-1` e `tga-1` (feitas em 15/12); Tuvalu e Kiribati só no fim.
12. **09/12 — correções da revisão de 03/12** (plano em `docs/revisao/plano-coleta-oceania.md`, 14 ids; o Guilherme mandou
   fazer o bloco "Antes da próxima coleta" antes da `asa-1` e seguir o plano de cima para baixo): todos tratados; as 9 ligas
   reimportadas (mesmos jogos, salvo os ids) e testadas; varreduras da revisão rodadas nos bancos de teste (389 -> 361
   alertas); ids e o que ficou aberto no fim de `docs/coleta/pedidos-oceania.md`. Os pacotes publicados de 6 ligas eram de
   uma versão anterior do leitor comum: a reimportação trouxe as datas de título e os autores em duas linhas que o commit
   "correções do plano único" já tinha no código.
13. **10/12 — pendências que sobraram da revisão** (pesquisa a fundo de 09/12; o Guilherme aprovou as recomendações):
   - Admiralty Palaiau e Admiralty Island juntos em "Admiralty Island" (png-1, 76 clubes);
   - nzl-1: os 30 jogos regionais de 2025 sem data ganharam a do soccerassociation.com (`coleta/nzl-1/baixar_soccerassociation.py`,
     ligado em `ler._wiki_regional` por `SA_TEMPORADAS`); datas de título da RSSSF que o leitor não pegava (semifinais e
     final preliminar de 1996, de 1996/97 e a final preliminar de 2003) pelo `CORRIGE`; 1996, North Shore x Wellington
     United: o ultimatenzsoccer dá 2-2, vale o 0-0 da RSSSF (na observação);
   - nzl-1, ligas regionais de 2022-2025 com o soccerassociation.com (`SA_TEMPORADAS`): 937 jogos ganharam data (ficam 2
     sem, mando trocado entre as fontes); 4 placares da matriz da Wikipédia trocados pelos dele, porque fecham a tabela da
     RSSSF (2023: 3 da Central League; 2024: FC Twenty 11 1-4 Ferrymead Bays), e 3 em que a Wikipédia fecha ficam, com o
     placar dele na observação; 2025: o jogo que faltava na Central (Petone 2-1 Wellington Phoenix Reserves) e Wanaka 0-5
     Nelson Suburbs entram (`explicacoes.JOGOS_SA`), e o Dunedin x Coastal Spirit repetido do ogol sai; 7 datas do ogol
     trocadas pelas dele (um dia de diferença). As tabelas de 2022, 2023 e 2025 Central fecham.
14. **11/12 — parecer da revisão (reconferência de 10/12):** 13 dos 14 ids corrigidos (aberto só o NZL1-004, mata-mata de
   1994 sem data). Pedidos antes de voltar a coletar, feitos: RC5-047 e RC5-048 (linhas de data com texto, no leitor comum),
   RC5-049 (fonte das linhas do Lae City e do Admiralty na tabela de PNG 2014) e RC5-050 ("placar em campo None-None"); as 9
   ligas reimportadas (mesmos jogos) e testadas; varreduras 361 -> 351 alertas, nenhum novo. Ids no fim de
   `docs/coleta/pedidos-oceania.md`. Commit 1f28933d (15/12, no GitHub); a reconferência do agente de revisão ainda não
   voltou.
15. **Samoa Americana (`asa-1`): pacote pronto em 15/12** (escopo aprovado; decisões abaixo, em "Samoa Americana: escopo");
   teste de carga OK; varreduras da revisão no banco de teste sem alerta novo de erro (só os esperados: edições só com o
   campeão ou só a tabela, 1997 e 2000 com jogos sem tabela, e o 3º lugar no mesmo dia da final); recado no fim de
   `docs/coleta/pedidos-oceania.md`. No GitHub (5bcde1eb, 15/12).
16. **Tonga (`tga-1`): pacote pronto em 15/12** (escopo aprovado; decisões abaixo, em "Tonga: escopo"); teste de carga
   OK; as 3 tabelas conferíveis (2013, 2021, 2022) fecham sem divergência; campeões iguais aos da Wikipédia; varreduras
   da revisão sem alerta novo de erro (só os esperados: edições só com o campeão ou só a tabela, edições com parte dos
   jogos, ordem final sem jogos e o 3º lugar no mesmo dia da final; o W.O. de 2021 com a mesma data de outro jogo do
   Navutoka ficou sem data); recado no fim de `docs/coleta/pedidos-oceania.md`. **Fase 1 por ranking concluída:** faltam
   só Tuvalu e Kiribati (sem ranking da FIFA), deixados para o fim. No GitHub (e955be10, 15/12).
17. **Chatham Cup (`nzl-copa`), fase 2: parte 1 (1923-1964) pronta em 16/12** (escopo aprovado; decisões abaixo, em
   "Chatham Cup: escopo"); 37 edições, 577 jogos; teste de carga OK; final e semifinais (finais das ilhas) conferidas
   com o Ultimate NZ Soccer e a RSSSF (`coleta/nzl-copa/conferir.py`); as divergências que ficam estão em
   `explicacoes.EXPLICACOES`; recado no fim de `docs/coleta/pedidos-oceania.md`. No GitHub (e5a7c3af), e o agente 1 já
   carregou. **Parte 2 (1965-1997) pronta em 16/12:** 33 edições, 4199 jogos, todas as fases (`unzs.ano` + `ler_moderno.py`:
   cada jogo do Ultimate NZ Soccer casado com o da RSSSF e o da Wikipédia); 13 placares divergentes (11 depois dos acertos
   da parte 3), decididos pela regra (em `docs/coleta/nzl-copa.md`); finais das três fontes iguais; teste de carga OK; recado no fim de
   `docs/coleta/pedidos-oceania.md`. No GitHub (89b2c888). **Parte 3 (1998-2026) pronta em 16/12:** 28 edições, 3593 jogos;
   o mesmo `ler_moderno` (RSSSF em quase todos; Wikipédia com data e estádio em metade); 41 placares divergentes, pela
   regra; a final de 2026 da Wikipédia (a da página do ano do Ultimate NZ Soccer está errada); 2021 com `ano_fim` 2022.
   A parte 3 corrigiu também a parte 2: o "Diamond" de 1965-1967 é o Wellington United (9 jogos em dobro saíram).
   **A Chatham Cup está completa** (98 edições, 8.360 jogos). No GitHub (14a3c3a7).
18. **Ilhas Salomão (`sol-copa`): pronta em 16/12** (escopo aprovado; decisões abaixo, em "Ilhas Salomão: escopo da copa");
   o Knockout Championship de 2011 e 2012, 24 jogos, os clubes da sol-1; teste de carga OK; recado no fim de
   `docs/coleta/pedidos-oceania.md`. No GitHub (fd6bf7f1).
19. **Fiji (`fij-copa`): pronta em 16/12** (escopo aprovado; decisões abaixo, em "Fiji: escopo da copa"); a FACT, 35
   edições (1991-2026, sem 2021), 518 jogos, os clubes da fij-1; teste de carga OK; recado no fim de
   `docs/coleta/pedidos-oceania.md`. No GitHub (8212d77b).
20. **Nova Caledônia (`ncl-copa`): pronta em 16/12** (escopo aprovado; decisões abaixo, em "Nova Caledônia: escopo da
   copa"); a Coupe de Calédonie, 71 edições (1954-2026), 549 jogos, 112 clubes (57 só da copa); teste de carga OK; recado
   no fim de `docs/coleta/pedidos-oceania.md`. No GitHub (426942c3).
21. **Taiti (`tah-copa`): pronta em 16/12** (escopo aprovado; decisões abaixo, em "Taiti: escopo da copa"); a copa da
   FTF, 82 edições (1938-2026), 612 jogos, 71 clubes (38 só da copa); teste de carga OK; recado no fim de
   `docs/coleta/pedidos-oceania.md`. No GitHub (e4c545a8).
22. **Vanuatu: sem copa** (16/12, depois de pesquisa a fundo; o Guilherme aprovou pular): não há copa nacional em
   mata-mata.
23. **Papua-Nova Guiné: sem copa** (16/12, depois de pesquisa a fundo; o Guilherme aprovou pular): não há copa nacional
   de clubes em mata-mata.
24. **Ilhas Cook (`cok-copa`): pronta em 16/12** (escopo aprovado; decisões abaixo, em "Ilhas Cook: escopo da copa"); 45
   edições, 104 jogos, os clubes da cok-1; teste de carga OK; recado no fim de `docs/coleta/pedidos-oceania.md`.
   No GitHub (960778f4).
25. **Samoa (`sam-copa`): pronta em 22/12** (escopo aprovado; decisões abaixo, em "Samoa: escopo da copa"); 9 edições,
   58 jogos; teste de carga OK; recado no fim de `docs/coleta/pedidos-oceania.md`. No GitHub (ff23b43e).
26. **Samoa Americana (`asa-copa`): pronta em 22/12** (escopo aprovado; ver "Samoa Americana: escopo da copa"); 4 edições,
   17 jogos; teste de carga OK; recado no fim de `docs/coleta/pedidos-oceania.md`. No GitHub (d230cb0b).
27. **Tonga (`tga-copa`): pronta em 22/12** (escopo aprovado; ver "Tonga: escopo da copa"); 18 edições, 55 jogos, 32
   clubes (11 só da copa); teste de carga OK; recado no fim de `docs/coleta/pedidos-oceania.md`. **Fase 2 concluída**;
   No GitHub (5dd5645e).
28. **Tuvalu (`tuv-1`): pronto em 22/12** (escopo aprovado; ver "Tuvalu: escopo"); 35 edições, 183 jogos, 13 clubes; teste
   de carga OK; recado no fim de `docs/coleta/pedidos-oceania.md`. No GitHub (47bf8c84).
29. **Kiribati (`kir-1`): pronto em 22/12** (escopo aprovado; ver "Kiribati: escopo"); o Te Runga, 17 edições, 431 jogos, 50
   times; teste de carga OK; recado no fim de `docs/coleta/pedidos-oceania.md`. **Fase 1 concluída.** No GitHub (823027d5).
30. **Nova Zelândia, 2º nível (`nzl-2`), parte 1 (1970-1992): pronta em 22/12** (escopo aprovado; ver "Nova Zelândia:
   escopo da 2ª divisão"); 23 edições, 6.904 jogos, 121 clubes (8 times B de clubes da NSL); campeão só de 1970 a 1975;
   teste de carga OK; recado no fim de `docs/coleta/pedidos-oceania.md`. **Fase 3 começada.** No GitHub (0403fba9).
31. **Correção do Courier Rangers (22/12, por ordem do Guilherme):** o "Courier Rangers" de Auckland (Otahuhu) passa a ser
   um clube à parte na nzl-1 (NSL 1978-1979: regra em `coleta/nzl-1/clubes_nzl.py`) e, por herança, na nzl-copa (1968,
   1972-1981: antes o "Christchurch Rangers" somava os jogos dos dois na mesma copa). Pacotes refeitos, carga OK nas duas
   (1 clube novo cada); falta o agente 1 recarregar. No GitHub (88c708c3).
32. **Nova Zelândia, 2º nível (`nzl-2`), partes 2 a 4 (1993-2026): prontas em 22/12** (feitas por um subagente do
   workflow multiagente, conferidas pelo agente: carga OK, parte 1 idêntica); a nzl-2 fica com 57 edições, 20.670 jogos e
   246 clubes; recado no fim de `docs/coleta/pedidos-oceania.md`. Achados abertos (não mexidos): a nzl-copa junta FC Nelson
   e Nelson Suburbs; "Woolston Working Mens Club" (nzl-2) x "Woolston" (nzl-1, nzl-copa); Queenstown x Queenstown Rovers;
   Red Sox x Red Sox Riverside x Red Sox Manawatu; Tauranga City United x Tauranga City.
33. **Fase 3, os outros países (22/12):** pesquisas de escopo em `coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`
   (8 subagentes); propostas: pular Ilhas Salomão, PNG, Ilhas Cook, Tuvalu e Kiribati; fazer fij-2, ncl-2, tah-2, van-2,
   sam-2, asa-2 e tga-2. **Aprovadas pelo Guilherme em 23/12 (todas as recomendações, inclusive as das decisões menores).**
34. **Fase 3, as 7 segundas divisões (23/12): prontas**, feitas por subagentes (workflow multiagente) e conferidas pelo
   agente (carga OK das 7 juntas numa cópia do banco; nenhuma mexeu fora das suas pastas). Recados no fim de
   `docs/coleta/pedidos-oceania.md`; escopos abaixo, em "<país>: escopo da 2ª divisão":
   - `fij-2` (2ª Divisão Fijiana): 26 edições. 526 jogos. 18 clubes;
   - `ncl-2` (Promotion d'Honneur da Nova Caledônia): 21 edições. 1.288 jogos. 108 clubes;
   - `tah-2` (Segunda Divisão Taitiana): 31 edições. 1.803 jogos. 48 clubes;
   - `van-2` (Liga de Port Vila): 17 edições. 1.011 jogos. 20 clubes;
   - `sam-2` (Segunda Divisão Samoana): 13 edições. 288 jogos. 49 clubes;
   - `asa-2` (Segunda Divisão Samoano-Americana): 4 edições. 102 jogos. 13 clubes;
   - `tga-2` (Segunda Divisão Tonganesa): 6 edições. 61 jogos. 35 clubes;
   - pulados (aprovado 23/12): Ilhas Salomão, Papua-Nova Guiné, Ilhas Cook, Tuvalu e Kiribati. **Fase 3 concluída.**
35. **Fase 4 parada (23/12, ordem do Guilherme), sem as 3ªs divisões por enquanto;** pesquisas em
   `coleta/comum-oceania/pesquisa-fase4-2026-12-23.md`. Pontas soltas reanalisadas em
   `coleta/comum-oceania/pontas-soltas-2026-12-23.md` (16 itens, com prioridade).
36. **Correção de identidades da Nova Zelândia (23/12, ordem do Guilherme):** No GitHub (7371f691). FC Nelson separado do Nelson Suburbs na
   nzl-copa (eram 9 jogos do clube contra ele mesmo; ~29 jogos passam ao FC Nelson; o jogo de 2014 da Wikipédia corrigido
   em `explicacoes.CORRIGE`); Woolston Working Mens Club / Woolston WMC = Woolston (regra da nzl-1 até 2006; na nzl-2 o de
   1999 é o Woolston B); Christchurch City de 2000-2001 = o da nzl-1 (na nzl-2, o B), não o Christchurch City AFC;
   Queenstown = Queenstown Rovers; Red Sox de 1998-2004 = Red Sox Riverside; Tauranga City United de 2000 = Tauranga City.
   Mudam a nzl-copa e a nzl-2 (a nzl-1 não muda nos jogos); carga OK nas três. O `testar_carga.py` passa a avisar jogo com
   mandante igual ao visitante. Falta o agente 1 recarregar.
37. **tah-2 com os jogos da FTF de 2015/16 e 2016/17 (23/12, ordem do Guilherme):** 108 + 84 jogos (L2_P1_2015 e
   L2_P1_2016, em `data/coleta/tah-2/ftf/`), que fecham 100% com as tabelas da RSSSF (que continuam valendo: a FTF não tem
   os bônus de 2015/16); 3 regras de clube em `clubes_tah2.py` ("AS PUEU" 2015 = AS Taravao AC; "TEFANA" e "TAIARAPU FC"
   2016 = os times B). A tah-2 passa a 1.995 jogos; as duas edições deixam de ser "jogos incompletos"; carga OK.
38. **Tuvalu, copa (`tuv-copa`), a fase 2 que ficou para trás: pronta em 23/12** (b11b18e3) (feita por subagente, conferida; escopo
   aprovado; ver "Tuvalu: escopo da copa"); 28 edições, 86 jogos, os 8 clubes da tuv-1 (0 novos carregada depois dela);
   carga OK; recado no fim de `docs/coleta/pedidos-oceania.md`. Kiribati: sem copa (fase 2 pulada).
39. **Pontas pequenas (23/12, ordem do Guilherme):** No GitHub (d31a6580). fij-1 de 1991 com o vice (Nasinu) e as notas de 1991 e 1996, pelas
   páginas fiji91 e fiji96 (que a lista de campeões não liga; copiadas para `data/coleta/fij-1/rsssf/`; `VICE_PAGINA` em
   `coleta/fij-1/edicoes.py`); ncl-copa com a data da final de 1988 (16/10, pela newcal88, copiada para
   `data/coleta/ncl-copa/rsssf/`); asa-1 de 2012 com a observação da saída do Vaitogi e do Kiwi (OFC); a nota sobre o OC
   Hmeleck corrigida (não era erro na ncl-copa). Carga OK nas três. Restam: nzl-1 de 2026 (esperar a nz2026 da RSSSF;
   decisão do playoff de acesso a 2027), Waterside Canterbury = Woolston (baixa) e a KIFF Pro League (janeiro).
40. **nzl-1 de 2026 (23/12, ordem do Guilherme: "pode seguir a Wikipédia"):** No GitHub (cb2070ad). a National League 2026 no formato de
   2022-2025 (Northern 132, Central 90, Southern 90, fase nacional 55, final; 368 jogos; campeão Wellington Olympic, nos
   pênaltis contra o Auckland City). Fonte principal: Wikipédia ("2026 New Zealand National League" e o artigo da final);
   conferida com o Ultimate NZ Soccer (367 placares iguais; tabelas regionais iguais), o soccerassociation.com e o ogol
   (nenhum placar diferente; datas do soccerassociation); a RSSSF nz2026 ainda não existe (campeão e vice pela lista
   nzchamp de 20/12). Os 3 jogos do playoff de acesso a 2027 ficam fora, como nos outros anos. 1970-2025 sai igual; 2
   clubes novos (FC Western, Northern AFC, com os nomes da nzl-copa e da nzl-2); carga OK. Feito por subagente,
   conferido pelo agente. Achado: o leitor da Wikipédia agora lê a sigla "WĀN" (Wānaka) e a Southern League de 2025
   poderia sair completa (hoje no `WIKI_FORA`): reavaliar quando o Guilherme mandar. KIFF Pro League: a 2ª fase ainda
   não começou; o campeão deve sair entre fevereiro e maio de 2027 (conferir no fim de janeiro).
41. **Waterside Canterbury = Woolston (23/12, ordem do Guilherme):** o Waterside de Christchurch (Chatham Cup de 1964 a
   1968) é o Woolston, que mudou de nome em 1969 (Ultimate NZ Soccer, DBSouthern/id77: "FORMED 1944 as Waterside ...
   Name changed to Woolston Working Men's Club in 1969", com a ficha dos jogos de 1965-1968; RSSSF sem conflito). Na
   nzl-copa, 8 jogos passam ao Woolston (o de 1964 está na parte 1, já no banco). Carga OK.
42. **Correções da revisão de 23/12, parte 1 de 6: código comum (ordem do Guilherme, 23/12).** No GitHub (66d93b53). O parecer da revisão
   (1ª revisão das 22 competições novas; D-158 a D-175) pediu primeiro o código comum. Feito:
   - **vitória sem placar:** código novo "vit_m"/"vit_v" (nome escolhido pelo Guilherme), no leitor comum ("w-l"/"l-w") e nos
     importadores com leitor próprio (as copas, ncl-2, van-2, asa-2, tga-2, tuv-1, kir-1): 167 jogos deixam de ser "wo";
   - **W.O. de verdade:** "w/o" = W.O. a favor do da esquerda (antes "awd" sem vencedor), "wbd"/"lbd" lidos (a nzl-copa
     ganha os 30 W.O. do NZLC-003 e 1 jogo de 2005 que só a RSSSF tinha), e o placar dado da nota ("[awarded 3-0]") na kir-1;
   - **datas:** "[date?]", "[dates?]", "[dates unknown]", só o mês ("[Jan]") e intervalo ("[Apr 9-11]") deixam o jogo sem data,
     com a nota (antes herdava a data de cima e o texto ia para os autores); "Round 5 [Jun 24?]" = data aproximada;
   - **nota de duas linhas:** o resto da nota ("[awarded 0-3; originally 3-1, Auckland fielded" + "ineligible player]" à
     direita da linha de baixo) volta ao jogo certo; nos "awd" das 1ªs divisões, a nota entra na observação e o placar de campo
     sai do "originally X-Y" / "abandoned at X-Y";
   - **formato** "jogos incompletos..." no começo (8 competições) e a **classificação mínima** das copas (regra acima);
   - **teste de carga:** nas copas, avisa clube em dois confrontos da mesma fase, eliminado que volta e vencedor que some.
   Reimportadas as 31 competições, comparadas com a cópia anterior; os 31 testes de carga OK. Muda também as 1ªs divisões
   que já estão no site (datas, notas, W.O.): o agente 1 precisa recarregar todas. Recado no fim de
   `docs/coleta/pedidos-oceania.md` ("Revisão de 23/12, parte 1"). Partes 2 a 6: nzl-copa; nzl-2 (com a nzl-1); kir-1, asa-1,
   tga-1 e tuv-1; as copas; as 2ªs divisões.
43. **Correções da revisão de 23/12, parte 2 de 6: nzl-copa (ordem do Guilherme, 23/12).** No GitHub (3f0958ef). D-161 a D-165 pela
   recomendação: o Diamond é o Wellington United (o de 1964-1967, ex-Zealandia, fica à parte como "Wellington United
   (1964-1967)"); 1952 com dois campeões (`edicoes.CO_CAMPEOES`); Hospital = Western Suburbs; Tramurewa = Manurewa; o FC
   Nelson continua o Nelson United (nome da nzl-1). Homônimos de outra região com a região no nome (Western Suburbs
   (Wanganui), Shamrock (Hawke's Bay), Eastern Suburbs (Whangarei), Western (Taranaki), Central SC (Blenheim)); 6 nomes
   duplicados juntados; "Waterside Karori" antes de 1988 = Waterside. Leitores: a nota "Final quarter..." não é a final
   (1929); o campo "aet" das caixas da Wikipédia; "{{Start date}}", "Sept." e o ano antes do da edição; só a linha com
   {{goal}} é autor; a região da RSSSF acaba na rodada nacional; o "won N-N but fielded" vira "awd"; o "replay after X
   fielded" é o jogo repetido (1978); a nota "o Ultimate NZ Soccer dá 2-0" nos W.O. Carga OK; avisos de mata-mata 92 -> 49.
   Recado no fim de `docs/coleta/pedidos-oceania.md` ("Revisão de 23/12, parte 2").
44. **Correções da revisão de 23/12, parte 3 de 6: nzl-2 (ordem do Guilherme, 23/12).** No GitHub (00955628). D-158 (Caversham campeão de
   2000: só registro), D-159 (o último da NSL do playoff fora da classificação: `importar.ULTIMO_NSL`; vices de 1973-1975
   Christchurch Rangers, Porirua United, Christchurch Rangers), D-160 (New Plymouth Old Boys = New Plymouth Rangers, nome da
   nzl-1; o "New Plymouth Rangers" de 1989 da nzl-copa fica à parte, "Rangers (New Plymouth)") e D-165 na nzl-2 (FC Nelson =
   Nelson United). AFC Waikato = Waikato United (nzl-copa); Naenae Old Boys, Gisborne City Marist e Rangers AFC Blenheim com
   os nomes da nzl-copa. Observação por jogo (`OBS_JOGO`: playoffs de 1971 e 1974, série de 2001); tabela publicada com 12
   erros de digitação do Ultimate NZ Soccer corrigidos (`TABELA_FIX`); autores dos jogos da RSSSF de 2000-2002; data e
   rodada da RSSSF em 1.630 jogos das ligas regionais de 2000-2005 (`coleta/nzl-2/datas_rsssf.py`: só o de mesmo mando e
   placar); quem subiu para a NSL em 1977-1982 e 1987-1990. Leitor comum: "[?]" = data desconhecida. Carga OK (nzl-2,
   nzl-copa, nzl-1). Recado no fim de `docs/coleta/pedidos-oceania.md` ("Revisão de 23/12, parte 3").
45. **Correções da revisão de 23/12, parte 4 de 6: kir-1, asa-1, tga-1 e tuv-1 (ordem do Guilherme, 23/12).** No GitHub (4fb09f4e). asa-1:
   temporadas com a barra ("1996/97", "1999/2000", "2004/05"; `edicoes.LISTA` liga ao ano da lista de campeões), 1999/2000
   com dois campeões (D-167), 2025 com os 110 jogos da plataforma da federação (Comet). tga-1: 1971/72 com três campeões
   (D-168; `co_campeao` "Veitongo / Ngele'ia"), 2023 com os 36 jogos da plataforma. kir-1: "(!)" depois do placar, o jogo
   repetido de 2006 fora da tabela ("Desempate (jogo repetido)"), os eliminados nos grupos de 2010 e 2019, os times de clubes
   de 2025 à parte (D-175), "Final Table:" não é a final, nome com número nas tabelas, notas da RSSSF. tuv-1: artilheiro de
   2019 (D-75) e "defaulted". Leitor comum novo: `plataforma_comet.py` (páginas em `data/coleta/<slug>/plataforma/`). Carga
   OK nas quatro. Recado no fim de `docs/coleta/pedidos-oceania.md` ("Revisão de 23/12, parte 4").
46. **Correções da revisão de 23/12, parte 5 de 6: as copas (ordem do Guilherme, 23/12; feito em 24/12).** No GitHub (f6744817). D-169 (cok-copa
   1984 só com o campeão), D-170 (tga-copa 2020: o Nukuhetulu nos pênaltis), D-171 (AS Wet = AS Wetr, da Grande Terre, na
   ncl-copa, ncl-1 e ncl-2; o ES Wetr de Lifou à parte). O CORRIGE da cok-copa, tga-copa e ncl-copa aceita também a chave
   (página, linha) e os campos data, placar e autores. Cook Islands News (2011, 2013, 2016, 2017, 2024), Les Nouvelles
   Calédoniennes (2010), Samoa News (2013, 2014); tah-copa: intervalo de datas, a data da FTF, "Oitavas de final", ASPT = AS
   PTT; tuv-copa sem o artilheiro de 2020 (D-75); documentar.py: a ficha das copas. Abertos: TGAC-002 (tongafootball.to
   fora do ar) e FIJC-002 (pede imprensa). Carga OK nas 9. Recado no fim de `docs/coleta/pedidos-oceania.md` ("Revisão de
   23/12, parte 5").
47. **Correções da revisão de 23/12, parte 6 de 6: as 2ªs divisões (ordem do Guilherme, 23/12; feito em 24/12).** No GitHub (c930d3c1). tah-2:
   "acesso" em todo promovido (`importar.subiu`: está na tah-1 do ano seguinte e não na deste); o AS Pueu de 2020 em diante =
   AS Taravao AC (tah-1, tah-copa). ncl-2: sai o jogo do Thio Sport de 2007/08; ES Nengone à parte (D-173); Thuahaïck
   separados (D-172). van-2: Seveners United rebaixado em 2012/13 (D-174); 2011/12 com os 56 jogos do ogol
   (`baixar_ogol.py`, `data/coleta/van-2/ogol/`); 2022/23 na ordem dos pontos (`explicacoes.REORDENA`). fij-2: texto dos
   "awd" sem motivo, data aproximada que bate com outro jogo do clube, o triangular de 2018. asa-2: provável W.O. de
   21/10/2015; o excluído com todos os resultados anulados fica fora da classificação (a regra da sam-2 de 2021). sam-2: nota
   nos jogos com o clube duas vezes no dia. tga-2: cidades. Abertos: FIJ2-011, VAN2-004 (placar do ogol). Carga OK nas 9.
   **As 6 partes do parecer de 23/12 estão feitas**: falta a revisão reconferir e o agente 1 recarregar. Recado no fim de
   `docs/coleta/pedidos-oceania.md` ("Revisão de 23/12, parte 6").
48. **KIR1-001, o pedido da revisão de 24/12 (o único item que segurava a kir-1 fora do site; feito em 24/12).** No GitHub (193a0a7b). Na
   classificação da kir-1, o vencedor da disputa do 3º (também por W.O.) fica em 3º antes dos pontos (D-02): 2017 passa a
   Abemama 3º e Butaritari 4º; 2006, 2023 e 2025 iguais (só a linha de 2017 mudou no pacote). Carga OK. O resto do parecer
   de 24/12 (médio e baixo) fica para quando o Guilherme mandar. Recado no fim de `docs/coleta/pedidos-oceania.md`
   ("Revisão de 24/12: KIR1-001").
49. **O resto do parecer de 24/12, parte 1 de 4: código comum nas 1ªs divisões (ordem do Guilherme, 24/12).** No GitHub (fe0dc4e0). RC5-167:
   intervalo de datas ("[May 13-17]", "Round 1 (Nov 1-2)", "[Sep 8-10?]") = o 1º dia, com "data aproximada (RSSSF: de 13 a
   17/05)", uma regra só (`rsssf_oce.intervalo`; também a tah-copa, que antes ficava sem data); "[early May]", "[End of Nov]"
   sem data, com a nota; o intervalo de dentro de "[Jun 25; postponed from Mar 25-26]" não conta. RC5-140: "~90" = minuto
   aproximado (o "~" saía no nome do autor; os 5 `autores.py`). RC5-139: `rsssf_oce._duas_colunas` (nota aberta que continua à
   direita dos autores volta para a linha do jogo), nota de rodapé "[*]" no jogo marcado, "[?] 4-2 Manu Ura" fora dos autores
   (nota na edição da tah-1), 2ª linha de nota entre colchetes com continuação, e a nota da data só depois do fim da nota aberta.
   RC5-168: png-1 2013, a observação diz que a data é a da rodada do ogol. fij-2: as notas de data também nos abandonados.
   Carga OK nas 10 que mudaram (nzl-1, fij-1, fij-2, cok-1, tah-1, tah-copa, ncl-1, sol-1, png-1, tga-copa). Recado no fim de
   `docs/coleta/pedidos-oceania.md` ("Revisão de 24/12, parte 1").
50. **O resto do parecer de 24/12, parte 2 de 4: nzl-copa (ordem do Guilherme, 24/12).** No GitHub (fa25fa5c). RC5-166 e NZLC-017: o grupo
   regional pelo formato da página (`ler_moderno.ler_rsssf`: a região logo depois do título da rodada = a rodada seguinte é
   nacional; as rodadas dentro da região = tudo regional até "Competition Proper"); "Quaterfinals" (1989), "1st Round" e
   "Qualifying Round" (2000) lidos; quartas, semifinais e final sem grupo. 3.446 jogos com grupo (eram 2.764; 3.456 em
   66d93b53 com os herdados errados). NZLC-003: "Malthouse Greenhithe City" (2000-0028 W.O.). NZLC-006: Maycenvale, South End
   United, Selwyn e Fury juntados (ERROS); o Kawerau fica à parte (o de 2015 é o Kawerau SC). NZLC-014: a data da RSSSF entra
   quando falta a da Wikipédia (+1.258 jogos com data, 1998-2015; final de 2015 em 20/09), e sai a que põe o clube numa fase
   antes da anterior (`importar._ordem_datas`: os 16 do "[Jul 1]" de 2015, 7 de 2003, 2 de 2004). NZLC-015: linha com cartão
   e sem {{goal}} nunca é autor (2023: 401 -> 516 gols com autor); autor do lado que não marcou passa para o outro se a conta
   fecha (1986 Ferris) ou sai (2007 Wrathall e 6 outros). RC5-164 (2005 Royal Navy na 2ª fase) e RC5-165 (1965 Western Suburbs
   (Wanganui), 1968 Northern (Wellington)) em `explicacoes.CORRIGE`. NZLC-016 (as 14 desclassificações com placar de campo)
   ficam "wo" (decisão do Guilherme, 25/12).
51. **O resto do parecer de 24/12, parte 3 de 4: as outras ligas (ordem do Guilherme, 24/12; feito em 25/12).** No GitHub (54b4adaf). NZL2-005:
   os autores dos playoffs de 2000-2002 no gols.csv (o leitor `nzl-1/autores.py`; 13 jogos, 51 gols; 3 ficam no texto: "x2",
   número de gols e "unknown"), o Metro 3-2 Caversham de 2000 com as duas linhas; formato do playoff com o último da NSL
   (4 clubes, 1971-1975 e 2002); tabelas de 2008 e 2017: "os jogos dão" (a RSSSF não tem a tabela). RC5-169: tga-1 2023 com a
   observação dos 36 jogos da plataforma e fontes "RSSSF + TFA (plataforma Comet)" (o mesmo na asa-1 2025). KIR1-010: a nota
   da final de 2013 ("result inferred from footage") na observação ("inferred" e "footage" nas palavras de nota do leitor
   comum). FIJ2-011: artilheiros de 2024 (Malakai Tiwa, 8) e 2026 (4 com 6), plataforma + Wikipédia (`baixar.py`: sl2024,
   sl2026). VAN2-004: o 0-1 do ogol em 30/03/2019 (`baixar_ogol.py`: 2018/19, edição 133644; `explicacoes.CORRIGE`). Carga OK
   nas 7. Recado no fim de `docs/coleta/pedidos-oceania.md` ("Revisão de 24/12, parte 3").
52. **O resto do parecer de 24/12, parte 4 de 4: as copas (ordem do Guilherme, 24/12; feito em 25/12).** No GitHub (ea6b1c5a). TGAC-002: a final de
   2011 = 2-2 depois da prorrogação e 2-1 nos pênaltis para o Marist (notícia da federação, archives-285, pelas cópias do
   Wayback em `data/coleta/tga-copa/tfa/`). NCLC-004: o 18º, 2003/04 US Gélima x AS Poum, "vit_m". RC5-162: na cok-copa, a
   edição só com a final vai para `rsssf_oce.classificacao_minima` (2007 sem os gols 0 e 0). RC5-163: textos da tuv-copa
   (finais "vit_m", sem artilheiros de 2020) e da tah-copa (ASPT = AS PTT). Carga OK nas 5. **O parecer de 24/12 está todo
   feito**, menos o que não tem fonte (NZL1-004, NZLC-005, FIJC-002, NZL2-009). Recado no fim de
   `docs/coleta/pedidos-oceania.md` ("Revisão de 24/12, parte 4").
53. **Revisão de 25/12: D-228 e os consertos (ordem do Guilherme, 25/12: só consertos, nada de fase 4 até ele avisar).** No GitHub (fcad2ea4).
   D-228: intervalo de datas = sem data, com "data entre X e Y/MM (a página dá só o intervalo)", em todas as competições
   (`rsssf_oce.intervalo`: "-", "/", ",", "&"; na linha de data, no título da rodada e no da fase); tah-copa igual; nzl-1 sem
   o 1º dia pelas linhas de cima; nzl-2 com a rodada e sem a data; cok-1 2009 com a data do ogol. RC5-209: os títulos com
   intervalo na nzl-copa (2 jogos no dia: 62 -> 0). RC5-211: sai o 2004-0102 repetido. NZLC-017: "[*] Additional play-off:"
   fecha a região (1971-0056). RC5-212: van-2 2018/19, duas datas do ogol (23/03 e 16/03). fij-1: "Nome (2)" nos autores (+78
   gols). Carga OK nas 13. Recado no fim de `docs/coleta/pedidos-oceania.md` ("Revisão de 25/12").
54. **Ajustes de 25/12: autores da FTF (Taiti) e artilheiros da nzl-1 (liberados pelo Guilherme, 25/12).** No GitHub
   (6f89ec13). `comum-oceania/ftf_jogos.py`: a página de cada jogo da FTF (tps.ftf.pf/games/<id>/, cache em
   `data/cache/ftf-tah/`, fora do git) dá os gols da cronologia (minuto, autor, gol contra, pênalti); o lado sai da mudança
   do placar e a cronologia que não fecha com o placar fica de fora. Resumo por calendário em
   `data/coleta/<slug>/ftf/gols_*.json`; o jogo do pacote casa pelo par de clubes, o placar e a temporada (mando e data
   desempatam). tah-copa: +967 gols (186 jogos, 2016/17 a 2025). tah-1 (`baixar_ftf.py` novo, 10 calendários da Ligue 1
   de 2015/16 a 2024/25): +4316 gols (835 jogos); 2015/16 só 27 de 84 páginas (as outras dão erro 500), 2022/23 e 2023/24
   só a 1ª fase, 2025/26 sem calendário. tah-2: +4442 gols (860 jogos, pelo número do jogo do calendário). Em todos os
   jogos a soma dos autores por lado = o placar. nzl-1: artilheiro de 2000 (Commins Menapi, Nelson Suburbs, 15: RSSSF +
   Wikipédia + a soma dos autores); 1996/97 não fecha, 2001 sem a lista da liga nacional, 2011/12+ só a Wikipédia (D-75
   pede duas). Carga OK nas 4. Recado no fim de `docs/coleta/pedidos-oceania.md` ("Ajustes de 25/12").
55. **Revisão de 26/12, parte 1: os autores da FTF e os artilheiros da nzl-1 (ordem do Guilherme, 29/12).** No GitHub
   (22231585). `ftf_jogos.py`: o acréscimo "90'+4&#039;" (RC5-248; acima de 20 fica só o minuto); placar "-1" ou gol
   ilegível = cronologia que não fecha (RC5-246: 7 jogos, 5 da revisão + Arue 0-1 Dragon 2018/19 e Temanava 0-3 Dragon
   2021/22); 2ª conferência pelo resumo dos autores de cada time no topo da página (time 1 "Nome 15'", time 2 "15' Nome";
   10.477 gols batem; sai o Tefana B 3-1 Papara de 2019/20); `casar()` contra todos os jogos (também os sem gols) e
   mando trocado só com a data a até 3 dias (RC5-245); `nome()` sem "(j)", hífen junto, maiúscula depois do hífen e
   `unificar()` com a grafia da RSSSF no pacote (RC5-249, 29 na tah-1); `seguir_ftf()`: o jogo casado segue a FTF no
   mando e na data, com os da RSSSF na observação (RC5-251: tah-1 7 mandos e 11 datas, tah-copa 2 mandos).
   `clubes_tah.py`: "AS OLYMPIC DE MAHINA", "U17", "TAHITI U19" (RC5-250, +93 jogos). `tah-1/ler.py`: a temporada
   que começa em outubro ou novembro põe julho no 2º ano (RC5-247, 15 jogos). nzl-1 (RC5-252): o motivo certo dos
   artilheiros fora (1996/97 só com a RSSSF, T Stevens 14; 2026: a Wikipédia dá 12 na tabela e 10 na caixa). Números
   de 25/12 corrigidos (RC5-253: 4316 e 4442). Agora: tah-1 4884 gols FTF (927 jogos), tah-2 4411 (855), tah-copa 967
   (186). Os resumos `ftf/gols_*.json` refeitos só pelo cache. Carga OK nas 4.
56. **Revisão de 26/12, parte 2: as datas da D-228 (ordem do Guilherme, 29/12).** No GitHub (16520fc9).
   `rsssf_oce.intervalo()`: também 3 dias ou mais ("Jul 6/7/8") e o que atravessa o mês ("Jun 28-Jul 5", "Sep 30, Oct
   1": "data entre 28/06 e 05/07"); `_linha_de_data` não aceita mais esses como data; "Round 7? [Mar 25, 26]".
   `intervalo_colchete()` para os leitores das copas (ncl-copa, fij-copa, tah-copa: RC5-226). `data_ogol()`: o ogol só
   dá a data dentro do intervalo da RSSSF, com a nota; fora dele, o jogo fica sem data e a do ogol vai para a nota (sol-1
   2019/20); nos 9 importadores das ligas. O re.sub da data com estádio (asa-1, cok-1, png-1, sam-1, sol-1, tga-1,
   van-1, van-2) não apaga mais o 2º dia ("[Nov 18,19]"). nzl-copa: `wikipedia_cc.intervalo()` ("23/24 June": sem
   data, com a nota; RC5-224, 162 jogos; com o dia da RSSSF vale ele); com os dois intervalos, só o da Wikipédia.
   RC5-209 (2009 5ª fase), RC5-210 (nzl-copa 2007; 62 jogos das ligas), RC5-225 (nzl-2 2001-0219 com a rodada 14 e a
   nota). Carga OK nas 14.
57. **Parecer de 29/12 (RC5-252, RC5-383 a 387; ordem do Guilherme, 29/12).** No GitHub (7d95b2cf).
   nzl-1 1996/97: Tim Stevens 14 entra (RSSSF nz97 + Wikipédia "1996–97 National Summer Soccer League", agora em
   `data/coleta/nzl-1/wikipedia/1996-97.wiki`, + a soma dos autores; D-75); a Wikipédia confirma o campeão. FTF:
   `nome()` dá "" à ficha desativada "Ne Pas Utilisé" (tah-2, 4 gols sem autor); `unificar(..., slug)` com a mesma
   referência nas três ligas do Taiti (a RSSSF dos outros pacotes de TAITI, sem acento, hífen e espaço; com duas
   grafias na RSSSF, a mais usada) e chamado também na tah-copa. `rsssf_oce.intervalo()`: "or", "to", "Played ...",
   "between ... and ..." e o mês repetido ("May 17 to May 19"); saiu o ramo "data: X ou Y (RSSSF)"; "[date unknown,
   between Sep 18 and Oct 4]" e a linha "Played May 17 to May 19." (nz02) viram intervalo. tah-1: saiu a correção à mão
   do replay de 1971 (o leitor lê o "[Jul 3 or 4]"); tga-2 2013/14 e tah-2 2007/08 com o texto da D-228; ncl-copa: a
   nota do W.O. não apaga mais a do intervalo. `rsssf_oce.secao_chatham()` (da nzl-copa) e a nzl-2 (`datas_rsssf.py`)
   lê a página sem a Chatham Cup: 5 jogos das ligas regionais de 2000-2002 tinham a data/rodada de um jogo da copa.
   Regras novas D-258 (dia da semana) e D-259 (suspenso e completado): D-258 sem caso na Oceania; D-259 com 6
   candidatos (seção do pedidos-oceania), esperando ordem (muda o número de jogos). Carga OK nas 11.
58. **Parecer de 29/12, 2º (D-261, RC5-423 a 425; ordem do Guilherme, 29/12).** No GitHub (7eba611b).
   D-259 no leitor comum (`_continuados` + `_nota_completado`): a 2ª linha com "remaining N'" ou "second half" é a
   continuação do mesmo jogo: um registro, com o placar final, a data do início e "suspenso em dd/mm/aaaa (aos N', com
   X-Y) e completado em dd/mm/aaaa" (tah-1 2007-08-0030, 2009-10-0068, 2014-15-0060; sam-1 2017 de 57 para 55 jogos, sem
   as 2 correções de samoa2017 131/132); a tah-1 acerta o ano das datas dessa nota; fij-copa 2020-0013 pelo CORRIGE
   ("data"). nzl-2 (`datas_rsssf._abrev`): as abreviações da RSSSF ("Hamilton W", "Utd", "Rov", "Otago Uni", siglas
   "ECB", "PN Marist"), só com um único clube do ano: 2000-2005 com data de 1.586 para 2.369 dos 3.000 jogos regionais.
   nzl-1 2005-06-0089: 15/04 pela Wikipédia (D-245). Textos da D-245 ("(a página dá só o intervalo; dia do ogol/da
   FTF/da Wikipédia)") e da D-246 no intervalo com "?" ("; data incerta (a página: "Mar 2,3?")", no `intervalo()`);
   as 8 expressões que procuram a nota do intervalo aceitam essa parte; os 8 ler.py das ligas não apagam mais o "?";
   saiu a troca de texto da van-2 ("[Mar 2,3?]" -> "[Mar 2 or 3]"). `ftf_jogos.GRAFIAS`: "M.Nui Teata" = Maire Nui
   Teata. Carga OK nas 11.
59. **Parecer de 30/12 e busca de fontes dos 4 abertos (ordem do Guilherme, 30/12).** No GitHub (e3b124fb).
   D-246 no leitor comum (`nota_incerta()`, `NOTA_INCERTA`): "data incerta (a página: 18/05?)" no lugar de "data
   aproximada (RSSSF)" (135 jogos); `asa-1`/`tga-1` ler e importar, fij-2, fij-copa, ncl-copa, ncl-2, nzl-copa
   (`ler_moderno`), ncl-1 (CORRIGE "nota"). nzl-2 `datas_rsssf`: "nthn"/"nth" e a abreviação única antes da semelhança
   (RC5-451, +34 jogos). `_continuados` exige "abd" sem placar na 1ª linha e placar na 2ª (RC5-452). NZL2-009: Papanui
   Redwood e Parklands United (nzl-copa `REGRAS_ANO`, nzl-2 `FIXOS`), pelo banco de clubes do Ultimate NZ Soccer.
   NZL1-004: autores da final de 1994 (`nzl-1/explicacoes.AUTORES`, fonte Ultimate NZ Soccer). NZLC-005: 1999-0076 West
   Harbour (NZ Herald) e 2000-0072 Marist Palmerston North (RSSSF). FIJC-002: RSSSF confirmada (Fiji Village, fijilive,
   Fiji FA); semifinal de 2011 Labasa 1-0 Lautoka (CORRIGE; o "bt" com placar troca a nota). Fontes úteis para todos:
   seção "Parecer de 30/12 e busca de fontes" do pedidos-oceania, item 3 (Papers Past só no navegador). Carga OK nas 19.
60. **Parecer de 30/12, 2º (RC5-471 a 473; ordem do Guilherme, 30/12).** No GitHub (a60abe8e). nzl-copa `clubes_copa.REGRAS`:
   "Motoroa", "Olympic Wellington", "Palm Nth Marist" (RC5-471: 3 jogos de 2000 com a data, e o Marist Palmerston North
   casado com a RSSSF em 1999, 2003 e 2005). fij-copa CORRIGE: chave nova "nota_data" (troca a nota do intervalo); 2001
   semifinal em 28/05 pela Fiji Times (D-245) e a final "depois de 28/05" (RC5-472); 2004, 3 notas com o placar do site da
   Fiji FA (RC5-473). Carga OK nas 2.
61. **Parecer de 30/12, 3º (sem achado novo).** No GitHub (eb678bc0). A nota dos 3 jogos de 2004 da fij-copa leva a URL do
   Internet Archive (`FIJI_FA_2004` no importar). Abertos: NZL1-004 e NZLC-005, que pedem o The Press no Papers Past.
62. **NZL1-004 e NZLC-005 fechados por falta de prova (decisão do Guilherme, 30/12).** Pendência que não tem como ser
   analisada, depois de procurar de verdade, fecha "por falta de prova": o pacote fica como está e o motivo fica escrito
   (pedidos-oceania, seção "Fechados por falta de prova"). Vale para as próximas. A Oceania fica sem abertos.
63. **nzl-1 2021 só com a fase regional (D-304, RC5-545; 30/12).** No GitHub (HASH63). `edicoes.py`: edição "2021" com
   `wiki=True` e só os 3 trechos REGIONAL; `ler._wiki_regional` desde 2021. 230 jogos pela Wikipédia en, 4 casas da Northern
   League pelo Ultimate NZ Soccer (`explicacoes.CORRIGE`, chave ("wikipedia", "2021", ...)); sem campeão, nota "edição sem
   campeão: fase nacional cancelada"; 4 clubes novos no `clubes_nzl.py`. Carga OK.

### Decisões do Guilherme (23/11)

- NZ: começa em 1970; campeão da lista oficial (desde 1993 o da final, com o 1º da fase de liga na observação); 2004 e 2021
  fora; ligas regionais como 1ª fase; "Wellington Phoenix Reserves" para o time reserva.
- Nova Caledônia a partir de 1950; Tuvalu e Kiribati fora por enquanto.
- Taiti (24/11): desde 1948 (a lista oficial); "2025/26" nas temporadas que cruzam o ano (a RSSSF dá o ano final: "1999" =
  1998/99); até 2025/26 (a última terminada); nomes com "AS" ("AS Pirae", "AS Vénus", "AS Tefana", "AS Dragon", "Central
  Sport"); em 1956, 1957 e 1961 vale a RSSSF (a Wikipédia diverge, mas copia uma versão antiga da própria RSSSF: pendência);
  entram as fases do título e do rebaixamento (com o campeão de Mooréa no playoff, quando havia) e a seleção sub-20 ("Tahiti
  U-20", 2008/09); ficam de fora copas, 2ª e 3ª divisões, ligas das outras ilhas, barragens com a 2ª divisão e o Tahiti United
  (liga profissional da OFC).
- Nova Caledônia (24/11, depois de pesquisa a fundo): 2024 fora (abandonada, a federação não declarou campeão); 1963 e 1964 =
  Club Sportif Militaire (RSSSF atual, corrigida no fim de 2025 por recorte de jornal da época; Wikipédia e ogol copiam a
  versão antiga: USC e JS Vallée du Tir); AS Le Nickel = AS Magenta (mesmo clube com outro nome, Wikipédia fr/en e lista de
  fundações da RSSSF); Gaïtcha FCN = Gaïtcha FC, mas ASC Gaïca (Lifou) separado; "Île des Pins" (1961) = AS Kunié; JS Baco =
  "AS Baco"; Entente Gélima separada do US Gélima; nomes oficiais/de uso ("AS Tiga Sport", não "Tiga Sports"). Formato: até
  2001 só a fase nacional (as ligas das províncias eram competições regionais à parte); 2002-2011 liga da Grande Terre como
  1ª fase + playoff com o campeão das ilhas; 2012 em diante Super Ligue única.
- Fiji (24/11, depois de pesquisa a fundo): a 1ª divisão é a liga dos distritos, de 1977 a 2026 (RSSSF e Wikipédia batem em
  todos os anos); fora Inter-District Championship, National Club Championship, Club Franchise League (2004/05-2006), copas,
  2ª divisão e repescagens; 2003 = Ba (decisão da federação em 2006; Olympians em 2º); 2010 = Ba (o título dado ao Lautoka foi
  revogado); nomes = o distrito puro ("Nadi", "Lautoka"...), salvo "Ba FC"; seleções: "Fiji Olympians" (um clube só, 1998-2006),
  "Fiji U-20" (2010), "Fiji Youth Teams" (2011, a campanha somada que a RSSSF dá); os 8 jogos do sub-20 em 2000 foram anulados.
- Papua-Nova Guiné (24/11, depois de pesquisa a fundo): só a National Soccer League / Premier Soccer League, desde 2006 (o
  campeonato amador de clubes de 1976-2005 fica de fora; pode virar competição à parte); 2021 fora (abandonada); a "National
  Premier League" rebelde de 2017-2018 fora; Lae City Dwellers (2014) = Toti City = "Lae City" (os 7 títulos), e o "Lae City
  Dwellers" de 2021 é outro clube; o Hekari aparece como "Hekari United" (PRK Souths, Hekari Souths, PNG Hekari no histórico);
  Gulf Komara = Erema; Morobe United = Gigira Laitepo = Welgris Morobe United; Madang FC = Madang Flying Fox; Rapatona = CMSS
  Rapatona Tigers; Morobe Wawens e Besta PNG United separados; "Central United Port Moresby" (homônimo da NZ). O "Lae FC"
  de 2014 é o Lae City (D-66 d, 09/12/2026, muda a decisão de 24/11 pela prova nova do ogol e da Wikipédia).
  Na coleta (pesquisa na Wikipédia, mesma linha das decisões): Morobe United vem do Tuguba Laitepo Blue Kumuls (2006) e do
  Morobe Kumuls (2007/08); o "Gigira Laitepo United" de 2015/16 (zona sul) é outra franquia; Southern Strikers = Port Moresby
  Strikers; o "Besta PNG FA Under-20" (2009/10, 2010/11) é o Besta PNG United; "Madang Besta" (2007/08) = Besta Madang
  Fighters; "Oro FC" (o "Oro" do banco é do México).
- Ilhas Salomão (25/11, depois de pesquisa a fundo): 1ª divisão = o campeonato nacional de clubes (2000 a 2009/10: torneio
  curto com os melhores de Honiara e os campeões das províncias) e a S-League (2010/11 a 2025), como a lista de campeões da
  RSSSF; fora a liga de Honiara (1947-1999, regional, só campeões), a "S-League" de franquias de Honiara (2004 e 2005), a
  Solomon Cup e o Interprovincial (seleções de província), o Knockout Championship e os playoffs da OFC; 2000-2002 e 2004
  só com o campeão (2004 com a final por W.O.), 2011/12 só a tabela, 2012/13 não houve; 2026 fora até o título sair
  (depende de punições pendentes); 2015/16 = Western United (playoff final, RSSSF; o Solomon Warriors, campeão pela
  Wikipédia, foi o 1º da fase regular); 2024 = Central Coast (RSSSF e Wikipédia; o ogol dá o Real Kakamora); mesmos clubes:
  Solomon Warriors = Uncles = Wantoks, Marist = Marist Fire = Systek Kingz, KOSSA = Fair West, Makuru = JP Su'uria, Real
  Kakamora = Kakamora FC (a seleção de Makira é outra), Laugu United = Blue Boys, Central Coast = CY Strikers, Ghupo = Ghupo
  Wantoks; homônimos de outros países levam a cidade ("Western United Honiara", "Central Coast Honiara", "Southern United
  Honiara"; Kula FC idem se a cidade se confirmar), só quando o nome já existe no banco; pontuação 3-1-0.

### Vanuatu: escopo (proposta de 26/11; o Guilherme respondeu "continue" em 02/12: vale a recomendação)

- Dois candidatos a 1ª divisão: a **liga de Port Vila** (desde 1975; turno e returno; jogo a jogo na RSSSF desde 2007; 1ª
  divisão de fato até 2009; desde 2010 classificatória) e o **campeonato nacional** (National Super League, hoje VFF
  Champions League, desde 2010; título nacional reconhecido pela federação e vaga na OFC; torneio curto, formato muda quase
  todo ano; não houve em 2017 nem em 2022; dados mais fracos).
- **Recomendação mandada:** `van-1` = o nacional, 2010-2026, pela lista da RSSSF (como nas Ilhas Salomão); a liga de Port
  Vila depois, como torneio regional (fase 4). Alternativa: Port Vila como `van-1` (1975-2026) e o nacional à parte.
- Detalhes propostos: Bred Cup/VFF Cup (2004-2009) fora (a Wikipédia conta Tafea 2005 e 2009, Port Vila Sharks 2008);
  2016, 2018 e 2019: campeão o da lista da RSSSF (Nalkutan, Malampa Revivors, Malampa Revivors) e a "decisão do título
  geral" com o vencedor do Top-4 de Port Vila como fase "Desempate..." fora da tabela (Erakor venceu as de 2017 e 2018, o
  Malampa a de 2019); 2017 tem duas "finais" (fevereiro na RSSSF, agosto pela OFC); final de 2015 = 3-0 (a lista da RSSSF
  diz 1-0, a página da temporada e a Wikipédia 3-0); "ABM Galaxy" (o banco já tem Galaxy, Amicale e Classic); dois Siaraga
  (Port Vila e Luganville) separados; 3-1-0.
- **Na coleta (02/12):** a RSSSF chama a decisão de 2018 e 2019 de "VFF NSL Grand Final" e tem uma contagem de "título
  geral" em que o Erakor fica com os títulos de 2016 (decisão de 17/02/2017) e 2018; a lista do nacional (RSSSF e
  Wikipédia) dá Nalkutan e Malampa Revivors. Vale a lista do nacional, como proposto; a pergunta ficou no recado.
  Clubes: associação de cada um pela lista de participantes; "ABM Galaxy"; um Siaraga só (Luganville); dois Rainbow
  ("Rainbow Sanma", "Rainbow Torba"); homônimos: "Santos Luganville", "Rangers (Vanuatu)", "Red Star (Vanuatu)", "AS
  Concord".
- Fontes: RSSSF em `tablesv/` (vanuatuchamp; vanuatuNN até 2009, vanuatuAAAA de 2011 a 2026; não existem vanuatu94-97, 99,
  01, 10, 2008-2010); ogol "National Super League do Vanuatu" (2638: jogos em 2013, 2014 só grupos, 2018, 2020-2023) e
  "Liga Vanuatu" de Port Vila (1748: jogos de 2010/11 a 2022/23); site da federação (vff.vu) só pelo Wayback.

### Ilhas Cook: escopo (aprovado pelo Guilherme em 02/12/2026, depois de pesquisa a fundo)

- `cok-1` = a Round Cup, a liga de clubes de Rarotonga (a ilha principal): a única liga masculina que a federação (CIFA)
  reconhece e a lista de campeões da RSSSF ("Rarotonga club championship"). As outras ilhas têm ligas próprias e ficam de
  fora, como o campeonato de distritos e ilhas de 2018 (seleções), a 2ª divisão, a liga feminina e a pré-temporada; a copa
  (Knock-Out) fica para a fase 2.
- 1950 a 2026; 1950-1991 com `oficial` = "não" (a CIFA e a Wikipédia só reconhecem os títulos de 1992 em diante). Jogos
  completos de 2009 a 2026; 1998/99 a 2008 com parte dos jogos ("jogos incompletos"); 1984 com tabela e mata-mata; o resto
  só o campeão. 2026 entra (terminada: Nikao).
- Campeões: 1992 Tupapa, 1993 Avatiu e 1997 Tupapa (versão principal da RSSSF, igual à CIFA e à Wikipédia; o ogol inverte
  1993 e 1997); 1999 Avatiu (RSSSF, artigo da temporada na Wikipédia e ogol; a lista da CIFA e a da Wikipédia dão Tupapa,
  com o pareamento incerto na página da CIFA: vai no relatório).
- Clubes: "Puaikura" = Arorangi (renomeado em 2013); "Nikao Sokattak" (Sokattack); "Tupapa Maraerenga"; "Matavera" =
  Matavera-Ngatangiia (2019); Avatiu, Takuvaine, Titikaveka; "PTC Coconuts" separado; times B de 2000 ("Avatiu B" etc.)
  como clubes à parte, só nesse ano. Pontuação 3-1-0 (1984: a da tabela, 2-1-0).
- Fontes: RSSSF em `tablesc/` (cookchamp; os arquivos de 1999 a 2006 têm o nome do ano seguinte: cook00 = 1999/00, cook01 =
  2000 ... cook06 = 2005, cook06a = 2006; cook09 = 2009, de 2010 em diante cookAAAA); ogol "Liga Ilhas Cook" (1691; jogos de 2009 a 2026,
  sem 2016 e 2023); CIFA (lista de campeões 1992-2023).

### Samoa: escopo (aprovado pelo Guilherme em 02/12/2026, depois de pesquisa a fundo)

- `sam-1` = a Samoa National League (a liga de Upolu, a ilha da capital), de 1979 a 2026, pela lista de campeões da RSSSF;
  1986-1996 sem campeão conhecido (não entram); fora a liga de Savai'i, as copas (fase 2), a 2ª divisão, a liga feminina e
  os torneios entre ilhas.
- Campeões pela lista da RSSSF (bate com a Wikipédia): 1997-1999 pelo playoff entre campeões; 2000 Titavi (combinado de
  elite, como clube); 2001 Sogi (líder da liga); 2003 Lepea (ANZ Cup; a Premier League foi do Sogi); 2006 e 2007 pela final;
  2019 Lupe ole Soaga (temporada interrompida pelo sarampo, campeão declarado); 2024 Vaipuna (tabela somada; o Lupe ganhou o
  mata-mata, na observação); 2026 Vaipuna (a Wikipédia em espanhol dá o Lupe: conferir).
- 2005: o Tuanaimoto Breeze é o Lepea com outro nome (Wikipédia e nota da RSSSF de 2004; a RSSSF de 2005 tem dúvida e o
  ogol separa).
- Jogos completos em 2003, 2004, 2009/10, 2010/11 e 2018-2026 (RSSSF, mais completa que o ogol); "jogos incompletos" ou só
  a tabela em 1984, 1985, 1999-2002, 2005, 2008, 2012/13 e 2014/15-2017; o resto só o campeão. Pontuação 2-1-0 em 1984,
  1985, 1999, 2000 e 2002; 3-1-0 nos demais.
- Clubes: "Kiwi" (Vailima Kiwi), "Sogi" (Goldstar Sogi), "Lepea" (Strickland Brothers, Tuanaimoto Breeze), "Lupe ole
  Soaga", "Moaula United", "Vaivase-Tai" (o Vaivase-Uta é outro), "Vaitele-Uta" (BSL Vaitele Uta); "Samoa U-20" (2000);
  homônimos: "Cruz Azul (Samoa)", "Central United (Samoa)", "Marist (Samoa)".
- Fontes: RSSSF em `tabless/` (samoachamp; o arquivo nem sempre é o ano da temporada: samoa2010 = 2009/10, samoa2011 =
  2010/11, samoa2013 = 2012/13, samoa2015 = 2014/15, samoa2023 = 2022, samoa2024 = 2023, samoa2025 = 2024, samoa2025a =
  2025; sem páginas para 1979-83, 1986-96, 2011/12 e 2013/14); ogol "Liga Samoa" (2875; rótulos deslocados; jogos só em
  2010/11 e 2018-2023); site da federação invadido (não usar).

### Samoa Americana: escopo (aprovado pelo Guilherme em 15/12/2026, depois de pesquisa a fundo)

- `asa-1` = a liga da federação (ASFA Soccer League; FFAS Senior League de 2008 a 2015, com a Divisão 1 de 2012 a 2015;
  FFAS National League desde 2016), de 1976 a 2025, uma edição por título da lista da RSSSF (amsamoachamp; bate com a
  Wikipédia); fora os anos sem campeão conhecido (1977-80, 1984-91, 1993-96, 1998, 2004, 2006), 2020 (não houve), 2026 (sem
  resultado), a Divisão 2, a President's Cup, o torneio de 7 contra 7 de 2006, a liga dissidente de 2002 e as ligas
  escolares e de base.
- 2000: título dividido (PanSa e Wild Wild West): sem campeão, sem vice e sem classificação (como a D-31), com o único
  jogo conhecido. 1976 (Tafuna Jets, fundado em 1987 pela RSSSF) e 2003 (Manumea, "assumed" pela RSSSF por um anúncio do
  primeiro-ministro de Samoa) ficam, com a observação.
- Clubes: times B separados (Pago Youth B, Lion Heart B, Atu'u Broncos B, Vaiala Tongan B, Tafuna Jets B); o time A com o
  nome do clube; "Konica (Samoa Americana)" (o Konica FC de 2007; há um Konica em Samoa), "Konica Machine" (1996-2005) e
  "Konica Airbase" separados; "PanSa" (Pansa Men's, PanSa East), "Fagatogo Blue" (Fagatogo), "Fagasa Youth" (Fagasa
  CCCAS Youth; o Tupulaga Fagasa de 2024 é outro); o "Pago Boys" do ogol de 2013 é o Pago Youth B.
- Fontes: RSSSF em `tablesa/` (o arquivo nem sempre é o ano: amsamoa97 = 1996/97, amsamoa00 = 1999/2000, amsamoa05 =
  2004/05, amsamoa07a = 2007, amsamoa07 = o 7 contra 7 de 2006; não há páginas de 1976-96, 1998, 1999, 2001 e 2020); ogol
  "Liga Samoa Americana" (753; jogos só em 2009, 2013, 2014, 2018, 2021-2023; a "2015" repete 2014; em 2023 o ano das datas
  está errado; 2014 e 2018 com placares de preenchimento): só a grafia para os escudos e a conferência; Sofascore (21134)
  conferiu a tabela de 2025.

### Tonga: escopo (aprovado pelo Guilherme em 15/12/2026, depois de pesquisa a fundo)

- `tga-1` = o campeonato de clubes da federação (Lion Shield e A Grade nos anos 1970 e 1980; Tongatapu Inter Club
  Championship de 1984 a 1991; Tonga Club Championship nos anos 1990; Major League desde 2002), de 1969/70 a 2025, uma
  edição por título da lista da RSSSF (`tablest/tongachamp.html`; as páginas de Tonga ficam em `tablest/`, não em
  `tablesa/`).
- Fora: 1972-73, 1976-77, 1979, 1992-93 e 1995-97 (sem campeão conhecido); 2010, 2020 e 2024 (não houve; 2020 teve só a
  Challenge Cup); 2026 (o Folaha ganhou a "stage one" em 05/12; não se sabe se há 2ª etapa).
- 1971/72 (título dividido entre Kolofo'ou, Veitongo e Ngele'ia) e 1991 (a RSSSF não sabe o campeão, mas tem 11 jogos):
  edições sem campeão, como a D-31 e o 2000 da Samoa Americana.
- 1984-1991: o campeonato de clubes de Tongatapu, contado como título nacional pela RSSSF e pela Wikipédia.
- 1994: só o campeão (a página só tem a final da Coca-Cola Trophy, uma copa). 2021: só a Premier League da 2ª etapa (a 1ª
  juntou 24 clubes de todas as divisões para separar as divisões). 2022: a final com o 9-1 do Oceania Football Center (a
  RSSSF só diz "bt"). 2025: só o campeão (Nukuhetulu; a federação fala em "2024-25" e "Senior Men's Division").
- Clubes: Lotoha'apai é um clube só, "Lotoha'apai United" (SC Lotoha'apai, Loto Ha'apai FC; da vila de Veitongo),
  separado do Veitongo FC; os No.2 são clubes separados ("Kolofo'ou B"); "Marist (Tonga)" e "Satellite (Tonga)" com o país
  (Marist nas Ilhas Salomão, Satellite FC na Costa do Marfim). Nomes das edições pelo título da página ("1977/78", não
  "1978").
- O ogol ("Liga Tonga", id 2873) só tem o campeão, sem jogos nem tabela: fica de fora.

### Fiji: escopo da 2ª divisão (aprovado pelo Guilherme em 23/12/2026, depois de pesquisa a fundo)

`fij-2` = o 2º nível da liga dos distritos de Fiji: Senior Division, Premier League (Second Level), Premier Division e, desde 2015, Senior League. São 26 edições, os anos em que as zonas ou a final aparecem numa fonte: 1985, 1986, 1998, 1999, 2003-2010 e 2013-2026. As zonas são os grupos da 1ª fase; as finais de zona, o triangular/quadrangular e a final nacional são as fases seguintes; o campeão é o vencedor da final. Fica fora a repescagem com o último da 1ª divisão (só na observação), e também os 9 anos que só têm a repescagem (1982, 1984, 1991, 1993, 1994, 1996, 2001, 2011, 2012), o IDC, o Battle of the Giants, o campeonato de clubes de 2005, o "Second Level Tournament" de 2004 e as ligas locais. Fontes: RSSSF (as páginas da fij-1), a plataforma de resultados da federação e da OFC (zonas de 2019 Vanua Levu, 2020, 2025, 2026; hora e estádio em 2024) e a Wikipédia (matriz de Viti Levu de 2019; vencedores das zonas desde 2014). Código: `coleta/fij-2/baixar.py`, `plataforma.py` (leitor da plataforma e das matrizes da Wikipédia) e `importar.py` (trechos em `EDICOES`; clubes pelo `clubes_fij.py` da fij-1, carregado com importlib, mais os 9 novos).

Pesquisa: `coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`. Decisões e números: recado de 23/12 em
`docs/coleta/pedidos-oceania.md`.

### Nova Caledônia: escopo da 2ª divisão (aprovado pelo Guilherme em 23/12/2026, depois de pesquisa a fundo)

`ncl-2` = a Promotion d'Honneur, de 2002 a 2026, sem 2011, 2012, 2021, 2024 e 2025, numa edição por temporada com os nomes da ncl-1. Os grupos da fase "Promotion d'Honneur" são a PH Nord e a PH Sud da Grande Terre (a PH Grande Terre única em 2013-2015), o Championnat des Îles desde 2012 e as PH de Lifou, Maré e Ouvéa só em 2022 e 2026. A "Barragem" com a Super Ligue entra em 2016, 2018, 2019, 2022 e 2023, e o "Playoff das PH" em 2020. Nenhuma edição tem campeão (D-31); o 1º de cada grupo está na tabela publicada. Ficam de fora tudo antes de 2002, o 3º nível, as copas e as PH das ilhas fora de 2022 e 2026. A fonte é a RSSSF (newcal02 a newcal2026, copiadas da ncl-1; a newcal2026 foi baixada de novo em 23/12). O código está em `coleta/ncl-2/importar.py` (trechos, tabelas, `MANUAL`, `CONSERTA`, `OBS`) e `clubes_ncl2.py` (copa + EXTRA).

Pesquisa: `coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`. Decisões e números: recado de 23/12 em
`docs/coleta/pedidos-oceania.md`.

### Taiti: escopo da 2ª divisão (aprovado pelo Guilherme em 23/12/2026, depois de pesquisa a fundo)

a `tah-2` é a 2ª divisão da ilha de Tahiti, de 1965 a 2025/26, em 31 edições. Teve vários nomes: Première Division, Division 1, Division d'Excellence, Division 2, Ligue Vini e Ligue 2. Entram os playoffs mistos e as barragens com a 1ª divisão (e com a 3ª) como fase final. O campeão é o 1º da 2ª divisão, mesmo time B sem acesso. Ficam fora Mooréa e as outras ilhas, a Deuxième Division e as copas da 2ª divisão. Fontes: a RSSSF (as páginas da tah-1 mais a tahiti65) e a FTF (tps.ftf.pf, de 2017/18 a 2025/26, fonte principal). O código está em `coleta/tah-2/`: `ftf.py`, `clubes_tah2.py`, `explicacoes.py` e `importar.py`, mais os dois `baixar_*.py`.

Pesquisa: `coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`. Decisões e números: recado de 23/12 em
`docs/coleta/pedidos-oceania.md`.

### Vanuatu: escopo da 2ª divisão (aprovado pelo Guilherme em 23/12/2026, depois de pesquisa a fundo)

`van-2` é a 1ª divisão da liga de Port Vila (PVFA Lik - Premia Divisen; Super League desde 2024/25), que é o 2º nível de Vanuatu e alimenta o nacional (`van-1`). Vai de 2009/10 a 2025/26, com uma edição por título da lista da RSSSF (17). O campeão é o da temporada regular. O Top-4 de 2016 a 2019/20 entra como fase "Desempate da vaga (Top-4)", fora da tabela. Ficam fora as repescagens, a 2ª divisão de Port Vila, Luganville e as províncias; as edições de 1975 a 2009 ficam para a fase 4. A fonte são só as páginas da RSSSF da `van-1`. Clubes como na `van-1`, mais 10 novos de Port Vila, entre eles o "Siaraga Port Vila". O código está em `coleta/van-2/`: `edicoes.py` (trechos e `LINHA_ANO_FIM`), `ler.py` (leitura e conferência), `clubes_van2.py` (que carrega o `clubes_van.py` pelo caminho), `explicacoes.py` e `importar.py`.

Pesquisa: `coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`. Decisões e números: recado de 23/12 em
`docs/coleta/pedidos-oceania.md`.

### Samoa: escopo da 2ª divisão (aprovado pelo Guilherme em 23/12/2026, depois de pesquisa a fundo)

- `sam-2` = o 2º nível de Upolu, abaixo da sam-1, com acesso e rebaixamento: 13 edições com campeão ou tabela (1984, 2001, 2004, 2010/11, 2012/13, 2014/15, 2016, 2017, 2018, 2020, 2021, 2022, 2023).
- Jogos completos em 2004, 2010/11 e 2018; só a tabela em 2014/15, 2016, 2021 (a revisada, com a original na observação), 2022 e 2023 (dois grupos, sem campeão, D-31); só o topo em 2017 e 2020 (Samoa Observer); só o campeão em 1984, 2001 e 2012/13.
- Times B dos clubes da Premier à parte ("Kiwi B"); os outros clubes com os nomes da sam-1 (`clubes_sam.py`).
- Fora: o 3º nível (Division Three de 1984, Second Division de 2004, 2021 e 2022), Savai'i, os anos só com fragmentos (2000, 2002, 2003, 2005, 2007, 2008) e os playoffs de acesso (na observação). Ilhas Cook: sem 2ª divisão (liga de reservas extinta), pulada.
- Fontes: RSSSF (as páginas da sam-1, copiadas para `data/coleta/sam-2/rsssf/`) e o Samoa Observer (sport/75329 de 2020; sport/16667 de 2018).
- Código: tudo em `coleta/sam-2/importar.py`.

Pesquisa: `coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`. Decisões e números: recado de 23/12 em
`docs/coleta/pedidos-oceania.md`.

### Samoa Americana: escopo da 2ª divisão (aprovado pelo Guilherme em 23/12/2026, depois de pesquisa a fundo)

`asa-2` = a Division 2 da FFAS Senior League, de 2012 a 2015 (4 edições). Antes de 2012 e desde 2016 houve uma liga só. 2012 e 2013 estão completas. O playoff de 2013 (Vaiala Tongan 3-1 Black Roses) é a fase "Desempate da promoção (contra a 1ª divisão)", e o de 2012 fica na observação, porque não tem placar. 2014 e 2015 entram como "jogos incompletos". Em 2015, os jogos do Tafuna Jets, que foi excluído, ficam "n/p". Fora ficam a Divisão 1 (asa-1), a President's Cup (asa-copa) e o "Shield"/"Cup Match". As fontes são a RSSSF (amsamoa2012 a amsamoa2016, copiadas para `data/coleta/asa-2/rsssf/`). Os clubes vêm de `coleta/asa-1/clubes_asa.py`, carregado com importlib. Todo o código está em `coleta/asa-2/importar.py`, com o leitor comum.

Pesquisa: `coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`. Decisões e números: recado de 23/12 em
`docs/coleta/pedidos-oceania.md`.

### Tonga: escopo da 2ª divisão (aprovado pelo Guilherme em 23/12/2026, depois de pesquisa a fundo)

`tga-2` é o 2º nível da TFA Major League em Tongatapu, nos anos com acesso documentado e com campeão ou jogos: 2009 e 2010/11 (First Division), 2013/14 (Division 1, sem campeão, D-31), 2019 (Division I), 2021 (Division II da Stage II) e 2023 (Men's Division II, só a final). Ficam fora 2015 e 2022 (sem campeão e sem jogos), 2006 (não se sabe qual é a 2ª divisão), os anos 1970-2002 (escopo B), as divisões de baixo, a Stage I de 2021 e os playoffs de acesso sem resultado. As fontes são as páginas da RSSSF já baixadas pela tga-1 (tonga09, tonga2011, tonga2014, tonga2019, tonga2021), a federação para 2023 (cópia em `data/coleta/tga-2/tfa/`) e o Oceania Football Center para conferir 2019. O código está todo em `coleta/tga-2/importar.py`: leitor comum `rsssf_oce` e nomes por `clubes_tga`, carregado com importlib.

Pesquisa: `coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`. Decisões e números: recado de 23/12 em
`docs/coleta/pedidos-oceania.md`.

### Nova Zelândia: escopo da 2ª divisão (aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo)

- Nunca houve 2ª divisão nacional: o 2º nível sempre foram ligas regionais em paralelo. `nzl-2` = uma edição por
  temporada, com as ligas regionais como grupos da 1ª fase; campeão só onde houve decisão nacional (o playoff de acesso à
  NSL de 1970 a 1975, pela RSSSF); nos outros anos sem campeão (D-31), com o campeão de cada liga no 1º do grupo e na
  observação.
- Em partes, um commit cada: **parte 1 = 1970-1992** (pronta 22/12): a divisão de cima da Northern (Premier League em 1970,
  Div One 1971-1983, Premier 1984-1992), da Central (Div One, Premier em 1992) e da Southern League (Div One; zonas Norte e
  Sul em 1974 e 1980-1986, com final de ida e volta ou playoff de 4). Partes 2 (1993-2003: as ligas regionais ao lado da
  Superclub e da Summer League, 2º nível discutível; a Central 2000-2003 tem lacuna), 3 (2004/05-2020/21: as ligas
  amadoras abaixo da liga de franquias, sem acesso) e 4 (2021-2026: NRFL Championship, Central League 2 e ligas do sul,
  pela regra da nzl-1 em que as ligas regionais são a 1ª fase da liga nacional): **feitas em 22/12** (o Guilherme mandou
  finalizar a fase 3 pela recomendação). Detalhe na docstring de `coleta/nzl-2/importar.py`: 1993-1999 Northern e
  Central Premier e Southern (zonas ou Premier; Mainland em 1998-1999); 2000-2003 as cinco ligas das federações (Northern,
  Capital, Central Federation, Mainland, Football South) com finais de zona e série de acesso pela RSSSF (campeão 2000
  Caversham, que perdeu depois o jogo com o último da liga nacional: confirmado pelo Guilherme em 23/12; 2001 North Shore United; 2002
  Caversham); 2004-2020 Northern (2009 com playoff do título; 2010 classificatória G e Premier P), Central League,
  Mainland e Football South (2018-2019 com a Southern League na 2ª fase); 2021-2026 NRFL Championship, Capital e Central
  Federation (2021-2024), Central League 2 (2025-2026), Mainland (2021), Canterbury e Nelson (2023-2025, só tabela da
  RSSSF) e Football South. Times B só nos anos em que a liga nacional era do mesmo inverno (1970-1995, 1999-2003,
  2021-2026).
- Fontes: Ultimate NZ Soccer (ultimatenzsoccer.com, Jeremy Ruane: matriz e tabela de cada liga e ano, notas de rodapé,
  finais da Southern League, quadro de honra; `coleta/nzl-2/baixar_unzs.py` e `unzs.py`) e RSSSF (`data/coleta/nzl-1/
  rsssf/`, os playoffs nacionais). Clubes pela nzl-copa (`coleta/nzl-2/clubes_nzl2.py`): times B dos clubes da NSL à
  parte; "Courier Rangers" (Auckland) separado do Christchurch Rangers (também na nzl-1 e na nzl-copa desde 22/12).
- Fora: as divisões de baixo (Div Two em diante), os playoffs pós-temporada da Northern (1984-1992) e da Central (Top Four,
  1988-1989), que não davam o título nem o acesso, e o playoff da Div Two da Southern.

### Kiribati: escopo (aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo)

- `kir-1` = o Te Runga (campeonato nacional desde 1984, parte dos Jogos Nacionais): torneio entre as seleções das ilhas e
  dos conselhos de Tarawa (Betio Town Council = BTC, Tarawa/Teinainano Urban Council = TUC, North Tarawa = ETC), com 4 grupos
  e mata-mata; uma edição por título da lista da RSSSF (`tablesk/kirichamp.html`): 17, de 1984 a 2025. Fora 2014 (campeão
  desconhecido; a Wikipédia dá o Christmas, sem fonte) e os anos sem torneio.
- 2025: jogado por clubes (nomes de patrocinador); fica o DJ Joren Trading campeão (a RSSSF o conta como TUC, mas o TUC/
  "Teinainano Urban Council FC" jogou o mesmo torneio à parte). Os vices e placares da Wikipédia de 1987-2009 (sem fonte)
  só na observação. "Christmas" = Kiritimati; os segundos times ("Tarawa Urban Council 2", "Arorae 2") à parte.
- Fora: a KIFF Pro League (a liga de clubes de 2026, ainda sem campeão: entra quando tiver), as copas de clubes de Tarawa
  (Tarawa Cup, BKL Cup, Tarawa Champions League) e torneios de empresas. Código: tudo em `coleta/kir-1/importar.py` (leitor
  comum; "Pool" vira "Group"; os nomes curtos e longos de 2025 num mapa).

### Tuvalu: escopo (aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo)

- `tuv-1` = a 1ª divisão (torneio de liga 1980-1990; A-Division desde 2001, hoje "TNPF League Division A"), jogada em
  Funafuti por clubes que representam as ilhas; uma edição por título da lista da RSSSF (`tablest/tuvaluchamp.html`): 35.
  Fora 1991-1997 (não houve), 1998-2000 e 2024-2025 (campeão desconhecido; a "liga" de 2024 da Wikipédia foi na Nova
  Zelândia). 2017 (Manu Laeva; talvez os Tuvalu Games) e 2018 ("Tuvalu (seleção)"; a Wikipédia dá o Manu Laeva) pela RSSSF.
- Clubes: o da ilha (Nauti = Funafuti, Tofaga = Vaitupu, Lakena United = Nanumea, Tamanuku = Nukufetau, Manu Laeva =
  Nukulaelae, Ha'apai United = Nanumaga, Vaoloa = Nui, Niutao; Amatuku de Funafuti); os segundos times (A2) à parte, o A1
  é o clube; Destroyer (2026) = Niutao; em 2005-2006 a RSSSF usa os nomes dos atóis.
- Fora: divisões B e C, as copas (Independence, NBT, Christmas, Knock-Out), os Tuvalu Games e os torneios na Nova Zelândia.
- Código: tudo em `coleta/tuv-1/importar.py` (leitor comum `rsssf_oce`; "bt"/"lt"/"drw" convertidos antes da leitura; a
  tabela de 2026 à mão, só com o saldo).

### Tuvalu: escopo da copa (aprovado pelo Guilherme em 23/12/2026, depois de pesquisa a fundo)

- `tuv-copa` = a Independence Cup (1º de outubro, em Funafuti, desde 1988), só a Divisão A, pela lista de copas da RSSSF
  (tablest/tuvalucuphist): 28 edições (1988, 1990, 1998-2013, 2015-2024). Os times jogam com o nome da ilha desde 2020, e
  o mapa ilha = clube vale em todos os anos (Funafuti = Nauti, Vaitupu = Tofaga, Nanumea = Lakena United, Nukulaelae =
  Manu Laeva, Nanumaga/Nanumanga = Ha'apai United, Nukufetau = Tamanuku, Nui = Vaoloa; "Manu Leava" = Manu Laeva); a
  contagem de títulos da lista (que separa as ilhas) vai na observação.
- 2015 "Vaitupu" = Tofaga (com dúvida); 2018 só a 1ª rodada do lado "A" de Funafuti; 2023 só os grupos "Taulaga"; "bt"
  sem placar (finais de 2020 e 2023); final de 2022 2-0 ("also reported 1-0"); datas só onde a página dá.
- Fora: B-Teams, Outer Islands, Overall Final, Tutokotasi Cup (Nova Zelândia), o 3º lugar de 2012 e os grupos de 2022
  (sem placar) e o "n/p" de 2021. Código: tudo em `coleta/tuv-copa/importar.py` (leitor comum; páginas da tuv-1 copiadas
  para `data/coleta/tuv-copa/rsssf/`). Fase 4 (parada): NBT Cup, Christmas Cup e Tuvalu Games.

### Tonga: escopo da copa (aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo)

- `tga-copa` = a série da lista de copas da RSSSF (tongacuphist; a "Tonga Cup" da Wikipédia copia): Tonga Chronicle Cup
  (1981-1989; "main (or only) knockout cup for clubs"), Coca-Cola Trophy (1994), Cup 1998 (Veitongo 5-2 Halapili; a
  "Inter-club Knockout Championship" do Lotoha'apai na observação), Cup 1999 (pela página; a lista diz "not known"),
  Knock-Out Competition (2002), TFA Cup (2003; 2009 sem campeão, D-31), Challenge Cup (2011; 2020; 2024/25, a final pela
  federação e pela Sofascore). 1989 pela página (Navutoka; a lista diz "not known"). Só clubes de Tongatapu.
- Fase 4: a Friendly Islands Biscuit Cup (1971-1972). Fora: BP Cup e Independence Trophy (distritos), His Majesty's Trophy
  (colégios), femininos, King's Birthday Trophy (um dia), Patron's Cup e pré-temporadas.
- 2020: a RSSSF tem só a 1ª e a 11ª rodadas dos grupos com placar (as rodadas 2 a 10 só no calendário; as tabelas só com o
  saldo) e o mata-mata. Código: tudo em `coleta/tga-copa/importar.py`.

### Samoa Americana: escopo da copa (aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo)

- `asa-copa` = a FFAS President's Cup ("premier knockout tournament", Wikipédia): 2010 (mata-mata de 15 clubes, completo),
  2012 e 2013 (só a final, RSSSF), 2014 (só a final, pelo site da FFAS, archives-557; sem data: a FFAS diz "sábado, 28/11",
  o sábado foi 29/11). Não houve em 2011 nem depois de 2014. O "Utulei Youth 2-1 Lion Heart" da página de 2014 da RSSSF é
  um "Cup Match" da liga.
- Fora: o "Shield" / "National Cup" (troféu de desafio dentro da liga, já na asa-1), as Samoa Cups de 2002 e 2004 (convites
  das duas Samoas) e a President's Cup feminina. Código: tudo em `coleta/asa-copa/importar.py`.

### Samoa: escopo da copa (aprovado pelo Guilherme em 22/12/2026, depois de pesquisa a fundo)

- Samoa nunca teve copa contínua. `sam-copa` = as copas de clubes em mata-mata da federação, pela lista de copas da RSSSF
  (samoacuphist) e as páginas de temporada: Cup 1997 (final abandonada, taça ao Kiwi), 1998 (só o campeão), 1999; FA Cup
  2002 (só o campeão); National Cup 2005 (sem campeão conhecido, D-31; a final de 24/09 sem resultado); Samoa Cup 2009/10
  (os 12 da liga em dois grupos, semifinais e final; Plate e Bowl fora), 2010/11, 2012/13 (só a final) e 2014 (só o
  campeão).
- Fase 4: o Champ of Champs (2000-2008; grupos e mata-mata, clubes de todos os níveis; a RSSSF o lista como copa de 2000
  a 2003). Fora: as "Samoa Cup" de seleções de zonas (junho de 2011, 2018), as Samoa Cups de 2002 e 2004 (convites com a
  Samoa Americana), os escudos e as fases "Top-8" da liga (2020, 2024).
- Código: tudo em `coleta/sam-copa/importar.py` (as páginas da sam-1 copiadas para `data/coleta/sam-copa/rsssf/`).

### Ilhas Cook: escopo da copa (aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo)

- `cok-copa` = a Cook Islands Cup (o Knock-Out Tournament da CIFA), só com os clubes da 1ª divisão de Rarotonga (as outras
  ilhas têm copas próprias): as 45 edições com campeão conhecido na lista da RSSSF (1950, 1978-1985, 1991-2026); os anos
  só com o campeão entram assim; "bt" como vitória sem placar (`vit_m`/`vit_v`); todo o mata-mata das páginas (de 2010 em diante 5 a 7 jogos); a
  final de 2016 com os dois jogos (o primeiro abandonado pelo mau tempo). Temporada pelo ano da lista ("1998/99" como a
  RSSSF; a de 1999 teve a final em 29/01/2000).
- Fora: Air New Zealand Cup (pré-temporada), Charity Shield (supercopa), copa da 2ª divisão, copas das outras ilhas,
  National Football Championship e Cook Islands Games (seleções de distritos e ilhas).
- Fontes: RSSSF e Wikipédia ("Cook Islands Cup"; "2025 Cook Islands Cup", que diverge da RSSSF na 1ª fase de 2025).
  Código: `ler.py` (TRECHOS) e `importar.py` (clubes pela cok-1; o "Arorangi B" = "Puaikura B").

### Papua-Nova Guiné: sem copa (aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo)

- Não há copa nacional de clubes em mata-mata. A PNGFA Cup (1988-2006) e a Besta Cup (2011-2019; 2016 sem campeão
  conhecido; nada depois de 2019) são entre associações regionais (Lae, Madang, Morobe, PMSA, NCD PSSA...), com
  eliminatórias por região e torneio final em Lae (grupos e mata-mata), como o IDC de Fiji. O National Club Championship
  (desde 1976, com intervalos; 2019, 2024-2026: Pascol 2025, Sobou 2026) é um campeonato de clubes em formato de torneio
  (eliminatórias regionais, grupos, semifinais e final). A FFPNG Champions League Cup (2018) é da federação rebelde.
- Para a fase 4: a Besta Cup / PNGFA Cup (com o IDC de Fiji, torneios entre associações) e o National Club Championship
  (torneio nacional de clubes). Fontes: RSSSF (pngcuphist; png2011, png2012a, png2014-png2019), Wikipédia ("Papua New
  Guinea FA Cup", "Papua New Guinea National Club Championship") e The National (2024-2026).

### Vanuatu: sem copa (aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo)

- Não há copa nacional em mata-mata. A VFF Cup (2005) e a VFF Bred Cup (2006-2010) eram o campeonato nacional antigo
  (eliminatórias regionais e final, para a vaga na OFC; a Wikipédia as trata como antecessoras da liga); a TVL Cup
  nacional só teve 2010 (Vaum United, final em ida e volta) e 2011 (Nalkutan, placar desconhecido); as finais de 2017
  ("VFF TVL Cup"), 2018 e 2019 ("Vanuatu Club Championship") decidiam o título geral entre o campeão nacional e o de Port
  Vila; Independence Cup, Port Vila Shield, Opening Cup, PVFA Cup, President's Cup e Champions Cup são só de Port Vila.
- Para a fase 4: as finais de 2017-2019 (decisão do título geral / supercopa), a TVL Cup de 2010-2011, a Bred Cup de
  2005-2009 (junto com a liga, se for o caso) e as copas de Port Vila (torneios regionais). Fontes: RSSSF (vanuatuchamp,
  vanuatu05, 08, 09, 2011, 2017-2019) e OFC (archives-4367, archives-15125).

### Taiti: escopo da copa (aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo)

- `tah-copa` = a copa da FTF, uma só com vários nomes ("Coupe de Tahiti" nos anos 1960-70, "Coupe de Polynésie",
  "Coupe Tahiti Nui" de 2010 a 2019, "Coupe de Polynésie" desde 2019/20), pela lista principal da RSSSF (tahiticuphist):
  1938-2026, sem 1993; 2020 parou nas quartas (covid): sem campeão, com os jogos (D-31). O campeão vai à Copa da França.
- Anos só com o campeão entram assim; finais "bt" como vitória sem placar (`vit_m`/`vit_v`); todo o mata-mata das páginas de temporada
  (1969/70, 1970, 1999-2026), ida e volta como dois jogos (2005-2011); as copas das ilhas que davam vaga ficam de fora.
- A "Coupe de Tahiti" paralela de 2001 a 2006 (outubro a dezembro) fica para a fase 4. Conflitos: vale a lista da RSSSF
  (a Wikipédia em francês põe em 2004 a final da outra copa e dá outro placar em 2001).
- Temporada cruzada quando a edição cruza o ano (pelas datas); fontes de conferência: Wikipédia (fr, en de 2015/16 a
  2020/21) e o calendário da FTF (tps.ftf.pf, 2016/17 a 2024/25; os autores dos gols da FTF entraram em 25/12/2026, item 54).
- Código: `ler.py` (TRECHOS, TROCA para os erros de digitação, a virada do ano nas datas, o calendário da FTF),
  `clubes_copa.py` e `importar.py`.

### Nova Caledônia: escopo da copa (aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo)

- `ncl-copa` = a Coupe de Calédonie, de 1954 a 2026 (não houve em 1955 nem em 2024, os distúrbios; 2021 parou nas
  quartas pela covid: entra com as oitavas, sem campeão, D-31). O campeão vai à 7ª fase da Copa da França.
- Só a fase nacional (a partir de onde entram os clubes da 1ª divisão: 16-avos ou oitavas): as eliminatórias das
  províncias ficam de fora (poucos anos, incompletas, clubes de vila sem identidade). De 1954 a 1998 só as finais (a
  lista da RSSSF), com as finais repetidas (1961, 1967, 1968, 1976) com os dois jogos; 1964 pela lista, com a versão
  duvidosa (USC Nouméa bt Pôms de Mou) na observação.
- Temporada cruzada de 2003 a 2009 ("2002/03" a "2008/09", como a Wikipédia em inglês e a ncl-1); as datas da fase
  nacional são do ano da final.
- Fontes: RSSSF (newcalcuphist e as páginas de temporada de 1999 a 2026) e Wikipédia (listas de finais em inglês e
  francês; artigos de 2018 e 2019). Tudo bate.
- Fora: o Trophée des Champions (supercopa), a Coupe T.O.M. e as copas de futsal, femininas e de base.
- Código: `ler.py` (TRECHOS: as linhas da fase nacional de cada página), `clubes_copa.py` (a ncl-1 mais os clubes só da
  copa, com as separações) e `importar.py`.

### Fiji: escopo da copa (aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo)

- `fij-copa` = a FACT (Fiji FA Cup Tournament, "FF Cup" na Wikipédia), de 1991 a 2026, sem 2021 (covid): os distritos da
  1ª divisão (os times da fij-1), num torneio de poucos dias numa sede só, com dois grupos (de 5 até 2013 e em 2022; de
  4 nos outros), semifinais e final (3º lugar em 2013, 2014, 2015 e 2019).
- Fora, para a fase 4: o Inter-District Championship (IDC, desde 1938, o mais tradicional), a Battle of the Giants
  (desde 1978), a Champions versus Champions (supercopa) e o National Club Championship (clubes, desde 1986).
- Fontes: RSSSF (seção da FACT nas páginas de temporada fiji91 a fiji2026; lista de finais em fijicuphist) e Wikipédia
  ("Fiji FA Cup Tournament", só para conferir a final). As contagens de títulos da FBC News não batem; não foram usadas.
- 1997: título dividido (0-0 com o Labasa): Ba FC campeão e Labasa co-campeão (coluna `co_campeao`), sem vice; a proposta
  de escopo dizia "sem campeão", mas o plano de coleta manda o título dividido para `co_campeao`.
- Código: `coleta/fij-copa/ler.py` (leitor próprio da seção da FACT; os nomes por `clubes_fij.clube`, carregado com
  importlib) e `importar.py` (correções, sedes, classificação, pacote e relatório).

### Ilhas Salomão: escopo da copa (aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo)

- `sol-copa` = o Knockout Championship, 2011 e 2012: a única copa nacional de clubes (os 8 da S-League; quartas em ida e
  volta, semifinais, 3º lugar e final, no Lawson Tama). Pela RSSSF (solom2011, solom2012); a OFC e a Wikipédia confirmam
  o campeão (Solomon Warriors nos dois).
- Fora: a Solomon Cup (seleções das províncias), a President's Cup (a de campo cancelada em 2022; depois, futsal), os
  playoffs de 2015/16 e 2018 (estão na sol-1) e os torneios só de Honiara ou de Malaita. Clubes com os nomes da sol-1.
- O código é pequeno: tudo em `coleta/sol-copa/importar.py` (sem edicoes/explicacoes à parte).

### Chatham Cup: escopo (aprovado pelo Guilherme em 16/12/2026, depois de pesquisa a fundo)

- `nzl-copa` = a Chatham Cup, de 1923 a 2026, sem 1937 (poucos inscritos), 1941-1944 (guerra) e 2020 (covid); a de 2021
  (final em 06/03/2022) fica como "2021". Todas as fases que as fontes têm, das eliminatórias regionais à final.
- Fontes: Wikipédia em inglês ("<ano> Chatham Cup", jogos em {{football box}}; até 1964 é a fonte principal), Ultimate NZ
  Soccer (todas as fases de 1965 em diante, só times e placar; as finais e as finais das ilhas de todos os anos) e RSSSF
  (`tablesn/nzcuphist.html` e a página da temporada, com a final). Placar diferente: vale o que duas fontes dão; sem
  isso, a RSSSF; quando a RSSSF não tem o jogo, a Wikipédia (cita os jornais).
- 1952 (taça dividida entre North Shore United e Western): sem campeão (D-31). Escanteios e cara ou coroa: empate, com
  quem passou na observação; jogos repetidos e as finais de ida e volta (1986-1988) são jogos separados.
- Clubes: o critério da nzl-1; os que estão na nzl-1 com o nome de lá; o link da Wikipédia não decide (muitas vezes aponta
  para o clube que nasceu de uma fusão anos depois). Homônimos com a cidade ("Tramways (Auckland)").
- Três partes, cada uma com o seu commit: 1923-1964, 1965-1997, 1998-2026.
- De 1965 em diante, o nome que nenhuma regra resolve vira um clube automático (limpo, sem cidade nem região;
  `clubes_copa.AUTO`); "Swifts (Wellington)" da parte 1 virou "Karori Swifts" (o mesmo clube, com o nome do Ultimate NZ
  Soccer).

### Como a NZ foi feita (modelo para as próximas)

| Arquivo (`coleta/nzl-1/`) | O que faz |
|---|---|
| `baixar_rsssf.py`, `baixar_wikipedia.py`, `baixar_ogol.py`, `baixar_soccerassociation.py` | fontes para `data/coleta/nzl-1/<fonte>/` (ogol também em `data/cache/ogol-nzl-1/`; soccerassociation, só 2022-2025, em `data/cache/soccerassociation-nzl-1/`) |
| `edicoes.py` | uma `Edicao` por título; `trechos` = (página, linha inicial, final, fase, grupo) |
| `ler.py` | matriz de resultados (`matrizes`, `casar_matriz`), rodadas (leitor comum), ogol e Wikipédia; `campeoes()` |
| `clubes_nzl.py` | `CLUBES` (nome -> cidade, região) e `REGRAS` (regex, nome, anos); decisões de identidade na docstring |
| `explicacoes.py` | `CONSERTA_TEXTO`, `MATRIZ_NOME`, `CORRIGE`, `WIKI_FORA`, `TABELAS_FORA`, `EXPLICACOES` |
| `conferir.py` | soma dos jogos x tabelas: `python coleta/nzl-1/conferir.py [-v] [temporada]` |
| `autores.py` | separa os autores dos gols (minuto, contagem "Nome 2", og, pen) |
| `wikipedia_nz.py` | "Sports table" e "Sports results" da Wikipédia |
| `importar.py` | pacote e relatório |

## 4. Código comum (`coleta/comum-oceania/`)

Copiado de `coleta/comum-sulamerica/` em 23/11/2026 (não importe código da pasta de outro agente).

| Arquivo | O que faz |
|---|---|
| `rsssf_oce.py` | leitor genérico das páginas da RSSSF (`texto`, `ler`, `linha_tabela`, `_jogo`, `chave`): cópia do `coleta/comum-sulamerica/rsssf_sul.py` (de novo em 26/11, com a data no título da fase e os autores em duas linhas), mais a regra do "Team Wellington"; desde 23/12, os códigos "vit_m"/"vit_v" (`COM_VENCEDOR`, `VITORIA`), o "w/o"/"wbd"/"lbd", a nota aberta em duas linhas (`Jogo.nota_aberta`), `formato_incompleto()` e `classificacao_minima()`. Mudou? Reimporte as competições já feitas e compare os pacotes |
| `baixar.py` | `pegar(url, destino, espera)`: download educado, com cache e 429 |
| `espn.py` | URL do placar diário e `resumir(evento)` |
| `ogol.py`, `wikipedia.py` | calendário do ogol; wikitexto pela API |
| `documentar.py` | gera `documentacao/` (pôr a competição em `LIGAS`, `PAIS` e `PENDENCIAS`) |
| `testar_carga.py` | teste de carga numa cópia do banco: `python coleta/comum-oceania/testar_carga.py <slug> <scratchpad>` (a pasta é o scratchpad, nunca o pacote: a cópia do banco fica nela). Avisa jogo com mandante = visitante e, nas copas, o mata-mata incoerente (`mata_mata()`) |

Para uma competição nova, o modelo mais próximo é `coleta/ven-1/` (fonte fraca, era amadora, tabela cruzada); a lista de
módulos de cada competição está em `coleta/comum-sulamerica/COMECE-AQUI.md`, seção 4.

## 5. Fontes (o que já se sabe)

- **RSSSF**, listas de campeões guardadas em `data/cache/rsssf-oceania/`: `nzchamp`, `nzhist`, `tahitichamp` (desde 1948),
  `newcalchamp` (1933; 1934-49 desconhecidos; tabelas só em alguns anos), `fijichamp` (1977), `pngchamp` (2006),
  `solomchamp`, `vanuatuchamp` (Port Vila desde 1975; nacional desde 2010), `samoachamp` (1979), `tongachamp` (1969/70),
  `amsamoachamp` (1976, muitos anos desconhecidos), `cookchamp`, `tuvaluchamp` (1980), `kirichamp` (torneio de ilhas, 1984).
- **Nova Zelândia na RSSSF:** 1970-1992 tabela + matriz de resultados (sem data nem autor); 1993-1995 ligas regionais +
  fase nacional; 1996-1998 Summer Soccer League com Grand Final; 1999 NISL e SISL + final; 2000-2003 liga + mata-mata
  dos 4 primeiros (rodadas com data e autores dos gols); 2004 sem campeão (só ligas regionais); 2004/05-2020/21
  NZFC/Premiership (fase de liga + mata-mata); 2021 só a "South Central Series"; 2022-2025 ligas regionais + fase nacional
  + final. As páginas trazem também a Chatham Cup (copa): o trecho da liga acaba antes dela.

## 6. Armadilhas

- **Heredoc no Windows** (`python - <<'EOF'`) estraga `\b` e `\1` (viram caracteres de controle): edite com o Edit ou por
  arquivo, e confira com `grep -c $'\x01\|\x08' arquivo.py`.
- **Matriz de resultados da RSSSF** (NZ 1970-1995): nome da linha abreviado ("Well Utd"), casado com a tabela por semelhança;
  diferenças de um gol com a tabela são comuns (a tabela costuma estar certa: confira com a da Wikipédia).
- **Placar "5(2)"** (1996, 1996/97): o do intervalo entre parênteses, autores em duas colunas abaixo (`ler._ht`).
- **Tabela com coluna de bônus** (P W D L F A B Pts): o leitor comum toma o bônus pelos pontos; ver `ler.ler` (nz96/nz97).
- **Nome com número** ("FC Twenty 11"): quebra a linha da tabela; troque na página ("Twenty-11").
- **Wikipédia**: módulo `{{#invoke:sports table|...}}` em minúscula; `[[A|B]]` e `{{nowrap|...}}` dentro dos campos; matrizes
  de resultados às vezes erradas ou incompletas (2023-2025): confira com a tabela da RSSSF antes de usar.
- **ogol**: o calendário de uma edição pode juntar ligas regionais e fase nacional (NZ 2025): separe pelos clubes de cada
  grupo e pela data do primeiro jogo entre regiões.
- **Parecer de 11/12 (RC5-047, RC5-048), vale para todas as ligas:** linha de data com texto dentro do colchete
  (`rsssf_oce._data_com_texto`): "[Jun 8, replay]", "[Feb 15 - postponed from Feb 1]", "[Sep 22? (postponed ...)]" valem
  como data, e o texto vai para a observação do primeiro jogo de baixo; "[Nov 15 or 16]" deixa o jogo sem data, com
  "data: 15 ou 16/11 (RSSSF)"; "[May ?]", "[Oct/Nov ?]", "[date unknown, ...]", "[tba]" e "[postponed from Jun 7]" zeram a
  data em vigor, com "data desconhecida (RSSSF: ...)"; "[Feb 26]          unplayable pitch]" é a data mais o fim da nota do
  jogo de cima (antes o resto ia para os autores). Um "?" aceito pode fazer o jogo de baixo herdar uma data errada: olhe a
  linha seguinte.
- **Samoa Americana (15/12):**
  - data com "?" no título da rodada ("Round 8 [Oct 11?]"): o leitor comum fica com a data e perde o "?"; o `ler` da asa-1
    põe "data aproximada (RSSSF)" nos jogos da rodada (pode acontecer nas outras ligas: não mexi no leitor comum);
  - tabela sem os gols ("Reported Final Table", 2015 e 2017) não é achada pelo leitor comum: `ler._SEM_GOLS` lê;
  - "[Cup Match; X retain Cup]" é o troféu de desafio disputado dentro da liga: a nota sai;
  - "awarded 0-0 loss to both" e "double forfeit" = `derrota_ambos` pelo `CORRIGE`;
  - grupos do título e inferior que somam a fase regular (2019, 2023): `acumula`, conferidos com os jogos das duas fases;
  - no Git Bash, o heredoc come barras invertidas (`\\b` vira o caractere de controle): código com regex só pelo Edit/Write.
- **Tonga (15/12):**
  - as páginas da RSSSF de Tonga ficam em `tablest/` (em `tablesa/` voltam 404);
  - "bt"/"lt" (venceu/perdeu, sem placar) e "drw" não são lidos pelo leitor comum: o jogo some; para pôr o placar de
    outra fonte, troque o texto pelo `CONSERTA_TEXTO` (final de 2022) e explique no `CORRIGE`;
  - "w/o" com espaço no começo da linha (1990) não passa pela troca de `ler.linhas` e vira "awd" sem vencedor: `CORRIGE`
    com `especial: wo_m`;
  - tabela só com o saldo ("+83", "- 3"; 2019): `ler._SALDO`; nome com número ("Sparkles 85", 1985): `ler._SEM_GOLS` com
    o nome guloso;
  - "Results Saturday 17-11-1970" (data do jornal, 1970/71) vira "[Nov 17]" em `ler.linhas`;
  - "~65pen" (minuto aproximado) põe o "~" no nome do autor: `CORRIGE` com `gols_texto`.
- **Chatham Cup (16/12):**
  - a Wikipédia põe a fase às vezes só no "event" do jogo ("North Island Final", "Canterbury Final", "1949 Chatham Cup
    Final") e a seção diz só "Results": `ler.fase` olha o "event" primeiro (o "scorenote" é nota, não fase);
  - "North/South Island Final" = semifinal; "Island semi-final", "Zone finals" = quartas de final;
  - o link do nome do clube na Wikipédia aponta muitas vezes para o clube de uma fusão posterior: não use para a
    identidade; "Huntly" e "Huntly Thistle" são dois clubes (jogam entre si em 1928);
  - no Ultimate NZ Soccer, o nome do finalista é genérico ("Thistle", "Technical"): use a província da coluna ao lado;
  - `clubes_nzl` (nzl-1) carregado pelo caminho do arquivo (`importlib`): pôr `coleta/nzl-1` no `sys.path` faz o
    `import edicoes` pegar o da liga.
- **Chatham Cup, parte 2 (16/12):**
  - Ultimate NZ Soccer: dois jogos por linha da tabela; a nota vem grudada no nome ("won 2-1 on corners", "3-1 on pens",
    "replay following 3-3 draw": o empate não tem linha própria e entra como jogo a mais); as finais de 1986-1988 vêm com o
    agregado ("4-2@"): a linha sai (`CORRIGE` None) e entram os dois jogos da RSSSF e da Wikipédia;
  - RSSSF: a seção da copa acaba no título da próxima competição ("Air New Zealand Tournament", "Challenge Trophy 1987",
    "1991 Winfield Provincial Championship"); a RSSSF soma os pênaltis ao placar às vezes ("7-6" = 2-2 e 5-4) e erra nomes
    ("Takapuna" por Tauranga City, "Manurewa" por Manawatu United): correções em `CORRIGE`, antes de casar;
  - o mesmo nome é clube diferente conforme a região ("Central" da RSSSF na região Central é o Central City; "Technical OB"
    em Otago é o Dunedin Technical): por isso o casamento é pelo jogo (`ler_moderno._compat`), não pelo nome sozinho;
  - desclassificações (1979, 1984, 1985) e resultado invertido (1982): só a RSSSF tem o jogo; entram como W.O. com o
    placar de campo na observação e a fase pelo Ultimate NZ Soccer (`fase_certa`);
  - placar que troca o vencedor do Ultimate NZ Soccer: se só o vencedor dele joga a fase seguinte, fica o dele.
- **Chatham Cup, parte 3 (16/12):**
  - Ultimate NZ Soccer 2014: tabela de 7 colunas (sem a coluna vazia entre os dois jogos): `unzs.ano` acha a coluna;
  - RSSSF: "New Zealand Chatham Cup 2000" (2000, 2004) no título; a seção acaba também em "Division Two", "Final Tables:"
    e "New Zealand Second Level"; 2021 = `nz2021a.html`; a RSSSF às vezes perde o número do nome ("FC Twenty 11" vira
    "FC Twenty") e repete a mesma linha (2001);
  - Wikipédia: 2015 em {{OneLegResult}} (só times e placar); de 2024 em diante a final num artigo próprio
    ("{{:2026 Chatham Cup final}}", baixado como `<ano>-final.wiki`); muitos erros de digitação nos nomes recentes: o
    casamento aceita nomes quase iguais (`difflib`, 0,88);
  - notas do Ultimate NZ Soccer: "won 4-0 but fielded an ineligible player" = o placar da página é o oficial e o
    vencedor em campo foi desclassificado; "* won by default" e "withdrew" = W.O.;
  - University-Mount Wellington = Mount Wellington até 2015; o "Uni-Mt Wellington" da Wikipédia de 2016 em diante é o
    Uni-Mount Bohemian (o Bohemian Celtic segue à parte).
- **FACT, copa de Fiji (16/12):**
  - a seção da FACT fica no meio da página de temporada, com o índice do topo repetindo o título: `ler.secao` junta os
    trechos que começam num título da FACT e acabam no título da competição seguinte (inclusive "Senior Division", 2020);
  - de 2022 em diante a tabela dos grupos sai duas vezes (antes e depois dos jogos): fica uma; 2003 chama os dois grupos de
    "Pool A" (o segundo vira B); o grupo de cada jogo vem da tabela que tem os dois times;
  - "bt"/"lt" = só o vencedor (vitória sem placar (`vit_m`/`vit_v`)); "drw" = empate sem placar ("emp"); "-" e "unk" = sem resultado (sai);
    "bye" = folga; nota que continua na linha do jogo de baixo (2005, "after brawl ...]") volta para o de cima;
  - a página de 1993 dá como final da FACT "Ba 1-0 Labasa", que não é (a lista e a Wikipédia dão Nadroga 2-0 Tavua);
    2007: semifinais e final com data "Apr 6" (era 6 de maio); 2020: semifinal interrompida e terminada uma semana depois
    (duas linhas, um jogo só);
  - a Wikipédia soma os pênaltis ao placar em algumas finais (2001 "7 - 6", 2025 "4 - 2"): só serve para o campeão.
- **Coupe de Calédonie (16/12):**
  - a seção da copa muda de lugar e de forma a cada ano (eliminatórias por província, "territorial phase", "National
    Stage"): o trecho da fase nacional de cada página está fixo em `ler.TRECHOS` (linhas do `ler.texto`);
  - nomes com o nível ("(DH)", "(PH)", "(D1)") e a ilha ("[Lifou]") dentro da linha: saem antes de ler o jogo; datas com
    dois dias ("[May 3,4]", "[Sep 4,5]") ficam sem data; colchete com estádio, cidade e público ("[May 5, stade Numa-Daly,
    Nouméa; att: 6,000]") vira as colunas;
  - a regra da ncl-1 tira o prefixo do nome e juntaria clubes diferentes (AC Thio e Thio Sport; CS Traput e JS Traput;
    AS Wet e AS Wetr): `clubes_copa.ANTES` separa antes;
  - "[aet, Lössi on pen]" = venceu nos pênaltis sem o placar; "w/o" = vitória do da esquerda; "awarded 3-0, X forfeited"
    = W.O. com placar dado; as listas da Wikipédia escrevem os nomes por extenso ("Olympique de Nouméa", "ASLN Nouméa"):
    `importar.WIKI_NOMES` só para conferir.
- **Copa do Taiti (16/12):**
  - de 2001 a 2006 a página do ano traz duas copas (a de outubro a dezembro e a de fevereiro a maio): a lista de campeões
    da RSSSF diz qual é a principal, e a página de 2000/01 troca os nomes das duas;
  - erros de digitação nos placares ("AS Tac 40 AS Papara" = 4-0), nos nomes ("Pirea", "Ronoi", "Manu-Aru") e nas datas
    ("[Feb 120", oitavas de 2009/10 em outubro): `ler.TROCA`;
  - datas sem ano: a virada é o mês que volta pelo menos 3 para trás na ordem da página;
  - o calendário da FTF deixa a célula do placar sem fechar e escreve os nomes abreviados ("AS T.HINANO", "AS O.M",
    "AS TFC" = Taiarapu): `ler.ftf` lê por padrão e `clubes_copa.REGRAS` resolve as abreviações;
  - empates seguidos do mesmo confronto na mesma fase (anos 1960-70) são jogos repetidos; de 2005 em diante é ida e volta.
- **Revisão de 03/12 (09/12), vale para todas as ligas:**
  - data com "?" ("[May 18?]") era descartada e o jogo de baixo herdava a data do anterior (o "?" ia até para os autores):
    o leitor comum aceita e põe "data aproximada (RSSSF)" na observação; o ano da data não passa de `ano_fim`;
  - "ida e volta numa linha" desdobrada em `ler.linhas` (ncl-1, sam-1) empurra as linhas de baixo: os trechos de
    `edicoes.py` e as chaves de `CONSERTA_TEXTO`/`CORRIGE` usam a numeração já desdobrada (Nova Caledônia 1998 perdia a final);
  - clube excluído no fim da tabela com "-." (Samoa): `ler.linhas` numera e marca "[excluído]", o importador põe a nota;
  - jogo que a página não tem (replay de PNG 2014): `explicacoes.JOGOS_FORA_DA_PAGINA`, com fonte e motivo; a tabela da
    página corrigida pelo `CONSERTA_TEXTO`;
  - antes de comparar, confira se o pacote publicado foi gerado pelo código atual (reimporte com o código do commit).
- **Fiji (24/11):**
  - os times da liga são as associações dos distritos ("Ba", "Nadi"...); a página traz junto copas, campeonato de clubes e
    ligas locais: `edicoes._trecho` acha o começo (o 1º título seguido de tabela ou rodada; o índice do topo repete os
    títulos) e o fim (próxima competição);
  - linha de tabela com erro de digitação (V+E+D diferente de J) é descartada pelo leitor comum e corta a tabela:
    `ler._tabelas_inteiras` relê a tabela inteira;
  - duas tabelas da mesma fase (2002: a montada com os resultados conhecidos e a final divulgada): vale a última;
  - "Tavua/Lautoka" = adversário incerto (o jogo sai); "possibly awarded" e "awarded... revogado": vale o placar de campo;
  - o ogol tem a liga completa de 2011 (fecha com a tabela) e a de 2012 (não fecha: fica de fora).
- **Papua-Nova Guiné (24/11):**
  - uma página da RSSSF por temporada (a lista de campeões não liga quase nenhuma): `baixar_rsssf.py` baixa pela lista fixa;
  - datas com estádio e cidade ("[May 6, Laiwaden Oval, Madang]") e cabeçalhos do mata-mata com data ("Semifinals [Mar 14]")
    não eram reconhecidos (a linha virava "autores" do jogo de cima): `ler.linhas` deixa só a data;
  - nota que continua na linha de baixo, ao lado da data ("[Nov 23]      to fading light]"), escondia a data do jogo seguinte:
    `ler.linhas` devolve o pedaço para a linha de cima;
  - autores com placar corrido ("Jacob Max 2-1, 3-2", "Jonathan Allen (0-1)"), contagem entre parênteses ("Kema Jack (2)",
    "(2, 1 pen)") e lados separados por ";": `autores._png`;
  - jogo abandonado sem placar na coluna ("abd") e "awarded 0-3 against both clubs" entram por `explicacoes.CORRIGE` (o
    leitor deixa passar o que está lá); "drw", "lt" e "bt" (sem placar) ficam de fora; 3º lugar sem placar: `TERCEIROS`;
  - 2019/20 vai de dezembro de 2019 a outubro de 2020: `ler.CORTE` (mês a partir do qual a data é do 1º ano);
  - no ogol o rótulo da edição às vezes é o ano vizinho (mapa conferido em `baixar_ogol.py`); em 2015/16 o ogol chama o PS
    Huawei de "Huawey Eastern Stars" e o Gigira Laitepo United de "Gigira Laitepo Morobe" (ficam sem clube, de propósito).
- **Ilhas Salomão (25/11):**
  - as páginas da RSSSF ficam em `tabless/` (não `tablesp/`) e têm o nome do ano em que a temporada termina (`solom2016` =
    2015/16, `solom2017` = 2016; não existe `solom2014`); `solom06` traz o campeonato de fev/2006, que a lista chama de 2005/06;
  - "Pool A"/"Pool B" viram "Group A" em `ler.linhas` (o leitor comum só reconhece "Group"); sem isso os jogos ficam sem grupo;
  - "awarded 0-3; originally 2-1": `ler.ler` põe o placar de campo da nota (o oficial fica em `gm_of`);
  - desclassificado na tabela com "-." no lugar da posição e uma linha solta de "playing record" embaixo (2013/14):
    `CONSERTA_TEXTO` numera e transforma a linha solta em nota;
  - notas que continuam ao lado de outros jogos (2009/10, 2010/11, 2025) e escondem data ou "Round N": `CONSERTA_TEXTO`;
  - nada de ogol para 2016, 2018 e 2020/21; os rótulos das edições do ogol estão trocados (mapa em `baixar_ogol.py`).
- **Vanuatu (02/12):**
  - cada página da RSSSF traz a liga de Port Vila da temporada e o nacional do ano em que ela termina (o nacional de 2016 está
    na `vanuatu2017`, o de 2010 na `vanuatu09`); duas edições em 2023 ("2022/23" e "2023/24");
  - títulos de grupo com colchete ou parêntese depois ("Group A [Oct 15-22, ...]", "Pool A [at ...]", "Group A (Northern
    Group; ...)") não eram reconhecidos: `ler.linhas` deixa só "Group A"; os grupos "Northern"/"Southern" de 2013 vão pelo
    trecho em `edicoes.py`;
  - "Final Table (Jul 18):" (data ao lado) era tomada por tabela do meio da fase: `CONSERTA_TEXTO`;
  - decisão jogada no ano seguinte ao da edição: data pela `CORRIGE` (o leitor não troca o ano de uma data corrigida).
- **Ilhas Cook (02/12):**
  - a página de 2009 é `cook09.html` (não `cook2009`); de 1999 a 2006 o nome do arquivo é o do ano seguinte;
  - o trecho de 2009 em diante vai de "Round Cup AAAA" (2015: com o patrocínio no meio) até "Knock-Out Tournament";
  - "[3-0 awarded]" (placar antes da palavra) não era lido como vitória dada: `ler.ler` pega;
  - coluna `oficial` = "não" em `edicoes.csv` para 1950-1991 (o carregador lê pelo nome);
  - tabelas do meio da temporada nas edições antigas (2002, 2006, 2008) ficam fora (`TABELAS_FORA`) para não darem vice;
  - o ogol às vezes devolve outra página (limite de ritmo): rode `baixar_ogol.py <temporada>` de novo.
- **Samoa (02/12):**
  - apóstrofo no meio do nome do mandante ("Moata'a", "Fa'atoia") era lido como minuto e o jogo sumia: `ler.linhas` tira o
    apóstrofo entre letras (o nome de exibição continua com ele);
  - W.O. escrito "A w/o B" (vitória do primeiro) e "A o/w B" (do segundo): `ler.linhas` troca por "wp-lp"/"lp-wp";
  - título dividido (1981): coluna `co_campeao` em `edicoes.csv` (logo depois de `vice`), `ler.CO_CAMPEOES`;
  - temporadas com parte dos jogos levam "parte dos jogos" no `incompleta` (a conferência pula a tabela).
- `_junta` (importadores do Taiti, da Nova Caledônia e de Fiji) agora copia a tabela antes de juntar os pedaços (antes
  alterava a original).
- **Nova Caledônia (24/11):**
  - a lista de campeões da RSSSF muda de colunas no meio (final "X 2-1 Y" até 2005; "Champions / Runners-Up / Third" depois):
    `ler.campeoes()` lê os dois;
  - "2002" e "2002/03" são duas edições diferentes; o calendário volta ao ano civil em 2009;
  - páginas antigas põem a ida e a volta na mesma linha ("AS Poum  0-1 3-1  Wé-Luecilla"); "Groupe A" (francês); "[Lifou]" no
    meio da linha da tabela: `ler.linhas` acerta os três;
  - em 2025 as rodadas misturam os dois grupos: o grupo sai da tabela de cada clube;
  - vitória dada no tribunal em que a tabela conta os gols de campo (2007/08): `gols_contam` em `conferir.soma`.
- **Taiti (24/11):**
  - a RSSSF dá o ano em que a temporada termina ("1999" = 1998/99); as páginas de 2010 em diante têm um índice no topo
    com os mesmos títulos das seções (o trecho começa no segundo "Division 1");
  - "Faa'a" (apóstrofo no fim do nome do mandante) é lido como minuto: `ler.linhas` troca por "Faaa";
  - jogo anulado e jogado de novo aparece duas vezes ("annulled", "replay"): o anulado não conta (`n/p` no pacote);
  - "awarded 0-0 loss to both" = derrota para os dois (`derrota_ambos` em `conferir.soma`);
  - tabelas do playoff que somam a fase regular (2001/02, 2002/03: `acumula`); tabela só com pontos (2004/05: `importar.MANUAL`);
  - pontuação muda de ano para ano (4-2-1, 3-2-1, 3-1-0): confira pela conta da tabela; bônus e punições vão no ajuste;
  - seleções de base do Taiti jogaram a liga (U-17, U-19, U-20).
- Homônimos já no banco: "Central" (BRA), "Miramar" (URU), "Rangers" (SCO), "Hamilton Academical" (SCO): os da NZ levam
  o nome completo ou a cidade ("Central United", "Miramar Rangers"); "Oro" (MEX): o de PNG é "Oro FC"; "Central United"
  (NZL): o de PNG é "Central United Port Moresby"; "Southern United" (NZL), "Northern United" (GHA) e "Kula" (PNG): os das
  Ilhas Salomão são "Southern United Honiara", "Northern United Malaita" e "Kula FC (Ilhas Salomão)".
- **Ligas regionais da NZ, Ultimate NZ Soccer (`nzl-2`, 22/12):**
  - a matriz de resultados quase sempre tem as colunas na ordem das linhas, mas às vezes ao contrário (Northern 1983, turno
    único em triângulo) e às vezes com uma coluna vazia antes das siglas (Central 1970): `unzs.Bloco.colunas` liga cada
    coluna ao time pela inicial da sigla e lê a célula na posição da sigla no cabeçalho;
  - matriz em triângulo = turno único sem mando: o 1º time é o da linha, com a nota na observação; na Northern 1983 a
    matriz do grupo B repete o jogo da classificatória, e é dela que sai o mando desses jogos;
  - letra minúscula grudada no placar ("0-2c") = nota de rodapé (jogador irregular: o placar fica, os pontos vão para o
    adversário; a tabela publicada tem os pontos da decisão); letra maiúscula sozinha ("A") = W.O. sem placar; "DNP" = não
    jogado; "*" = nota solta no texto da página;
  - o Ultimate NZ Soccer escreve só o nome do clube para o time reserva: se o clube está na NSL no mesmo ano, é o time B (a
    RSSSF escreve o "B"); a tabela pode trocar nomes (Central 1989: Wellington Olympic x Wellington United B), confira na
    RSSSF quando a tabela não fecha com os jogos de dois times ao mesmo tempo;
  - o quadro de honra tem mais de uma tabela na página: vale a 1ª;
  - o "Courier Rangers" (Auckland) e o Christchurch Rangers são dois clubes (corrigido na nzl-1 e na nzl-copa em 22/12).
  - FC Nelson (fusão de 2011) e Nelson Suburbs jogam entre si; "Woolston Working Mens Club" (nome do Ultimate NZ Soccer)
    = Woolston; uma regra de clube com fim de ano errado faz o nome cair em clube automático: confira os clubes
    automáticos novos depois de cada importação.
- **Fiji, 2ª divisão (`fij-2`, 23/12):**
  - **"Forfeit" na plataforma:** o placar mostrado é o de campo, e a tabela da própria plataforma (copiada pela RSSSF) conta o placar dado. Há placares dados também sem nota nenhuma (2025, Seaqaqa 1-1 Taveuni). Confira sempre a tabela da plataforma.
  - **Pênaltis somados:** a plataforma soma os pênaltis ao placar das finais (2026: "8:9" = 2-2 e 6-7). As finais vêm da RSSSF.
  - **Matriz da Wikipédia de 2019:** também mostra o placar de campo; a tabela da própria página conta outro (Tailevu Naitasiri x Tailevu North).
  - **Título de jogo com 70 caracteres ou mais:** o leitor comum não pega a data ("First Leg [Jul 12, Fiji Football Association Academy ground, ...]"). A data com lugar ("[Sep 2, Ra]") vira autores do jogo de cima. `importar._trecho` deixa só a data e guarda estádio, cidade e público.
  - **"Ovalau" no nome do lugar:** casava com "oval" no padrão de estádio. Use `\boval\b`.
  - **Jogos sem placar ("A  -  B"):** o leitor comum não os devolve; `ler_rsssf` os acha e lista (ou põe como n/p).
  - **2010, Vanua Levu:** os jogos dos dois grupos vêm antes dos títulos "Pool 1/Pool 2". O grupo sai da tabela de cada clube (grupo "*Vanua Levu" no trecho).
  - **"drw [4-2 pen]":** convertido antes de ler, vira "emp" com os pênaltis.
- **Nova Caledônia, 2ª divisão (`ncl-2`, 23/12):**
  - Uma linha só com "[played later]", "[later]", "[ppd]", "[date?]" ou "[Mar]" vira "autores" do jogo de cima, e o jogo de baixo herda a data. O `prep` troca essas linhas por "[date unknown, ...]".
  - Uma linha de tabela com erro de digitação (V+E+D diferente de J) some sem aviso, e a conta dos jogos esperados encolhe. Confira o número de linhas da tabela.
  - Nas temporadas que cruzam o ano, com rodadas fora de ordem (abril e depois novembro), o leitor comum erra o ano. Vale a regra de julho a dezembro no 1º ano.
  - "Horizon Patho 2" (nome com número) quebra a linha da tabela. Troquei por "II" no `CONSERTA`.
  - Uma nota que continua ao lado do jogo de baixo ("later annulled]", 2005/06) vai parar no jogo errado.
  - O "OC Hmeleck" de Lifou e o de Nouméa jogam PH diferentes no mesmo ano.
  - "Central Sport" é homônimo do clube do Taiti no banco.
- **Taiti, 2ª divisão (`tah-2`, 23/12):**
  - **"Hitia'a":** o apóstrofo no fim do nome do mandante é lido como minuto, como já acontecia com "Faa'a"; troco por "Hitiaa".
  - **Time "2" na tabela da RSSSF** ("Tam. Punaruu 2 22 ..."): o 2 vira a coluna de jogos e a tabela é cortada. Troco por "_2" antes de ler a linha.
  - **"[date?]" e "[dates?]":** viravam autores do jogo de cima. Troco por "[date unknown]".
  - **"Round 14 [Feb 15-17]":** o leitor comum dava o 1º dia a todos os jogos da rodada.
  - **"Table at start"** (o grupo do rebaixamento de 2008/09 parte da fase regular) não é tabela final.
  - **Calendário da FTF:**
    - jogo remarcado aparece duas vezes na mesma rodada, uma delas sem placar;
    - jogo repetido aparece duas vezes, com placares diferentes;
    - "(FORF)" marca W.O. com 3-0;
    - os clubes que desistiram têm placar no calendário, mas não entram no classement;
    - o classement de 2021/22 conta o W.O. sem os gols, e o do play-down de 2020/21 parou na 4ª rodada.
  - **Heredoc no Git Bash:** comeu `\1` duas vezes neste trabalho. Código com regex só pelo Edit ou Write.
- **Vanuatu, 2ª divisão (`van-2`, 23/12):**
  - **Temporadas de mais de 12 meses** (2019/20, 2021/22, 2022/23): a regra "julho a dezembro no 1º ano" erra o ano. `edicoes.LINHA_ANO_FIM` diz a linha da página a partir da qual tudo é do ano final.
  - **Nota que continua à direita do jogo de baixo** ("[awarded 0-3; originally 0-1, Ifira" e, na linha seguinte, "Erakor ... 1-1 Shepherds United      fielded ineligible players]"): o pedaço da direita sobe para o jogo de cima (`ler.linhas`).
  - **"[date?]" logo abaixo dos autores** vira autor do jogo de cima, e o jogo de baixo herda a data anterior. A troca por "[date unknown]" resolve.
  - **Linhas de "rodada desconhecida"** ("[Sep-Nov]", "Moved Match"): o leitor punha os jogos na rodada anterior, com a data dela. A troca por "Round 99" resolve, e a rodada fica vazia.
  - **Os trocas de texto (`CONSERTA_TEXTO`) têm de ser aplicadas antes de limpar as datas.** A limpeza transforma "[Mar 2,3?]" em "[Mar 2]".
  - **O cabeçalho "Semifinal [Jul 1]" não pode virar só a data** (a regra da `van-1` faz isso): o nome da etapa do Top-4 sai do título da seção.
  - **2024/25: a página chama de "Premia Divisen 2024/25" a Premier League**, que é o 2º nível. A Super League é a seção de cima.
- **Samoa, 2ª divisão (`sam-2`, 23/12):**
  - **A virada de ano do leitor comum erra em 2010/11.** As rodadas não estão em ordem de data (Jan 12 na rodada 3, Oct 12 na rodada 4), então o `rsssf_oce.ler` vira o ano e não volta. O `importar.py` refaz o ano pelo mês: julho a dezembro no 1º ano. Não mexi no leitor comum.
  - **Nota de jogo abandonado espalhada (samoa04, linhas 556-558).** A nota continua à direita dos dois jogos de baixo e sujava as notas deles. Corrigi pelo `TROCA`.
  - **"n/p [neither showed]" é derrota para os dois.** A tabela de 2004 conta o jogo para os dois clubes.
  - **Linhas "-." não são lidas por `linha_tabela`.** Valem para os excluídos de 2018 e os anulados de 2021 ("[record annulled]"); leio com o regex `_EXCLUIDO`.
  - **O sufixo de time B vem antes ou depois do SC/FC.** Aparece como "Moataa B SC", "Vailima Kiwi FC B" e "BSL Vaitele Uta SC B": tiro SC/FC dos dois lados antes de separar o B.
  - **Marcas da RSSSF de 2021 em diante.** "[P]" = recém-promovido, "[R]" = rebaixado da Premier, "[N]" = clube novo.
  - **Time B ou principal: confira antes.** Veja se o clube está na sam-1 da mesma temporada; o "Lupe o le Soaga" de 2010/11 é o principal.
  - **Copiar só as páginas usadas na leitura deixava as de "só o campeão" para trás.** O importador agora copia também essas e confere se a linha do campeão ainda diz o mesmo.
- **Samoa Americana, 2ª divisão (`asa-2`, 23/12):**
  - "Rounds 5 [Sep 15]" (2012, com "s") não é reconhecido como rodada: troque por "Round 5" antes de ler.
  - "Rounds 7-9 not available" (2014) é lido como jogo ("Rounds" 7-9 "not available"): vira nota antes da leitura.
  - As tabelas finais sem os gols, com só parte dos clubes ("Final Table" de 2014, "Final Ranking" de 2015), não são lidas pelo leitor comum. Elas entram à mão (`FINAL_MANUAL`).
  - Clube excluído com os jogos anulados (Tafuna Jets em 2015): a página traz os placares, mas a tabela não os conta. Confira pela tabela antes de dar o placar como válido.
- **Tonga, 2ª divisão (`tga-2`, 23/12):**
  - O leitor comum descarta o jogo quando o nome do mandante tem apóstrofo nos 4 últimos caracteres ("Ahau'", "Ngele'ia"). Na tga-2, os apóstrofos viram U+02BC durante a leitura e voltam depois, para manter a grafia original nos `nomes_fonte`.
  - "Round 5 [Oct 26/27]" não é data única: o jogo fica sem data, com a observação.
  - "Other known result" herda a rodada de cima: zerada pelo `CORRIGE`.
  - A tabela só com saldo ("+83", "-111") não é achada pelo leitor comum: lida pelo `_SALDO`.
  - Em 2010/11 a RSSSF não marca os segundos times da First Division: um clube que também está na tga-1 na mesma temporada vira "B".
  - O texto da federação traz "21<sup>st</sup>&nbsp;October" e aspas "‘": normalizar espaços e aspas antes de buscar.
  - A disputa do 3º lugar de 2021 está escrita "Marist - Marist" na RSSSF: fica fora.
- **Tuvalu, copa (`tuv-copa`, 23/12):**
  - "Final Table:" casa com um padrão de fase `^Final\b` e vira fase Final: use `^Final\s*(\[|$)`;
  - o leitor comum leva a rodada ("Round 3") dos grupos para o mata-mata: zere a rodada fora da fase de grupos;
  - "Pool A" e "Taulaga Pool A" não são grupo para o leitor: troque por "Group A" antes; "Pool A?" (2018) vai à mão;
  - W.O. em 2012 é "[awarded 3-0, Nui defaulted]", não "forfeited";
  - jogos "A  -  B" e "n/p" somem do leitor sem aviso: varra o trecho à parte para listá-los no relatório;
  - na lista de copas da RSSSF o vencedor vem à esquerda, não o mandante (em 2021 a lista e a página escrevem a final ao
    contrário, com os pênaltis invertidos); a final de 2023 foi em 30/09: não supor o 1º de outubro.
- **Plataforma Comet (asa-1 2025, tga-1 2023; revisão de 23/12):**
  - a página repete os jogos em mais de uma aba: o número no fim do link do jogo é o identificador (o "Match N" às vezes vem
    sem o número);
  - a célula do placar traz o intervalo e um texto ("4 : 2 (3:1)Score", "0 : 0 (0:0)WBD GAME"): "WBD" é vitória por W.O.;
  - no Git Bash, o heredoc troca o "" de uma regex por um caractere de controle (backspace): escreva o código com Write.

