# Plano de correção — banco e painel (agente 1)

> **Reconferência de 11/12/2026:** este plano foi reconferido no banco e no site. O que falta, em ordem (o que está no ar
> primeiro), está em `docs/revisao/recado-rc5-2026-12-10.md`, seção "Agente 1 (banco e painel, 11/12)". Achados novos:
> RC5-088 a RC5-106. A nota de cada id está no fim de `o_que_a_fonte_diz` do `achados.csv` ("RECONF 11/12: ...").

Para: agente 1 (banco, painel, escudos, Séries A e B). Revisão de 03/12/2026 (4ª rodada: reconferência RC4, clubes
CL4, painel PN4 e os grupos das ligas). Substitui o plano de 22/11.


## Numeração das decisões

Este plano cita as decisões pelo id provisório do revisor. A numeração final (respostas do Guilherme) está em
`docs/revisao/decisoes-guilherme.md`:

| Id do revisor | Decisão |
|---|---|
| D-CL4-01 | D-64 |
| D-CL4-02 | D-34 |
| D-EUC-05 | D-31 |
| PN4-D1 | D-36 |
| PN4-D2 | D-37 |
| PN4-D3 | D-38 |
| PN4-D4 | D-39 |
| PN4-D5 | D-34 |

## Como usar

1. Só comece quando o Guilherme mandar corrigir. Os itens de "URGENTE" estão no ar e são do painel: dá para fazer sem
   esperar as coletas.
2. Corrija na ordem: "URGENTE", "Decisões já tomadas que faltam aplicar", depois os blocos de cima para baixo.
3. Cada linha é um resumo. A correção completa de cada id está no `docs/revisao/achados.csv`, coluna
   `o_que_a_fonte_diz`, depois de "SUGESTÃO:". Nos ids antigos (QA, SA, SB, TL, RC, RV, CL, ES, EN, IT, UY, AR, PY, CO,
   EC, PE, CH, SP, A2), a nota da reconferência de 03/12 diz o que falta (`revisao/rodada4/reconferencia_RC4.csv` e
   `docs/revisao/reconferencia-2026-12-03.md`). Dos 66 ids de 22/11, só 6 foram corrigidos.
4. "espera decisão ...": o Guilherme ainda não respondeu. As decisões novas (D-26 em diante) estão sendo montadas em
   `docs/revisao/decisoes-guilherme.md`; o texto de cada uma está em `revisao/rodada4/decisoes_PN4.md` (PN4-D1 a D5),
   `_CL4.md` (D-CL4-01 a 04) e `_EUC.md` (D-EUC-05). "pela D-xx" (D-01 a D-25): já respondidas em 22/11.
5. Identifique jogos por competição + data + clubes, nunca pelo `partida_id`.
6. Depois de mexer: refazer o banco (`python futebol/migrar_brasileirao.py` e `futebol/carregar_pacotes.py`), gerar o
   painel (`python gerar_dashboard_v2.py`), escrever os ids corrigidos em `docs/revisao/pedidos-painel.md` e rodar as
   varreduras `python -I revisao/tela/varredura.py` e `python -I revisao/tela/datas_repetidas.py`. Para as telas:
   `revisao/PN4/varrer_telas.py` (100 competições).
7. Os planos das coletas (`plano-coleta-<região>.md`) mudam pacotes. Depois de cada um, recarregue a competição e publique
   uma vez só.

## URGENTE (no ar, do painel)

1. **PN4-001 (alta)** — `gerar_dashboard_v2.py`, `campeoes()`: uma linha de ED por edição de `dim_edicao_nacional`
   (mesma ordem), mesmo sem classificação; no fim, parar o gerador quando `len(ED) != len(EDP)`. Hoje as medalhas do
   `sur-1` estão deslocadas uma edição desde 1930/31. Fecha junto (edição sem classificação que some): JAM1-010,
   EGY1-006, MLI1-001, BRASC1-008.
2. **PN4-002 (alta)** — `painel/index.html`, `mostrar()`: quando `e.of` existe e o campeão não está na tabela, pódio só
   com o campeão oficial (e o vice, campo `ofv`), sem medalhas na tabela, com nota. Casos: `uae-1` 1982/83, 1985/86,
   1989/90; `ecu-2` 1988. O formato espera decisão PN4-D2; na `uae-1` some quando a coleta Ásia corrigir UAE1-001 a 003.
3. **PN4-003 (média)** — `painel/index.html`, `cabecalho()`: `VITc[c] || [c,0,0,0,0,0,0]`; proteger `resumo()`. O
   Por clube quebra em 803 clubes sem jogo (teste: `usa-1` Fall River Marksmen, `uru-1` Independencia).
4. **Vice em edição sem campeão** — `gerar_dashboard_v2.py`, montagem de ED (~l. 892): vice = `edicao.vice_id` quando
   existe; sem `campeao_id` e sem `vice_id`, sem vice e sem 3º; com `co_campeao`, vice vazio; e `painel/index.html` sem
   degraus no pódio. Principal: RC4-018. Fecham juntos: RC4-019, RC4-025, BRMT1-004 (alta), BRMT1-005, NED1-002,
   ARGCOPA-002, EGY1-004, GHA1-002, COD1-006, SCO1-006. Também tira o vice no ar do MEX1-001 e do CUW1-002 (coleta
   CONCACAF) e completa UY-003, UY-008 e CO-001 (coleta América do Sul).
5. **Chave do escudo (CL4-001, média)** — `baixar_escudos.py`, `arquivo()`, e `gerar_dashboard_v2.py` (`escudos()`,
   `cores_auto()`): nome de arquivo único por clube (nome + país fora do Brasil) e um teste que pare quando dois clubes
   derem o mesmo arquivo. Fecham juntos: PN4-007, CL4-002 (Olimpia com o escudo do Olímpia-SP, no ar), CL4-003, CL4-004,
   CL4-005. Junto, pela D-25 e: PY-017 ("Olímpia-SP").
6. **Jogos sem placar (PN4-014, média)** — `gerar_dashboard_v2.py`, `edicoes_detalhe()`: levar à aba Jogos os W.O. e
   decididos fora de campo (`wo`, `awd`, `wo_m`, `wo_v`) com "W.O." e o vencedor; as contas continuam pulando placar
   nulo. "n/p" e "abd" esperam decisão PN4-D1. Fecham juntos: BRC-001, QA-011 (os 2 awd de 1982) e a parte de tela do
   QA-007.
7. **Acessos falsos da A2 (A2-009 e RC4-014)** — o pacote da A2 já está certo; o site mostra os quatro subindo porque o
   `bra-sp-1` os põe na classificação. Quando a coleta Brasil corrigir o RC4-014, recarregar `bra-sp-1` e `bra-sp-2` e
   conferir. Junto: PN4-004 (abaixo).

## Decisões já tomadas que faltam aplicar

- D-12 (Série A 1986, grupos E a H): SA-016.
- D-15 (gols de W.O. fora dos totais): RC-005 (Série D 2014 com 515 gols; certo 506).
- D-21 (Itália 1945/46): IT-011 (Ancona, Pescara, Salernitana e Siena não contam participação).
- D-03 (nome da época nas telas): ES-013 (Atlético Aviación), SP-028 (Red Bull Brasil), AUT1-008 (Nicholson Viena).
- D-10 (edições não oficiais da Série B): SB-026 (1979, 1986, 2000).
- D-08 / SA-031: Série A 1987 com o Módulo Amarelo.
- D-13 (aviso na Série B 1971, Grupo A): QA-005; placares mantidos: QA-008.
- D-25 e ("Olímpia-SP"): PY-017 (vai com o CL4-001).
- D-09 e D-22 (sem vice no Uruguai 1923, 1924, 1926, 1947, 1948): RC4-019 (vai com o item 4 de "URGENTE").

## ERRADO NO AR

- PN4-001 (alta): medalhas do `sur-1` deslocadas.
- PN4-002 (alta): campeão oficial fora da tabela mostrado como 1º da tabela (`uae-1`, `ecu-2`).
- BRMT1-004 (alta): Mato-Grossense 2001, vice Mixto (o vice oficial é outro).
- Médios no ar, do painel: RC4-018, RC4-019, RC4-025, PN4-003, PN4-004, PN4-005, PN4-006, CL4-001, IT-013, CHICOPA-006,
  ARGCOPA-002, EGY1-004, COD1-006, SCO1-006, BEL1-003, UY-025, QA-001 a QA-010 (placares e jogos da Série A e B).

## 1. Recarga do banco (`futebol/carregar_pacotes.py`)

- RC4-020 (baixa): na recarga, apagar de `clube_nome` os nomes (fonte, ano) que saíram do pacote e os clubes órfãos.
  Fecha os ids das coletas AR-034, UY-023, PY-015 e CL-028.
- CL4-016 (baixa): apagar o cadastro órfão "Evian" (e conferir os outros 49 sem jogos).
- CL4-028 (baixa): Mônaco sem confederação UEFA (tabela `pais`).
- Depois de corrigir: apagar os cadastros 6213, 6215, 6237 e 5467 que a coleta Brasil deixa de usar (BRAPE1-001,
  BRAPE1-002, BRACE1-003; sem id próprio).

## 2. `gerar_dashboard_v2.py` (refaz os dados)

Classificação e textos:
- PN4-006 (média): linha parcial quando V, E ou D são nulos; fora dos destaques. Fecha junto: PY-023.
- PN4-004 (média): `movimentos()`, ano seguinte/anterior pela própria competição (Série A 2025, arg-1 2019/20 e 2021).
- IT-013 (média): coluna de ajuste "58 (-30)" e a observação da edição na nota (todas as ligas). Fecham juntos: ES-011,
  EN-010.
- BEL1-007 (baixa): observação curta da edição também quando há campeão.
- NOR1-007 (baixa): 1987, empate decidido nos pênaltis no cartão de pontos.
- POL1-005 (baixa, espera decisão D-EUC-05): observação no Pódio quando o campeão não é o 1º (pol-1 1951).
- UY-025 (média): "nas N edições com jogos" nos textos de Jogos e Gols.
- PN4-009 (baixa): "1ª divisão", "2ª divisão" fora do Brasil.
- PN4-010 (baixa): "de 1948 a 1990/91" em competição extinta (gdr-1, tch-1).
- PN4-015 (baixa, espera decisão PN4-D4): "Títulos por região" fora do Brasil.
- PY-024 (baixa): aviso de participações parciais.
- EC-019 (baixa): participações por ano, não por edição.
- EN-009 (baixa): "↓ caiu" e "↑ subiu" em Participantes (depois que as coletas acertarem os rebaixados).
- RC-003 (baixa): "pontos corridos" sem exigir `classificacao_rodada` (Título mais apertado).
- A2-029 (baixa): 1993, 14 clubes empatados em 3º: o pódio pega um só.
- CHICOPA-006 (média): nas copas, trocar a Pontuação histórica por campanhas (é o CB-013 nas 7 copas).
- IT-011 (média, pela D-21) e RC-005 (baixa, pela D-15): ver "Decisões".

## 3. `painel/index.html` (só JavaScript)

- PN4-005 (média): "nullº", "NaN", "null" (`participantes()`, `resumo()`, cartão de pontos).
- BEL1-003 (média): coluna Pts com os pontos oficiais nas edições com fases de liga (play-offs belgas e turcos).
- PN4-018 (baixa, espera decisão PN4-D3): clubes fora da tabela num bloco à parte (junto com o PN4-005).
- PN4-011 (baixa): inicial do torneio quando há duas edições no mesmo ano. Fecha junto: AR-041.
- ES-014 (baixa): rótulos com a temporada ("2012/13") nas Curiosidades e na Corrida.
- UY-027 (baixa): eixo da Corrida com marcas de década fixas.
- EN-013 (baixa): CSS `.cu-um` com quebra.
- RV-005 (baixa): nome do mandante cortado em 420 px (`jogos(e)`, `.cp-jogo`).
- ES-013 (baixa, pela D-03): nome da época nas telas de edição.

## 4. Série A (`futebol/migrar_brasileirao.py`, `historico/`)

`corrigir_serie_a` (placares):
- QA-001 (média): 2001 Bahia 3x2 e Fluminense 3x2 Ponte Preta.
- QA-002 (média): Taça Brasil 1959 (Atlético-MG 2x1 Rio Branco-ES; datas e mandos).
- SA-017 (média): 1979 Central 0x1 Vasco; 1984 Portuguesa 0x1 Botafogo.
- SA-024 (baixa): 2005 Brasiliense 0x1 Vasco com awd e observação.

Datas (CSV de datas revisadas):
- QA-003 (média): 1988-1999 e 1974.
- TL-002 (média): fecha com o QA-003 e o SA-025.
- SA-025 (baixa): 1996-1998, jogos remarcados.

Outros:
- SA-031 (média, pela D-08): Módulo Amarelo de 1987.
- SA-016 (média, pela D-12): grupos E a H de 1986 (`historico/edicoes.py`).
- QA-004 (baixa): pênaltis de 1988 nas colunas.
- SA-023 (baixa): nomes da tabela `gol` (Josiel, Fernandão, Alerrandro...).
- CL-025 (baixa): "Brasília EC" vira "Brasília" (e a chave em `baixar_escudos.py`).
- CL-029 (baixa): faltam 26 das 38 cidades.

## 5. Série B (`serie_b/importar.py`)

`CORRECOES` (placares):
- QA-007 (média): 1981 Flamengo-PI 2x2 Remo (hoje "n/p", fora do site).
- QA-006 (média): 1972 Atlético-BA 3x1 Central.
- QA-010 (média): 1994 Democrata-GV 0x0 Sergipe.
- QA-011 (baixa): 1982, dois awd com 0x1 e observação em português.
- QA-009 (baixa): 1992 Ceará x Fortaleza, MANDO_INVERTIDO.
- QA-005 (média, pela D-13): 1971 Grupo A, aviso na edição.
- QA-008 (média, pela D-13): 5 placares mantidos até o jornal.

Datas (`aplicar_ogol` + `DATAS_REVISADAS`):
- RC-001 (média): 1990, 1991 e 1998 sem criar conflito.
- RV-003 (média): 1990 e 1991 (junto do RC-001).
- QA-012 (média): 2009 Juventude x Figueirense; 1989 "Esportivo Passense"; 1981.
- TL-003 (média): fecha com os de cima.
- SB-017 (baixa): 1971, 1985, 1994 e 1997 pela Bola.

Outros:
- SB-026 (média, pela D-10): edições não oficiais 1979, 1986, 2000.
- SB-013 (baixa): artilheiros de 1971, 1988-1990; 2004 e 2016.

## 6. Escudos (`baixar_escudos.py`, `data/escudos/`)

Errados (melhor sem escudo que com o errado):
- CL4-033 (baixa, espera decisão D-CL4-02): 37 grupos de clubes com o mesmo arquivo (lista em
  `revisao/CL4/lista_escudos_iguais.txt`).
- PN4-008 (baixa, espera decisão PN4-D5): Sanjoanense e os 30 pares do `ogol_auto.json`.
- CL4-030 (baixa): Sanjoanense (SP) com o escudo português; `descobrir_ogol` só com os calendários da competição.
- CL4-031 (baixa): USAC e Universidad com o escudo do UCR; `descobrir_espn` idem.
- CL4-032 (baixa): Dukla Praga com o escudo do Příbram.
- CL4-034 (baixa): São Caetano EC com o escudo do futsal.
- RC4-024 (baixa): Green Cross com a cópia do escudo do Deportes Temuco.
- RC-002 (baixa): Operário-MT com o escudo do CEOV.
- BRMT1-010 (baixa): o mesmo (escudo próprio do Operário FC Ltda).
- CO-023 (baixa): Huracán de Medellín com o escudo do Huracán argentino.
- UY-021 (baixa): Deportivo Colonia (escudo do D. Italiano); Independencia.
- ES-012 (baixa): CD Málaga e AD Almería pelo BDFutbol.
- CL-023 (baixa): Espírito Santo FC sem o escudo do Gálatas.
- CL-024 (baixa): falta o Central-RJ.
- TUR1-010 (baixa): Eskişehirspor, Adalet e Şekerspor.
- GRE1-008 (baixa): AO Kerkyra x PAE Kerkyra.
- AUT1-008 (baixa, pela D-03): Nicholson Viena; Reichsbahn x Ostbahn XI.
- SCO1-008 (baixa): Port Glasgow Athletic; Clydebank e Cowlairs.
- BRAMG1-009 (baixa): Fluminense-BH e Grêmio Calafate.
- SAM1-004 (baixa): Central United (Cádiz) e Moaula (Tottenham).
- VAN1-001 (baixa): Spirit 11, Uripiv, Torba United.
- SOL1-001 (baixa): Kula FC x Kula (PNG).

Faltando (começar pelos campeões):
- América do Sul: AR-035, UY-022, PY-016, CO-024, CH-026, EC-018, PE-020, BOL1-011, VEN1-008.
- Europa: BEL1-008, NED1-007, DEN1-005, NOR1-008, SUI1-009, CYP1-006, TCH1-003.
- Brasil: BRAPR1-011.
- CONCACAF: USA1-015, MEX1-009, CRC1-015, GUA1-010, HON1-007, SLV1-011 (as ligas do Caribe dependem do CL4-035 da coleta).
- África: ALG1-006, EGY1-009, MAR1-008, TUN1-004, RSA1-010.
- Oceania: NZL1-005.

## 7. Cadastro de clubes

- SP-028 (baixa, pela D-03): Red Bull Brasil com nome de época (2015-2019).
- PY-017 (baixa, pela D-25 e): "Olímpia" do Brasil vira "Olímpia-SP" (com o CL4-001).

## Causas comuns

- **Vice/pódio em edição sem campeão**: RC4-018 é o principal (item 4 de "URGENTE"); RC4-019, RC4-025, BRMT1-004,
  BRMT1-005, NED1-002, ARGCOPA-002, EGY1-004, GHA1-002, COD1-006, SCO1-006. Do lado das coletas: MEX1-001, CUW1-002,
  ARG2-010.
- **Edição sem classificação que some**: PN4-001 é o principal; JAM1-010, EGY1-006, MLI1-001, BRASC1-008.
- **Escudo pela chave do nome**: CL4-001 é o principal; PN4-007, CL4-002, CL4-003, CL4-004, CL4-005 (duplicados entre
  si); PY-017.
- **Escudo de outro clube via ogol/ESPN**: CL4-030 é o principal; CL4-031, CL4-034, PN4-008, CL4-033.
- **Jogos sem placar fora do painel**: PN4-014 é o principal; BRC-001, QA-011, QA-007.
- **Punição e observação que a tela não mostra**: IT-013 é o principal; ES-011, EN-010, BEL1-007, NOR1-007, POL1-005.
- **Linha parcial como 0 V 0 E 0 D**: PN4-006 é o principal; PY-023.
- **Rótulo repetido de duas edições no mesmo ano**: PN4-011 é o principal; AR-041.
- **Recarga que não apaga**: RC4-020 é o principal; fecha AR-034, UY-023, PY-015, CL-028 (das coletas) e CL4-016.
- **Datas da Série B**: RC-001 é o principal; RV-003, QA-012, TL-003, SB-017.

## Fontes novas a usar

Detalhes em `docs/revisao/fontes.md` e em `revisao/rodada4/fontes_CL4.md` (escudos) e `decisoes_PN4.md`.
- Transfermarkt (calendário e ficha): datas das Séries A e B; autores, árbitro e público.
- Bola n@ Área: datas das Séries A e B 1971-1999; artilheiros da B; Módulo Amarelo de 1987.
- Campeões do Futebol: artilheiros da Série B.
- Hemeroteca Digital: só para os empates de fonte (D-13).
- Escudos: códigos de clube dos calendários do ogol já guardados (`data/cache/ogol*`), Wikipédias pt, en, fr, es, de,
  nl, da, no; BDFA (Argentina), AUF (Uruguai), BDFutbol (Espanha).
- Para "subiu/caiu": a infobox da Wikipédia es ("Ascendidos/Descendidos") bateu em 14 de 14 amostras.

Cobre 140 de 140 ids abertos de `banco-painel` no `achados.csv` (03/12/2026).
